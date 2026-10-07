import json
import re

from app.config import DATA_DIR
from app.schema import CATEGORIES

GUIDE = (DATA_DIR / "guidelines" / "coding_guideline.md").read_text()
RULE_IDS = set(re.findall(r"^## (ECU-R\d\d):", GUIDE, re.M))


def test_every_gt_rule_defined():
    gt = json.loads((DATA_DIR / "ground_truth.json").read_text())
    assert {d["rule"] for d in gt if d["rule"]} <= RULE_IDS


def test_history_valid():
    hist = json.loads((DATA_DIR / "history" / "approved_findings.json").read_text())
    assert 8 <= len(hist) <= 12
    assert all(h["category"] in CATEGORIES and h["rule"] in RULE_IDS for h in hist)
