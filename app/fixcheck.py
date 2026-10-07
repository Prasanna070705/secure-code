"""Validate a suggested fix in a throw-away copy: apply, compile, re-scan, run unit tests."""
import shutil
import subprocess
import tempfile
from pathlib import Path

from app.analyzers import run_tools
from app.config import SRC_DIR
from app.schema import Finding


def _make(target: str, cwd: Path) -> tuple[bool, str]:
    r = subprocess.run(["make", target], cwd=cwd, capture_output=True, text=True, timeout=300)
    return r.returncode == 0, f"$ make {target}\n{r.stdout}{r.stderr}"


def validate_fix(rel: str, original: str, replacement: str, finding: Finding, src_dir: Path = SRC_DIR) -> dict:
    """Never touches src_dir. ok is True only when the fix applies, compiles, clears the finding and passes tests."""
    res = {"applied": False, "compiled": False, "scan_clean": False, "tests_passed": False, "ok": False, "log": ""}
    with tempfile.TemporaryDirectory() as tmp:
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
        res["log"] += "\n$ re-scan: " + ("finding cleared" if not remaining else
                                         "; ".join(f"line {f['line']}: {f['evidence']}" for f in remaining))
        res["tests_passed"], log = _make("test", work)
        res["log"] += "\n" + log
    res["ok"] = all(res[k] for k in ("applied", "compiled", "scan_clean", "tests_passed"))
    return res
