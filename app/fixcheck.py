"""Validate a suggested fix in a throw-away copy: apply, compile, re-scan, run unit tests."""
import json
import difflib
import shutil
import subprocess
import tempfile
from pathlib import Path

from app.analyzers import run_tools
from app.ingest import _code_only
from app.config import CHROMA_DIR, DB_PATH, OUTBOX_DIR, ROOT, SRC_DIR
from app.schema import Finding


# Data a submitted fix must never reach while it is compiled and executed.
SENSITIVE = [DB_PATH, CHROMA_DIR, OUTBOX_DIR]


def _sandboxed(cmd: list[str], cwd: Path, deny: list[Path]) -> subprocess.CompletedProcess:
    """Run cmd with no network, no access to `deny`, and no writes inside the project (macOS sandbox-exec)."""
    if not shutil.which("sandbox-exec"):
        if Path("/.dockerenv").exists():
            bwrap = shutil.which("bwrap")
            if not bwrap:
                raise RuntimeError("bubblewrap is required to run compiler checks safely in Docker")
            # Container root stays read-only; only the disposable build copy and /tmp are writable.
            # The nested network namespace prevents submitted test programs from reaching Ollama or the host.
            return subprocess.run([bwrap, "--die-with-parent", "--unshare-net", "--ro-bind", "/", "/",
                                   "--bind", str(cwd), str(cwd), "--tmpfs", "/tmp", "--proc", "/proc",
                                   "--dev", "/dev", "--chdir", str(cwd), *cmd], cwd=cwd,
                                  capture_output=True, text=True, timeout=300)
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300)
    rules = ["(version 1)", "(allow default)", "(deny network*)",
             f"(deny file-write* (subpath {json.dumps(str(ROOT.resolve()))}))"]
    rules += [f"(deny file-read* file-write* (subpath {json.dumps(str(Path(p).resolve()))}))" for p in deny]
    return subprocess.run(["sandbox-exec", "-p", " ".join(rules), *cmd], cwd=cwd, capture_output=True,
                          text=True, timeout=300)


def _make(target: str, cwd: Path) -> tuple[bool, str]:
    try:
        r = _sandboxed(["make", target], cwd, SENSITIVE)
    except subprocess.TimeoutExpired:
        return False, f"$ make {target}\ntimed out after 300 s (infinite loop?)"
    except FileNotFoundError:
        return False, f"$ make {target}\n'make' is not installed (xcode-select --install)"
    return r.returncode == 0, f"$ make {target}\n{r.stdout}{r.stderr}"


def compile_and_test(rel: str, source: str, finding: Finding | None = None,
                     src_dir: Path = SRC_DIR) -> dict:
    """Build and test edited source in a disposable copy; check a focused finding when supplied."""
    result = {"compiled": False, "tests_run": False, "tests_passed": False,
              "scan_run": False, "scan_clean": False, "scan_verifiable": True,
              "ok": False, "saved": False, "log": ""}
    with tempfile.TemporaryDirectory(dir="/work" if Path("/.dockerenv").exists() else None) as tmp:
        work = Path(tmp) / "src"
        shutil.copytree(src_dir, work, ignore=shutil.ignore_patterns("build", "*.o", "block_*.bin"))
        target = work / rel
        original_lines = target.read_text().splitlines()
        target.write_text(source)
        result["compiled"], log = _make("build", work)
        result["log"] += log
        if result["compiled"]:
            if finding:
                result["scan_verifiable"] = finding["source"] != "llm"
                if result["scan_verifiable"]:
                    try:
                        result["scan_run"] = True
                        new_lines = source.splitlines()
                        old_index = max(0, finding["line"] - 1)
                        focused_line = min(old_index, max(0, len(new_lines) - 1))
                        radius = 8
                        matcher = difflib.SequenceMatcher(a=original_lines, b=new_lines, autojunk=False)
                        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
                            if i1 <= old_index < i2:
                                if tag == "equal":
                                    focused_line = j1 + old_index - i1
                                elif tag == "replace":
                                    focused_line = min(j1 + old_index - i1, max(j1, j2 - 1))
                                    radius = max(radius, abs((j2 - j1) - (i2 - i1)) + 4)
                                else:
                                    focused_line = max(0, j1 - 1)
                                break
                        remaining = [f for f in run_tools([target])
                                     if f["category"] == finding["category"]
                                     and abs(f["line"] - (focused_line + 1)) <= radius]
                        result["scan_clean"] = not remaining
                        result["log"] += "\n$ re-scan: " + ("finding cleared" if not remaining else
                            "; ".join(f"line {f['line']}: {f['evidence']}" for f in remaining))
                    except Exception as exc:
                        result["log"] += f"\n$ re-scan unavailable: {exc}"
                else:
                    result["log"] += "\nAI-only finding: confirm manually that the focused problem is corrected."
            result["tests_run"] = True
            result["tests_passed"], log = _make("test", work)
            result["log"] += "\n" + log
        else:
            result["log"] += "\nUnit tests were not run because the build failed."
    scan_ok = not finding or (result["scan_clean"] if result["scan_verifiable"] else True)
    result["ok"] = result["compiled"] and result["tests_passed"] and scan_ok
    return result


def validate_fix(rel: str, original: str, replacement: str, finding: Finding, src_dir: Path = SRC_DIR) -> dict:
    """Never touches src_dir. ok is True only when the fix applies, compiles, clears the finding and passes tests."""
    # The re-scan can only confirm a fix for problems a tool detected; AI-only findings need a human read.
    res = {"applied": False, "compiled": False, "scan_clean": False, "tests_passed": False, "ok": False, "log": "",
           "scan_verifiable": finding["source"] != "llm"}
    if "".join(_code_only(original.splitlines())).split() == "".join(_code_only(replacement.splitlines())).split():
        res["log"] = "the replacement changes only comments or whitespace, so it cannot fix anything"
        return res
    with tempfile.TemporaryDirectory(dir="/work" if Path("/.dockerenv").exists() else None) as tmp:
        work = Path(tmp) / "src"
        shutil.copytree(src_dir, work, ignore=shutil.ignore_patterns("build", "*.o", "block_*.bin"))
        target = work / rel
        text = target.read_text()
        count = text.count(original) if original else 0
        if count != 1:
            res["log"] = "original snippet not found in file" if count == 0 else f"ambiguous: snippet occurs {count} times"
            return res
        target.write_text(text.replace(original, replacement))
        res["applied"] = True
        res["compiled"], log = _make("build", work)
        res["log"] += log
        if not res["compiled"]:
            return res
        # The fix may shift lines; search the finding's line through the end of the inserted text.
        delta = replacement.count("\n") - original.count("\n")
        span = range(finding["line"] + min(0, delta) - 3, finding["line"] + max(0, delta) + 4)
        remaining = [f for f in run_tools([target])
                     if f["category"] == finding["category"] and f["line"] in span]
        res["scan_clean"] = not remaining
        if finding["source"] == "llm":
            res["log"] += "\nnote: the tools never flagged this finding, so the re-scan cannot confirm it; review the fix manually."
        res["log"] += "\n$ re-scan: " + ("finding cleared" if not remaining else
                                         "; ".join(f"line {f['line']}: {f['evidence']}" for f in remaining))
        res["tests_passed"], log = _make("test", work)
        res["log"] += "\n" + log
    res["ok"] = all(res[k] for k in ("applied", "compiled", "scan_clean", "tests_passed"))
    return res
