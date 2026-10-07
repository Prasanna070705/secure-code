"""Deterministic evidence: cppcheck (+MISRA addon), clang static analyzer and compiler warnings."""
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from app.schema import Finding

# cppcheck id prefix -> (category, internal rule)
CPPCHECK_MAP = {
    "nullPointerOutOfMemory": ("null-pointer", "ECU-R02"),
    "nullPointer": ("null-pointer", "ECU-R01"),
    "arrayIndexOutOfBounds": ("out-of-bounds", "ECU-R05"),
    "bufferAccessOutOfBounds": ("out-of-bounds", "ECU-R05"),
    "memleak": ("resource-leak", "ECU-R11"),
    "resourceLeak": ("resource-leak", "ECU-R11"),
    "uninitvar": ("uninitialised-var", "ECU-R07"),
    "legacyUninitvar": ("uninitialised-var", "ECU-R07"),
    "integerOverflow": ("integer-overflow", "ECU-R09"),
    "shiftTooManyBits": ("integer-overflow", "ECU-R09"),
}
# MISRA rules the internal guideline makes mandatory for review findings. Advisory/host-only rules
# (15.5 single exit, 21.x stdio/stdlib on the host build) stay in the raw report but are not raised.
MISRA_MAP = {"7.1": "ECU-R16", "16.3": "ECU-R15", "16.4": "ECU-R14", "17.7": "ECU-R13",
             "17.2": "ECU-R24", "10.1": "ECU-R26", "2.2": "ECU-R25"}
CLANG_MAP = {
    "core.NullDereference": ("null-pointer", "ECU-R01"),
    "core.uninitialized": ("uninitialised-var", "ECU-R07"),
    "unix.Malloc": ("resource-leak", "ECU-R11"),
    "unix.Stream": ("resource-leak", "ECU-R11"),
    "alpha.unix.Stream": ("resource-leak", "ECU-R11"),
    "security": ("insecure-api", "ECU-R20"),
    "core.UndefinedBinaryOperatorResult": ("integer-overflow", "ECU-R09"),
    "core.BitwiseShift": ("integer-overflow", "ECU-R09"),
}
WARN_MAP = {"-Wuninitialized": ("uninitialised-var", "ECU-R07"),
            "-Wsometimes-uninitialized": ("uninitialised-var", "ECU-R07"),
            "-Warray-bounds": ("out-of-bounds", "ECU-R05"),
            "-Wshift-count-overflow": ("integer-overflow", "ECU-R09")}
class ToolUnavailable(Exception):
    pass


DIAG = re.compile(r"^(?P<file>[\w./-]+\.[ch]):(?P<line>\d+):\d+: (?P<sev>warning|error): (?P<msg>.*?)(?: \[(?P<flag>[^\]]+)\])?$")


def _finding(file: str, line: int, category: str, rule: str, message: str, tool: str) -> Finding:
    return {"file": Path(file).name, "function": None, "line": line, "category": category, "rule": rule,
            "message": message, "evidence": f"{tool}: {message}", "fix": None, "source": "tool",
            "confidence": "Medium", "citations": [rule]}


def _lookup(key: str, table: dict) -> tuple[str, str] | None:
    for prefix, value in table.items():
        if key.startswith(prefix):
            return value
    return None


def parse_cppcheck_xml(xml: str) -> list[Finding]:
    out = []
    for err in ET.fromstring(xml).iter("error"):
        loc, eid = err.find("location"), err.get("id", "")
        if loc is None:
            continue
        if eid.startswith("misra-c2012-"):
            num = eid.removeprefix("misra-c2012-")
            if num not in MISRA_MAP:
                continue
            cat, rule, msg = "misra", MISRA_MAP[num], f"MISRA C:2012 Rule {num} violation"
        else:
            hit = _lookup(eid, CPPCHECK_MAP)
            if hit is None:
                continue
            (cat, rule), msg = hit, err.get("msg", eid)
        out.append(_finding(loc.get("file"), int(loc.get("line")), cat, rule, msg, f"cppcheck[{eid}]"))
    return out


def parse_clang_text(text: str) -> list[Finding]:
    out = []
    for line in text.splitlines():
        m = DIAG.match(line)
        hit = m and m["flag"] and _lookup(m["flag"], CLANG_MAP)
        if hit:
            out.append(_finding(m["file"], int(m["line"]), *hit, m["msg"], f"clang-analyzer[{m['flag']}]"))
    return out


def parse_build_log(text: str) -> list[dict]:
    return [{"file": m["file"], "line": int(m["line"]), "severity": m["sev"], "message": m["msg"],
             "flag": m["flag"]} for m in map(DIAG.match, text.splitlines()) if m]


def findings_from_build_log(text: str) -> list[Finding]:
    return [_finding(e["file"], e["line"], *WARN_MAP[e["flag"]], e["message"], f"compiler[{e['flag']}]")
            for e in parse_build_log(text) if e["flag"] in WARN_MAP]


def _run(cmd: list[str], cwd: Path) -> str:
    """Tool stderr. A missing or hanging tool is an error: silently returning nothing would look like clean code."""
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300).stderr
    except FileNotFoundError:
        raise ToolUnavailable(f"{cmd[0]} is not installed (see README prerequisites)") from None
    except subprocess.TimeoutExpired:
        raise ToolUnavailable(f"{cmd[0]} did not finish within 300 s") from None


def run_cppcheck(paths: list[Path]) -> list[Finding]:
    xml = _run(["cppcheck", "--addon=misra", "--xml", "--enable=warning,style",
                "--suppress=missingIncludeSystem", *(str(p.resolve()) for p in paths)], paths[0].parent)
    return parse_cppcheck_xml(xml) if xml.strip().startswith("<?xml") else []


def run_clang(paths: list[Path]) -> list[Finding]:
    out = []
    for p in paths:
        if p.suffix == ".c":
            out += parse_clang_text(_run(["clang", "--analyze", "-Xanalyzer", "-analyzer-output=text",
                                          # opt-in checker for unbounded copies (strcpy/strcat), off by default
                                          "-Xanalyzer", "-analyzer-checker=security.insecureAPI.strcpy",
                                          "-I.", p.name, "-o", "/dev/null"], p.parent))
    return out


def run_compiler(paths: list[Path]) -> list[Finding]:
    out = []
    for p in paths:
        if p.suffix == ".c":
            out += findings_from_build_log(_run(["clang", "-std=c11", "-Wall", "-Wextra", "-I.", "-fsyntax-only",
                                                 p.name], p.parent))
    return out


def run_tools(paths: list[Path]) -> list[Finding]:
    """All deterministic analyzers, de-duplicated on (file, line, category)."""
    seen, out = set(), []
    for f in run_cppcheck(paths) + run_clang(paths) + run_compiler(paths):
        key = (f["file"], f["line"], f["category"])
        if key not in seen:
            seen.add(key)
            out.append(f)
    return out
