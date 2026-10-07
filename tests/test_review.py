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
