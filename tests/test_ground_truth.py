import json
from collections import Counter

from app.config import DATA_DIR, SRC_DIR
from app.schema import CATEGORIES

GT = json.loads((DATA_DIR / "ground_truth.json").read_text())


def test_ground_truth_points_at_real_code():
    for d in GT:
        lines = (SRC_DIR / d["file"]).read_text().splitlines()
        assert 1 <= d["line"] <= len(lines), d["id"]
        window = "\n".join(lines[max(0, d["line"] - 41): d["line"]])
        if d["function"]:  # None = file-level defect (e.g. a macro)
            assert d["function"] in window, d["id"]
        assert d["category"] in CATEGORIES, d["id"]


def test_counts():
    assert 22 <= len(GT) <= 30
    used = Counter(d["category"] for d in GT)
    assert all(used[c] >= 2 for c in CATEGORIES), used


def test_heldout_ground_truth_points_at_real_code():
    held = json.loads((DATA_DIR / "ground_truth_heldout.json").read_text())
    assert len(held) == 10
    for d in held:
        lines = (SRC_DIR / d["file"]).read_text().splitlines()
        assert d["function"] in "\n".join(lines[max(0, d["line"] - 41): d["line"]]), d["id"]
        assert d["category"] in CATEGORIES


def test_heldout2_ground_truth_points_at_real_code():
    held = json.loads((DATA_DIR / "ground_truth_heldout2.json").read_text())
    for d in held:
        lines = (SRC_DIR / d["file"]).read_text().splitlines()
        assert d["function"] in "\n".join(lines[max(0, d["line"] - 41): d["line"]]), d["id"]
        assert d["category"] in CATEGORIES


def test_juliet_cases_leak_no_answers():
    import re
    for split in ("tune", "test"):
        gt = json.loads((DATA_DIR / f"ground_truth_juliet_{split}.json").read_text())
        assert len(gt) == 24
        for d in gt:
            lines = (SRC_DIR / d["file"]).read_text().splitlines()
            assert 1 <= d["line"] <= len(lines) and d["category"] in CATEGORIES
        for p in (SRC_DIR / "juliet" / split).glob("*.c"):
            assert not re.search(r"\bbad|\bgood|CWE\d|FLAW|\bFIX\b|benign", p.read_text(), re.I), p.name
