"""SQLite store: users, findings and the audit log. Every mutation is audited."""
import hashlib
import hmac
import json
import os
import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path

from app.config import SRC_DIR
from app.schema import CATEGORIES, CONFIDENCES, Finding, SOURCES, STATUSES

SCHEMA = """
create table if not exists users(
  username text primary key, pw_hash blob, salt blob, role text, allowed_paths text);
create table if not exists findings(
  id integer primary key autoincrement, file text, function text, line integer,
  category text, rule text, message text, evidence text, fix text, source text,
  confidence text, citations text, status text default 'open', validated integer default 0,
  validation_log text, reviewer text, created_by text, updated_at text);
create table if not exists audit(
  id integer primary key autoincrement, ts text, username text, action text, detail text);
"""

FILTERS = ("status", "file", "category", "id")
_LOCK = threading.Lock()  # ponytail: one shared connection behind a global lock; per-request connections if load grows
_DUMMY_SALT = os.urandom(16)

DEMO_USERS = [("dev1", "dev1pass", "developer", ["can_handler", "sensor_adc", "uds_parser"]),
              ("lead1", "lead1pass", "reviewer", ["*"])]


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _hash(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)


def init_db(path: Path) -> sqlite3.Connection:
    con = sqlite3.connect(path, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def _audit(con, user: str, action: str, detail: str) -> None:
    con.execute("insert into audit(ts, username, action, detail) values(?,?,?,?)",
                (_now(), user, action, detail))


def audit(con, user: str, action: str, detail: str) -> None:
    with _LOCK, con:
        _audit(con, user, action, detail)


def create_user(con, username: str, password: str, role: str, allowed_paths: list[str]) -> None:
    salt = os.urandom(16)
    try:
        with _LOCK, con:
            con.execute("insert into users values(?,?,?,?,?)",
                        (username, _hash(password, salt), salt, role, json.dumps(allowed_paths)))
            _audit(con, "system", "create_user", username)
    except sqlite3.IntegrityError:
        raise ValueError(f"user {username!r} already exists") from None


def seed_demo_users(con) -> None:
    if con.execute("select count(*) from users").fetchone()[0] == 0:
        for u in DEMO_USERS:
            create_user(con, *u)


def verify_user(con, username: str, password: str) -> dict | None:
    with _LOCK:
        row = con.execute("select * from users where username=?", (username,)).fetchone()
    # Hash even for unknown users so response time does not reveal which usernames exist.
    digest = _hash(password, row["salt"] if row else _DUMMY_SALT)
    if row is None or not hmac.compare_digest(row["pw_hash"], digest):
        return None
    return {"username": row["username"], "role": row["role"],
            "allowed_paths": json.loads(row["allowed_paths"])}


def is_allowed(user: dict, path: str) -> bool:
    """True only if `path` resolves inside SRC_DIR and under one of the user's allowed prefixes."""
    if not path or "\x00" in path or Path(path).is_absolute():
        return False
    root = SRC_DIR.resolve()
    try:
        target = (root / path).resolve()
    except (OSError, ValueError):
        return False
    if not target.is_relative_to(root):
        return False
    rel = target.relative_to(root).as_posix()
    return any(p == "*" or (p and (rel == p or rel.startswith((p + ".", p + "/"))))
               for p in user["allowed_paths"])


def add_findings(con, findings: list[Finding], user: str) -> list[int]:
    """Store valid findings with status 'open'; items with unknown category/source/confidence are skipped."""
    ids = []
    with _LOCK, con:
        for f in findings:
            if (f.get("category") not in CATEGORIES or f.get("source") not in SOURCES
                    or f.get("confidence") not in CONFIDENCES):
                continue
            # Re-reviewing a file must not duplicate a finding or lose the decision already taken on it.
            old = con.execute("select id from findings where file=? and line=? and category=?",
                              (f["file"], f["line"], f["category"])).fetchone()
            if old:
                ids.append(old["id"])
                continue
            cur = con.execute(
                "insert into findings(file, function, line, category, rule, message, evidence, fix, source,"
                " confidence, citations, created_by, updated_at) values(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (f["file"], f.get("function"), f["line"], f["category"], f.get("rule"), f.get("message", ""),
                 f.get("evidence", ""), f.get("fix"), f["source"], f["confidence"],
                 json.dumps(f.get("citations", [])), user, _now()))
            ids.append(cur.lastrowid)
        _audit(con, user, "add_findings", json.dumps(ids))
    return ids


def set_status(con, finding_id: int, status: str, user: str) -> None:
    if status not in STATUSES:
        raise ValueError(f"unknown status {status!r}")
    with _LOCK, con:
        # Single conditional update so the validation check and the write cannot interleave.
        cur = con.execute("update findings set status=?, reviewer=?, updated_at=? "
                          "where id=? and (?<>'fixed' or validated=1)",
                          (status, user, _now(), finding_id, status))
        if cur.rowcount == 0:
            if con.execute("select 1 from findings where id=?", (finding_id,)).fetchone() is None:
                raise ValueError(f"no finding {finding_id}")
            raise ValueError("a fix must pass compile, re-scan and tests before it can be marked fixed")
        _audit(con, user, "set_status", f"{finding_id}->{status}")


def mark_validated(con, finding_id: int, ok: bool, log: str) -> None:
    """Record a fix-validation result; a failed validation re-opens a finding that was marked fixed."""
    with _LOCK, con:
        cur = con.execute("update findings set validated=?, validation_log=?, updated_at=?,"
                          " status=case when ? = 0 and status='fixed' then 'open' else status end where id=?",
                          (int(ok), log, _now(), int(ok), finding_id))
        if cur.rowcount != 1:
            raise ValueError(f"no finding {finding_id}")
        _audit(con, "system", "validate_fix", f"{finding_id} ok={ok}")


def list_findings(con, user: dict | None = None, **filters) -> list[dict]:
    """Findings matching `filters`; when `user` is given, only files that user may see."""
    unknown = set(filters) - set(FILTERS)
    if unknown:
        raise ValueError(f"unknown filter(s): {sorted(unknown)}")
    items = [(k, v) for k, v in filters.items() if v is not None]
    sql = "select * from findings" + (" where " + " and ".join(f"{k}=?" for k, _ in items) if items else "")
    with _LOCK:
        rows = [dict(r) for r in con.execute(sql + " order by id", [v for _, v in items])]
    for r in rows:
        r["citations"] = json.loads(r["citations"] or "[]")
    return [r for r in rows if user is None or is_allowed(user, r["file"])]
