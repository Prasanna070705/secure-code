import json

import pytest

from app import review

LEAD = {"username": "lead1", "role": "reviewer", "allowed_paths": ["*"]}
DEV = {"username": "dev1", "role": "developer", "allowed_paths": ["can_handler"]}


def f(line, cat="null-pointer", source="llm", rule="ECU-R01", **kw):
    return {"file": "a.c", "function": None, "line": line, "category": cat, "rule": rule, "message": f"{source} msg",
            "evidence": f"{source} ev", "fix": "llm fix" if source == "llm" else None, "source": source,
            "confidence": "Low", "citations": ["a.c:1-9"] + ([rule] if rule else []), **kw}


def test_merge_within_3_lines():
    (m,) = review.merge([f(10, source="tool")], [f(13)])
    assert m["source"] == "hybrid" and m["fix"] == "llm fix" and "tool ev" in m["evidence"] and m["line"] == 10


def test_merge_keeps_distinct_categories_and_far_lines():
    out = review.merge([f(10, source="tool")], [f(10, cat="misra"), f(14)])
    assert sorted((x["source"], x["category"], x["line"]) for x in out) == [
        ("llm", "misra", 10), ("llm", "null-pointer", 14), ("tool", "null-pointer", 10)]


def test_confidence_rules():
    assert review.assign_confidence(f(1, source="hybrid")) == "High"
    assert review.assign_confidence(f(1, source="llm")) == "Medium"
    assert review.assign_confidence(f(1, source="llm", rule=None)) == "Low"
    assert review.assign_confidence(f(1, source="tool")) == "Medium"


def test_review_denied_path():
    with pytest.raises(PermissionError):
        review.review_file("nvm_storage.c", DEV)
    with pytest.raises(PermissionError):
        review.review_file("../app/db.py", LEAD)


def test_review_file_hybrid_flow(monkeypatch):
    # tool finds line 61 null-pointer; llm agrees (same line) and adds an out-of-bounds at 24
    monkeypatch.setattr(review, "run_tools", lambda paths: [{**f(61, source="tool"), "file": "can_handler.c"}])
    monkeypatch.setattr(review, "_search", lambda kind, q, n: [])

    def fake_chat(system, user, json_mode=False, model=None):
        items = []
        if "can_process_speed" in user:
            items.append({"line": 61, "category": "null-pointer", "rule": "ECU-R01", "message": "m", "evidence": "e", "fix": "x"})
        if "can_store_frame" in user:
            items.append({"line": 24, "category": "out-of-bounds", "rule": "ECU-R05", "message": "m", "evidence": "e", "fix": "y"})
        return json.dumps({"findings": items})
    monkeypatch.setattr(review, "chat", fake_chat)
    out = {(x["line"], x["category"]): x for x in review.review_file("can_handler.c", LEAD)}
    assert out[(61, "null-pointer")]["confidence"] == "High"
    assert out[(61, "null-pointer")]["function"] == "can_process_speed"
    assert out[(24, "out-of-bounds")]["confidence"] == "Medium"


def test_tools_mode_skips_llm(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [{**f(61, source="tool"), "file": "can_handler.c"}])
    monkeypatch.setattr(review, "chat", lambda *a, **k: pytest.fail("LLM must not be called in tools mode"))
    (x,) = review.review_file("can_handler.c", LEAD, mode="tools")
    assert x["function"] == "can_process_speed"


def test_summarize_extracts_includes_and_calls(monkeypatch):
    monkeypatch.setattr(review, "chat", lambda *a, **k: "Decodes vehicle speed [can_handler.c:56-68].")
    s = review.summarize("can_handler.c", LEAD, function="can_process_speed")
    assert "can_get_frame" in s["calls"] and "can_extract_signal" in s["calls"]
    assert "can_handler.h" in s["includes"]
    assert s["citations"] == ["can_handler.c:56-68"]


def test_header_tool_hits_not_attributed_to_c_functions(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [{**f(61, source="tool"), "file": "can_handler.h"}])
    (x,) = review.review_file("can_handler.c", LEAD, mode="tools")
    assert x["function"] is None


def test_invented_rule_does_not_raise_confidence(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [])
    monkeypatch.setattr(review, "_search", lambda kind, q, n: [])
    monkeypatch.setattr(review, "chat", lambda *a, **k: json.dumps({"findings": [
        {"line": 24, "category": "out-of-bounds", "rule": "ECU-R99", "message": "m", "evidence": "e", "fix": "y"}]})
        if "can_store_frame" in a[1] else '{"findings": []}')
    (x,) = review.review_file("can_handler.c", LEAD, mode="llm")
    assert x["rule"] is None and x["confidence"] == "Low"


def test_duplicate_llm_findings_collapsed():
    out = review.merge([], [f(50, cat="misra"), f(50, cat="misra")])
    assert len(out) == 1


def test_tool_findings_in_subfolder_use_full_path(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [{**f(37, source="tool"), "file": "door_lock.c"}])
    (x,) = review.review_file("heldout/door_lock.c", LEAD, mode="tools")
    assert x["file"] == "heldout/door_lock.c" and x["function"] == "lock_request_unlock"


def test_verify_pass_downgrades_rejected_llm_findings(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [{**f(24, cat="out-of-bounds", source="tool", rule="ECU-R05"),
                                                            "file": "can_handler.c"}])
    monkeypatch.setattr(review, "_search", lambda kind, q, n: [])
    calls = []

    def fake_chat(system, user, json_mode=False, model=None):
        if system == review.VERIFY_SYSTEM:
            calls.append(user)
            return json.dumps({"real": "line 42" not in user, "reason": "r"})
        items = []
        if "can_store_frame" in user:
            items.append({"line": 24, "category": "out-of-bounds", "rule": "ECU-R05", "message": "m", "evidence": "e", "fix": "y"})
        if "can_get_frame" in user:
            items.append({"line": 36, "category": "null-pointer", "rule": "ECU-R01", "message": "keep", "evidence": "e", "fix": "y"})
        if "can_extract_signal" in user:
            items.append({"line": 42, "category": "misra", "rule": "ECU-R06", "message": "drop", "evidence": "e", "fix": "y"})
        return json.dumps({"findings": items})
    monkeypatch.setattr(review, "chat", fake_chat)
    out = {(x["line"], x["category"]): x for x in review.review_file("can_handler.c", LEAD)}
    assert out[(36, "null-pointer")]["confidence"] == "Medium"
    dropped = out[(42, "misra")]  # rejected by the second check: kept for the human, but downgraded
    assert dropped["confidence"] == "Low" and "likely a false alarm" in dropped["message"]
    assert len(calls) == 2  # hybrid finding (tool-confirmed) is not re-verified


def test_unparseable_verdict_keeps_finding(monkeypatch):
    monkeypatch.setattr(review, "chat", lambda *a, **k: "not json")
    chunk = {"id": "c", "kind": "code", "text": "1: x", "path": "a.c", "function": "f", "start_line": 1, "end_line": 1}
    assert review.verify(f(1), chunk, "m") is True


def test_review_prompt_includes_called_functions(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [])
    monkeypatch.setattr(review, "_search", lambda kind, q, n: [])
    prompts = {}

    def fake_chat(system, user, json_mode=False, model=None):
        if "function can_process_speed" in user:
            prompts["speed"] = user
        return '{"findings": []}' if system != review.VERIFY_SYSTEM else '{"real": true}'
    monkeypatch.setattr(review, "chat", fake_chat)
    review.review_file("can_handler.c", LEAD, mode="llm")
    p = prompts["speed"]
    assert "Functions called by this code" in p and "return NULL;" in p   # can_get_frame's body is visible


def test_verifier_sees_rule_and_called_functions(monkeypatch):
    seen = {}
    monkeypatch.setattr(review, "chat", lambda s, u, **k: seen.setdefault("u", u) and '{"real": true}')
    chunk = {"id": "c", "kind": "code", "text": "1: x", "path": "a.c", "function": "f", "start_line": 1, "end_line": 1}
    callee = {**chunk, "id": "d", "function": "g", "text": "5: return NULL;"}
    review.verify(f(1), chunk, "m", rule_text="## ECU-R01: Check pointers", callees=[callee])
    assert "ECU-R01: Check pointers" in seen["u"] and "return NULL;" in seen["u"]


def test_focus_pass_and_history_k(monkeypatch):
    monkeypatch.setattr(review, "run_tools", lambda paths: [])
    asked = {"history_n": set(), "focus": 0}
    monkeypatch.setattr(review, "_search", lambda kind, q, n: asked["history_n"].add(n) or [] if kind == "history" else [])

    def fake_chat(system, user, json_mode=False, model=None):
        if system == review.FOCUS_SYSTEM:
            asked["focus"] += 1
            if "can_extract_signal" in user:
                return json.dumps({"findings": [{"line": 53, "category": "integer-overflow", "rule": "ECU-R09",
                                                 "message": "shift", "evidence": "((1u << length) - 1u)", "fix": "x"}]})
        if system == review.VERIFY_SYSTEM:
            return '{"real": true}'
        return '{"findings": []}'
    monkeypatch.setattr(review, "chat", fake_chat)
    out = review.review_file("can_handler.c", LEAD, mode="llm", history_k=3, focus_pass=True)
    assert asked["history_n"] == {3} and asked["focus"] > 0
    assert (53, "integer-overflow") in {(f["line"], f["category"]) for f in out}
    asked["focus"] = 0
    review.review_file("can_handler.c", LEAD, mode="llm")
    assert asked["focus"] == 0  # off by default
