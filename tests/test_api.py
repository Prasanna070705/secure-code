import json

import pytest
from fastapi.testclient import TestClient

from app import api, db
from app.llm import LLMUnavailable

F = {"file": "can_handler.c", "function": "can_store_frame", "line": 24, "category": "out-of-bounds",
     "rule": "ECU-R05", "message": "m", "evidence": "e", "fix": "f", "source": "hybrid",
     "confidence": "High", "citations": ["can_handler.c:19-30", "ECU-R05"]}


@pytest.fixture
def client(tmp_path, monkeypatch):
    con = db.init_db(tmp_path / "t.sqlite")
    db.seed_demo_users(con)
    monkeypatch.setattr(api, "CON", con)
    monkeypatch.setattr(api, "OUTBOX_DIR", tmp_path / "outbox")
    monkeypatch.setattr(api, "review_file", lambda rel, user, mode="hybrid": [dict(F, file=rel)])
    return TestClient(api.app)


def login(client, user, pw):
    r = client.post("/login", json={"username": user, "password": pw})
    return {"Authorization": f"Bearer {r.json()['token']}"}


def test_bad_login_401(client):
    assert client.post("/login", json={"username": "dev1", "password": "nope"}).status_code == 401


def test_requires_token(client):
    assert client.get("/files").status_code == 401
    assert client.get("/files", headers={"Authorization": "Bearer forged"}).status_code == 401


def test_files_scoped_to_user(client):
    files = client.get("/files", headers=login(client, "dev1", "dev1pass")).json()
    assert "can_handler.c" in files and "nvm_storage.c" not in files


def test_dev_review_forbidden_paths(client, monkeypatch):
    monkeypatch.setattr(api, "review_file", api.review.review_file)  # real authz path
    h = login(client, "dev1", "dev1pass")
    for bad in ("nvm_storage.c", "../../etc/passwd"):
        assert client.post("/review", json={"file": bad, "mode": "tools"}, headers=h).status_code == 403


def test_review_stores_findings(client):
    h = login(client, "lead1", "lead1pass")
    out = client.post("/review", json={"file": "can_handler.c", "mode": "hybrid"}, headers=h).json()
    assert out[0]["id"] and client.get("/findings", headers=h).json()[0]["status"] == "open"


def test_llm_down_is_503(client, monkeypatch):
    def down(*a, **k):
        raise LLMUnavailable("Local LLM unavailable: start Ollama")
    monkeypatch.setattr(api, "answer", down)
    r = client.post("/ask", json={"question": "q"}, headers=login(client, "lead1", "lead1pass"))
    assert r.status_code == 503 and "Ollama" in r.json()["detail"]


def test_fixed_before_validation_is_400(client):
    h = login(client, "lead1", "lead1pass")
    fid = client.post("/review", json={"file": "can_handler.c"}, headers=h).json()[0]["id"]
    assert client.post(f"/findings/{fid}/status", json={"status": "fixed"}, headers=h).status_code == 400
    assert client.post(f"/findings/{fid}/status", json={"status": "accepted"}, headers=h).status_code == 200


def test_dev_cannot_change_foreign_finding(client):
    lead = login(client, "lead1", "lead1pass")
    fid = client.post("/review", json={"file": "nvm_storage.c"}, headers=lead).json()[0]["id"]
    dev = login(client, "dev1", "dev1pass")
    assert client.post(f"/findings/{fid}/status", json={"status": "rejected"}, headers=dev).status_code == 403
    assert client.get("/findings", headers=dev).json() == []


def test_export_only_accepted_or_fixed(client):
    h = login(client, "lead1", "lead1pass")
    a, b = (client.post("/review", json={"file": f}, headers=h).json()[0]["id"] for f in ("can_handler.c", "uds_parser.c"))
    client.post(f"/findings/{a}/status", json={"status": "accepted"}, headers=h)
    paths = client.post("/export", headers=h).json()
    data = json.loads(open(paths["json"]).read())
    assert [f["id"] for f in data["findings"]] == [a]
    assert "can_handler.c" in open(paths["markdown"]).read()


def test_actions_are_audited(client):
    h = login(client, "lead1", "lead1pass")
    client.post("/review", json={"file": "can_handler.c"}, headers=h)
    actions = [r[0] for r in api.CON.execute("select action from audit")]
    assert "login" in actions and "review" in actions


def test_rules_endpoint(client):
    rules = client.get("/rules", headers=login(client, "dev1", "dev1pass")).json()
    assert len(rules) == 30 and rules["ECU-R05"].startswith("## ECU-R05")


def test_source_endpoint_scoped(client):
    dev = login(client, "dev1", "dev1pass")
    src = client.get("/source", params={"file": "can_handler.c"}, headers=dev).json()
    assert src["lines"][23].strip().startswith("if (slot > CAN_RX_SLOTS)")
    assert {"name": "can_store_frame", "start": 19, "end": 30} in src["functions"]
    assert client.get("/source", params={"file": "nvm_storage.c"}, headers=dev).status_code == 403


def test_health_reports_ollama_state(client, monkeypatch):
    def down(*a, **k):
        raise api.requests.ConnectionError()
    monkeypatch.setattr(api.requests, "get", down)
    h = client.get("/health").json()
    assert h == {"api": True, "ollama": False, "llm_model": False, "embed_model": False, "llm_name": api.LLM_MODEL}


def test_log_analyze_survives_non_object_json(client, monkeypatch):
    monkeypatch.setattr(api, "chat", lambda *a, **k: '[{"index": 0}]')
    r = client.post("/logs/analyze", json={"text": "can_handler.c:24:9: warning: x [-Wfoo]"},
                    headers=login(client, "lead1", "lead1pass"))
    assert r.status_code == 200 and r.json()[0]["file"] == "can_handler.c"


def test_logout_revokes_token(client):
    h = login(client, "lead1", "lead1pass")
    assert client.post("/logout", headers=h).status_code == 200
    assert client.get("/files", headers=h).status_code == 401


def test_missing_tool_is_503(client, monkeypatch):
    from app.analyzers import ToolUnavailable

    def missing(*a, **k):
        raise ToolUnavailable("cppcheck is not installed")
    monkeypatch.setattr(api, "review_file", missing)
    r = client.post("/review", json={"file": "can_handler.c", "mode": "tools"}, headers=login(client, "lead1", "lead1pass"))
    assert r.status_code == 503 and "cppcheck" in r.json()["detail"]


def test_lazy_db_init_is_thread_safe(tmp_path, monkeypatch):
    import threading
    monkeypatch.setattr(api, "CON", None)
    monkeypatch.setattr(api, "DB_PATH", tmp_path / "race.sqlite")
    errors = []

    def go():
        try:
            api.con()
        except Exception as e:  # noqa: BLE001
            errors.append(e)
    ts = [threading.Thread(target=go) for _ in range(8)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert not errors and api.CON.execute("select count(*) from users").fetchone()[0] == 2


def test_only_reviewers_run_fix_checks(client):
    lead = login(client, "lead1", "lead1pass")
    fid = client.post("/review", json={"file": "can_handler.c"}, headers=lead).json()[0]["id"]
    dev = login(client, "dev1", "dev1pass")
    r = client.post(f"/findings/{fid}/validate", json={"original": "a", "replacement": "b"}, headers=dev)
    assert r.status_code == 403


def test_ask_passes_history(client, monkeypatch):
    got = {}

    def fake_answer(q, user, history=None):
        got["history"] = history
        return {"answer": "a", "citations": [], "sources": []}
    monkeypatch.setattr(api, "answer", fake_answer)
    h = login(client, "lead1", "lead1pass")
    r = client.post("/ask", json={"question": "simpler please",
                                  "history": [{"question": "q1", "answer": "a1"}]}, headers=h)
    assert r.status_code == 200 and got["history"] == [{"question": "q1", "answer": "a1"}]
    assert client.post("/ask", json={"question": "q"}, headers=h).status_code == 200  # history optional


def test_me_returns_session_user_and_rejects_revoked(client):
    h = login(client, "dev1", "dev1pass")
    assert client.get("/me", headers=h).json() == {"username": "dev1", "role": "developer"}
    client.post("/logout", headers=h)
    assert client.get("/me", headers=h).status_code == 401
