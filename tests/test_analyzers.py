from pathlib import Path

import pytest

from app import analyzers

FIX = Path(__file__).parent / "fixtures"


def test_parse_cppcheck_maps_categories_and_rules():
    fs = analyzers.parse_cppcheck_xml((FIX / "cppcheck.xml").read_text())
    got = {(f["file"], f["line"], f["category"], f["rule"]) for f in fs}
    assert got == {("sensor_adc.c", 71, "out-of-bounds", "ECU-R05"),
                   ("nvm_storage.c", 66, "resource-leak", "ECU-R11"),
                   ("main.c", 35, "misra", "ECU-R13")}
    assert all(f["source"] == "tool" for f in fs)
    misra = [f for f in fs if f["category"] == "misra"][0]
    assert "MISRA C:2012 Rule 17.7" in misra["message"]


def test_parse_clang_maps_checkers():
    fs = analyzers.parse_clang_text((FIX / "clang.txt").read_text())
    got = {(f["file"], f["line"], f["category"]) for f in fs}
    assert got == {("nvm_storage.c", 38, "resource-leak"), ("state_machine.c", 58, "uninitialised-var")}


def test_parse_build_log():
    entries = analyzers.parse_build_log((FIX / "build.log").read_text())
    assert {"file": "foo.c", "line": 12, "severity": "warning", "message": "unused variable 'x'",
            "flag": "-Wunused-variable"} in entries
    assert {"file": "bar.c", "line": 3, "severity": "error", "message": "unknown type name 'uint9_t'",
            "flag": None} in entries
    assert len(entries) == 3  # notes are not separate entries


def test_compiler_warning_becomes_finding():
    fs = analyzers.findings_from_build_log((FIX / "build.log").read_text())
    assert [(f["file"], f["line"], f["category"]) for f in fs] == [("sensor_adc.c", 24, "uninitialised-var")]


def test_run_tools_with_relative_path():
    fs = analyzers.run_tools([Path("tests/fixtures/mini_src/a.c")])
    assert ("a.c", 9, "null-pointer") in {(f["file"], f["line"], f["category"]) for f in fs}


def test_missing_tool_is_reported_not_silent(monkeypatch):
    def missing(*a, **k):
        raise FileNotFoundError("cppcheck")
    monkeypatch.setattr(analyzers.subprocess, "run", missing)
    with pytest.raises(analyzers.ToolUnavailable):
        analyzers.run_tools([Path("tests/fixtures/mini_src/a.c")])


def test_clang_flags_strcpy_as_insecure_api(tmp_path):
    c = tmp_path / "s.c"
    c.write_text('#include <string.h>\nvoid f(char *d, const char *s)\n{\n    strcpy(d, s);\n}\n')
    fs = analyzers.run_clang([c])
    assert ("s.c", 4, "insecure-api") in {(x["file"], x["line"], x["category"]) for x in fs}
