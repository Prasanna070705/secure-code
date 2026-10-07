"""Build an independent test set from the NIST Juliet C/C++ Test Suite v1.3 (public domain, NIST SARD).

Usage: python scripts/prepare_juliet.py <path to extracted Juliet "C" folder>

For each sampled test case it writes a "bad" file (one known flaw) and, for some, the matching "good" file (no
flaw) under data/ecu_src/juliet/{tune,test}/. Everything that would reveal the answer is removed: comments
(FLAW/FIX notes), identifiers containing bad/good/CWE, and the original file name. The flaw line is taken from
Juliet's own FLAW comment before it is stripped. Cases are split 50/50 into a tuning half and a test half with a
fixed seed; the original file of each case is recorded in data/juliet_manifest.json for attribution only.
"""
import json
import random
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "ecu_src" / "juliet"
SEED, PER_CATEGORY, GOOD_PER_SPLIT = 26, 8, 2

# our category -> (Juliet folders, filename pattern)
CATEGORIES = {
    "null-pointer": (["CWE476_NULL_Pointer_Dereference", "CWE690_NULL_Deref_From_Return"], r"_01\.c$"),
    "out-of-bounds": (["CWE121_Stack_Based_Buffer_Overflow", "CWE122_Heap_Based_Buffer_Overflow",
                       "CWE126_Buffer_Overread", "CWE127_Buffer_Underread"], r"_01\.c$"),
    "resource-leak": (["CWE401_Memory_Leak", "CWE775_Missing_Release_of_File_Descriptor_or_Handle"], r"_01\.c$"),
    "uninitialised-var": (["CWE457_Use_of_Uninitialized_Variable"], r"_01\.c$"),
    "integer-overflow": (["CWE190_Integer_Overflow", "CWE191_Integer_Underflow"], r"_01\.c$"),
    "insecure-api": (["CWE242_Use_of_Inherently_Dangerous_Function"], r"_\d\d\.c$"),
}
RULES = {"null-pointer": "ECU-R01", "out-of-bounds": "ECU-R05", "resource-leak": "ECU-R11",
         "uninitialised-var": "ECU-R07", "integer-overflow": "ECU-R09", "insecure-api": "ECU-R20"}
COMMENT = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
REVEALING = re.compile(r"\b\w*(?:bad|good|Bad|Good|BAD|GOOD|CWE\d+)\w*\b")


def region(text: str, name: str) -> str:
    m = re.search(rf"#ifndef {name}\n(.*?)#endif /\* {name} \*/", text, re.S)
    return m.group(1) if m else ""


def strip_comments(text: str) -> str:
    """Remove comments but keep the newlines inside them, so line numbers stay put."""
    return COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def flaw_line(lines: list[str]) -> int | None:
    """0-based index of the code line right after the last FLAW / POTENTIAL FLAW comment."""
    idx = None
    for i, l in enumerate(lines):
        if "FLAW" in l and "/*" in l:
            j = i + 1
            while j < len(lines) and (not lines[j].strip() or lines[j].strip().startswith(("/*", "*", "{"))):
                j += 1
            if j < len(lines):
                idx = j
    return idx


def neutralise(text: str, flaw: int | None) -> tuple[str, int | None]:
    """Strip comments, rename revealing identifiers, drop blank lines; return text and new flaw line (1-based)."""
    lines = strip_comments(text).splitlines()
    names: dict[str, str] = {}
    keep, new_flaw = [], None
    for i, l in enumerate(lines):
        if not l.strip():
            continue
        l = REVEALING.sub(lambda m: names.setdefault(m.group(0), f"func_{len(names) + 1}"), l)
        l = l.replace('#include "std_testcase.h"', '#include "../std_testcase.h"')
        l = l.replace("Benign, fixed string", "fixed string")  # Juliet's label for the safe branch
        keep.append(l.rstrip())
        if i == flaw:
            new_flaw = len(keep)
    return "\n".join(keep) + "\n", new_flaw


def main(juliet_c: Path):
    rng = random.Random(SEED)
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "tune").mkdir(parents=True)
    (OUT / "test").mkdir(parents=True)
    for h in (juliet_c / "testcasesupport").glob("*.h"):
        shutil.copy(h, OUT / h.name)
    gt = {"tune": [], "test": []}
    manifest = []
    counter = 0
    for cat, (folders, pattern) in CATEGORIES.items():
        files = sorted(p for f in folders for p in (juliet_c / "testcases" / f).rglob("*.c")
                       if re.search(pattern, p.name) and not re.search(r"_\d\d[a-z]\.c$", p.name))
        rng.shuffle(files)
        chosen = []
        for p in files:
            text = p.read_text(errors="replace")
            prefix = text.split("#ifndef OMITBAD")[0]
            bad, good = region(text, "OMITBAD"), region(text, "OMITGOOD")
            bad_text = prefix + bad
            fl = flaw_line(bad_text.splitlines())
            if not bad.strip() or not good.strip() or fl is None:
                continue
            chosen.append((p, prefix, bad_text, fl, prefix + good))
            if len(chosen) == PER_CATEGORY:
                break
        for k, (p, prefix, bad_text, fl, good_text) in enumerate(chosen):
            split = "tune" if k % 2 == 0 else "test"
            counter += 1
            code, line = neutralise(bad_text, fl)
            name = f"case_{counter:03d}.c"
            (OUT / split / name).write_text(code)
            gt[split].append({"id": f"JU-{counter:03d}", "file": f"juliet/{split}/{name}", "line": line,
                              "function": None, "category": cat, "rule": RULES[cat],
                              "description": f"Juliet {p.name.split('__')[0]}", "fix": None})
            manifest.append({"case": f"juliet/{split}/{name}", "version": "bad", "source": p.name})
            if k // 2 < GOOD_PER_SPLIT:  # matching flaw-free version for the first cases of each split
                counter += 1
                gname = f"case_{counter:03d}.c"
                (OUT / split / gname).write_text(neutralise(good_text, None)[0])
                manifest.append({"case": f"juliet/{split}/{gname}", "version": "good", "source": p.name})
    for split in gt:
        (ROOT / "data" / f"ground_truth_juliet_{split}.json").write_text(json.dumps(gt[split], indent=2) + "\n")
    (ROOT / "data" / "juliet_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print({s: len(v) for s, v in gt.items()}, "flawed cases;", len(manifest), "files")




def comment_after(text: str, marker: str) -> str:
    m = list(re.finditer(rf"/\*\s*(?:POTENTIAL )?{marker}:?\s*(.*?)\*/", text, re.S))
    return " ".join(m[-1].group(1).split()) if m else ""


def write_examples(juliet_c: Path):
    """Few-shot knowledge from the TUNING half only: Juliet's own flaw and fix notes, for the RAG history index."""
    manifest = json.loads((ROOT / "data" / "juliet_manifest.json").read_text())
    gt = {g["file"]: g for g in json.loads((ROOT / "data" / "ground_truth_juliet_tune.json").read_text())}
    examples = []
    for m in manifest:
        g = gt.get(m["case"])
        if g is None or m["version"] != "bad":
            continue
        src = next((juliet_c / "testcases").rglob(m["source"]))
        text = src.read_text(errors="replace")
        code_line = (ROOT / "data" / "ecu_src" / g["file"]).read_text().splitlines()[g["line"] - 1].strip()
        examples.append({"id": g["id"], "file": g["file"], "function": None, "category": g["category"],
                         "rule": g["rule"],
                         "finding": f"{comment_after(region(text, 'OMITBAD'), 'FLAW')} Code: {code_line}",
                         "resolution": comment_after(region(text, "OMITGOOD"), "FIX") or "see guideline"})
    (ROOT / "data" / "history" / "juliet_tune_examples.json").write_text(json.dumps(examples, indent=2) + "\n")
    print(len(examples), "tuning examples written")


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "--examples":
    write_examples(Path(sys.argv[1]))


if __name__ == "__main__" and len(sys.argv) == 2:
    main(Path(sys.argv[1]))
