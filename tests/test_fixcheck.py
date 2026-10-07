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
    r = fixcheck.validate_fix("a.c", "    *p = 5;", "    *p = 5; /* checked */", FINDING, src_dir=MINI)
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
