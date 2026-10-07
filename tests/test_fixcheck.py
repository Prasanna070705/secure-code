import hashlib
from pathlib import Path

import pytest

from app import fixcheck

MINI = Path(__file__).parent / "fixtures" / "mini_src"
FINDING = {"file": "a.c", "function": "make_value", "line": 9, "category": "null-pointer", "rule": "ECU-R02",
           "message": "", "evidence": "", "fix": None, "source": "tool", "confidence": "Medium", "citations": []}
GOOD = ("    *p = 5;", "    if (p == NULL) {\n        return -1;\n    }\n    *p = 5;")


def digest():
    return hashlib.sha256(b"".join(p.read_bytes() for p in sorted(MINI.rglob("*")) if p.is_file())).hexdigest()


@pytest.fixture(autouse=True)
def untouched():
    before = digest()
    yield
    assert digest() == before, "validate_fix must never modify the source tree"


def test_good_fix_passes():
    r = fixcheck.validate_fix("a.c", *GOOD, FINDING, src_dir=MINI)
    assert r["applied"] and r["compiled"] and r["scan_clean"] and r["tests_passed"] and r["ok"], r["log"]


def test_syntax_error_fails_compile():
    r = fixcheck.validate_fix("a.c", "    *p = 5;", "    if (p == NULL {\n    *p = 5;", FINDING, src_dir=MINI)
    assert r["applied"] and not r["compiled"] and not r["ok"]


def test_fix_that_keeps_bug_is_not_scan_clean():
    r = fixcheck.validate_fix("a.c", "    *p = 5;", "    v = 0;\n    *p = 5;", FINDING, src_dir=MINI)
    assert r["compiled"] and not r["scan_clean"] and not r["ok"]


def test_fix_that_breaks_tests_fails():
    r = fixcheck.validate_fix("a.c", "    *p = 5;", "    if (p == NULL) {\n        return -1;\n    }\n    *p = 6;",
                              FINDING, src_dir=MINI)
    assert r["compiled"] and r["scan_clean"] and not r["tests_passed"] and not r["ok"]


def test_snippet_absent():
    r = fixcheck.validate_fix("a.c", "not in file", "x", FINDING, src_dir=MINI)
    assert not r["applied"] and "not found" in r["log"]


def test_snippet_ambiguous():
    r = fixcheck.validate_fix("a.c", "p", "q", FINDING, src_dir=MINI)
    assert not r["applied"] and "ambiguous" in r["log"]


def test_scan_window_survives_line_removal(monkeypatch):
    # fix deletes 3 lines above the finding; the defect (still present) moves up to line 4
    monkeypatch.setattr(fixcheck, "_make", lambda target, cwd: (True, ""))
    monkeypatch.setattr(fixcheck, "run_tools", lambda paths: [{**FINDING, "line": 4}])
    r = fixcheck.validate_fix("a.c", "    int *p = malloc(sizeof(int));\n    int v;\n\n", "", FINDING, src_dir=MINI)
    assert r["applied"] and not r["scan_clean"]


def test_sandbox_blocks_secret_reads_and_network(tmp_path):
    secret = tmp_path / "secret.db"
    secret.write_text("hashes")
    ok_read = fixcheck._sandboxed(["cat", str(secret)], tmp_path, deny=[secret])
    assert ok_read.returncode != 0
    import socket
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen()
    port = str(srv.getsockname()[1])
    plain = fixcheck.subprocess.run(["/usr/bin/nc", "-z", "-w", "2", "127.0.0.1", port], capture_output=True)
    boxed = fixcheck._sandboxed(["/usr/bin/nc", "-z", "-w", "2", "127.0.0.1", port], tmp_path, deny=[])
    srv.close()
    assert plain.returncode == 0 and boxed.returncode != 0


def test_make_timeout_is_a_failed_step_not_a_crash(monkeypatch):
    def hang(*a, **k):
        raise fixcheck.subprocess.TimeoutExpired("make", 300)
    monkeypatch.setattr(fixcheck, "_sandboxed", hang)
    ok, log = fixcheck._make("test", MINI)
    assert not ok and "timed out" in log


def test_comment_only_change_is_not_a_fix():
    r = fixcheck.validate_fix("a.c", "    *p = 5;", "    *p = 5; // make sure p is not NULL", FINDING, src_dir=MINI)
    assert not r["applied"] and not r["ok"] and "only comments or whitespace" in r["log"]


def test_ai_only_finding_scan_not_verifiable():
    r = fixcheck.validate_fix("a.c", *GOOD, {**FINDING, "source": "llm"}, src_dir=MINI)
    assert r["scan_verifiable"] is False
    r2 = fixcheck.validate_fix("a.c", *GOOD, FINDING, src_dir=MINI)
    assert r2["scan_verifiable"] is True
