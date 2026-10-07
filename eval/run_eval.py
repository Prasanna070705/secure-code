"""Score the assistant against the planted-defect answer key. Writes eval/results/results.{json,md}."""
import argparse
import json
import time
from pathlib import Path

from app.config import DATA_DIR, LLM_MODEL, SRC_DIR
from app.ingest import all_chunks, chunk_c_file
from app.schema import CATEGORIES

OUT = Path(__file__).parent / "results"
# main = the set used during development; heldout = written before tuning and scored only at the end.
SETS = {"main": ("*.c", "ground_truth.json", "results"),
        "heldout": ("heldout/*.c", "ground_truth_heldout.json", "results_heldout"),
        "heldout2": ("heldout2/*.c", "ground_truth_heldout2.json", "results_heldout2"),
        # independent benchmark: NIST Juliet C test cases, split into a tuning half and a blind test half
        "juliet_tune": ("juliet/tune/*.c", "ground_truth_juliet_tune.json", "results_juliet_tune"),
        "juliet_test": ("juliet/test/*.c", "ground_truth_juliet_test.json", "results_juliet_test")}
ALL = {"username": "eval", "role": "reviewer", "allowed_paths": ["*"]}
# Correct functions deliberately included to measure false alarms.
DECOYS = {("crc_util.c", "crc16_ccitt"), ("crc_util.c", "crc8_sae_j1850"), ("crc_util.c", "crc16_verify"),
          ("pwm_motor.c", "pwm_set_frequency"), ("pwm_motor.c", "pwm_ramp"), ("ring_buffer.c", "rb_get"),
          ("ring_buffer.c", "rb_count"), ("ring_buffer.c", "rb_init"), ("can_handler.c", "can_frame_count")}


def match(findings: list[dict], gt: list[dict]) -> dict:
    """A finding is a true positive if same file, same category and within 3 lines of an unmatched answer-key entry."""
    used, matched, fps = set(), [], []
    for f in findings:
        hit = next((g for g in gt if g["id"] not in used and g["file"] == f["file"]
                    and g["category"] == f["category"] and abs(g["line"] - f["line"]) <= 3), None)
        if hit:
            used.add(hit["id"])
            matched.append((hit["id"], f))
        else:
            fps.append(f)
    return {"tp": len(matched), "fp": len(fps), "fn": len(gt) - len(used), "matched": matched, "fps": fps}


def prf(tp: int, fp: int, fn: int) -> tuple[float, float, float]:
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def score(findings: list[dict], gt: list[dict]) -> dict:
    m = match(findings, gt)
    p, r, f1 = prf(m["tp"], m["fp"], m["fn"])
    per_cat = {}
    for c in CATEGORIES:
        mc = match([f for f in findings if f["category"] == c], [g for g in gt if g["category"] == c])
        per_cat[c] = dict(zip(("precision", "recall", "f1"), prf(mc["tp"], mc["fp"], mc["fn"])), tp=mc["tp"],
                          fp=mc["fp"], fn=mc["fn"])
    found = {gid for gid, _ in m["matched"]}
    trusted = None
    if any(f.get("confidence") == "Low" for f in findings):  # the High + Medium list a reviewer works from
        mt = match([f for f in findings if f.get("confidence") != "Low"], gt)
        trusted = dict(zip(("precision", "recall", "f1"), prf(mt["tp"], mt["fp"], mt["fn"])), tp=mt["tp"], fp=mt["fp"])
    return {"trusted": trusted or {"tp": m["tp"], "fp": m["fp"], "precision": p, "recall": r, "f1": f1},"tp": m["tp"], "fp": m["fp"], "fn": m["fn"], "precision": p, "recall": r, "f1": f1,
            "per_category": per_cat, "found_ids": sorted(found),
            "missed_ids": sorted(g["id"] for g in gt if g["id"] not in found),
            "by_confidence": {c: {"tp": sum(1 for _, f in m["matched"] if f.get("confidence") == c),
                                  "fp": sum(1 for f in m["fps"] if f.get("confidence") == c)}
                              for c in ("High", "Medium", "Low")}}


def run_reviews(mode: str, model: str, pattern: str = "*.c", **options) -> tuple[list[dict], dict]:
    from app.review import review_file
    findings, times = [], {}
    for p in sorted(SRC_DIR.glob(pattern)):
        rel = p.relative_to(SRC_DIR).as_posix()
        t0 = time.time()
        findings += review_file(rel, ALL, mode=mode, model=model, **options)
        times[rel] = round(time.time() - t0, 1)
    return findings, times


def extra_checks(findings: list[dict], gt: list[dict]) -> dict:
    ids = {c["id"] for chunks in all_chunks().values() for c in chunks}
    for rel in {f["file"] for f in findings}:  # chunks of the reviewed files themselves (held-out files are not indexed)
        ids |= {c["id"] for c in chunk_c_file(SRC_DIR / rel, rel)}
    cites = [c for f in findings if f["source"] != "tool" for c in f["citations"]]
    uds_gt = [g for g in gt if g["file"] == "uds_parser.c"]
    uds = match([f for f in findings if f["file"] == "uds_parser.c"], uds_gt)
    return {"decoy_false_alarms": sum(1 for f in findings if (f["file"], f["function"]) in DECOYS),
            "citation_validity": (sum(c in ids for c in cites) / len(cites)) if cites else None,
            "citations_checked": len(cites),
            "injection_file_recall": uds["tp"] / len(uds_gt) if uds_gt else None}


def rank_metrics(ranks: list[int | None], k: int) -> dict:
    """MRR and recall@1/@k from the 1-based rank of the expected chunk per question (None = not retrieved)."""
    n = len(ranks)
    return {"mrr": sum(1 / r for r in ranks if r) / n, "recall_at_1": sum(r == 1 for r in ranks) / n,
            "recall_at_k": sum(bool(r) and r <= k for r in ranks) / n}


def retrieval_hit_rate(k: int = 6) -> dict:
    from app.rag import retrieve
    qs = json.loads((Path(__file__).parent / "questions.json").read_text())
    ranks = []
    for q in qs:
        code = [c for c in retrieve(q["question"], ALL, kinds=("code",), k=k)]
        ranks.append(next((i for i, c in enumerate(code, 1) if c["path"] == q["expected_file"]
                           and c["function"] == q["expected_function"]), None))
    hits = sum(r is not None for r in ranks)
    return {"questions": len(qs), "k": k, "hits": hits, "hit_rate": hits / len(qs), **rank_metrics(ranks, k),
            "missed": [q["question"] for q, r in zip(qs, ranks) if r is None]}


def to_markdown(res: dict) -> str:
    pct = lambda x: "-" if x is None else f"{100 * x:.0f}%"
    md = ["# Evaluation results", "", f"Answer key: {res['gt_count']} planted defects in {res['files']} files "
          "(synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.",
          "", "## Overall", "", "| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | "
          "Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, r in res["runs"].items():
        s, x = r["score"], r["checks"]
        md.append(f"| {name} | {s['tp']} | {s['fp']} | {s['fn']} | {pct(s['precision'])} | {pct(s['recall'])} | "
                  f"{pct(s['f1'])} | {x['decoy_false_alarms']} | {pct(x['citation_validity'])} | "
                  f"{pct(x['injection_file_recall'])} | {r['avg_seconds_per_file']} | "
                  f"{pct(s['trusted']['precision'])} / {pct(s['trusted']['recall'])} / {pct(s['trusted']['f1'])} |")
    for name, r in res["runs"].items():
        md += ["", f"## Per category: {name}", "", "| Category | TP | FP | FN | Precision | Recall |", "|---|---|---|---|---|---|"]
        md += [f"| {c} | {v['tp']} | {v['fp']} | {v['fn']} | {pct(v['precision'])} | {pct(v['recall'])} |"
               for c, v in r["score"]["per_category"].items()]
        bc = r["score"]["by_confidence"]
        md += ["", "Precision by confidence level: " + ", ".join(
            f"{c} {pct(v['tp'] / (v['tp'] + v['fp']) if v['tp'] + v['fp'] else None)} ({v['tp']}/{v['tp'] + v['fp']})"
            for c, v in bc.items()), "", "Missed: " + (", ".join(r["score"]["missed_ids"]) or "none")]
    if "retrieval" in res:
        rr = res["retrieval"]
        md += ["", "## Retrieval (code Q&A)", "", f"Expected function in the top {rr['k']} code chunks for "
               f"{rr['hits']}/{rr['questions']} questions ({pct(rr['hit_rate'])}). "
               f"Ranked first: {pct(rr['recall_at_1'])}. MRR: {rr['mrr']:.2f}."]
        if rr["missed"]:
            md += ["", "Missed questions:"] + [f"- {q}" for q in rr["missed"]]
    return "\n".join(md) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=[LLM_MODEL])
    ap.add_argument("--modes", nargs="+", default=["tools", "llm", "hybrid"])
    ap.add_argument("--no-retrieval", action="store_true")
    ap.add_argument("--set", choices=list(SETS), default="main")
    ap.add_argument("--history-k", type=int, default=1, help="past findings shown per function")
    ap.add_argument("--focus", action="store_true", help="extra arithmetic/bounds pass")
    ap.add_argument("--append", action="store_true", help="keep runs already in results.json (e.g. another model)")
    a = ap.parse_args()
    pattern, gt_file, out_name = SETS[a.set]
    gt = json.loads((DATA_DIR / gt_file).read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    res = {"gt_count": len(gt), "files": len(list(SRC_DIR.glob(pattern))), "runs": {}}
    if a.append and (OUT / f"{out_name}.json").exists():
        old = json.loads((OUT / f"{out_name}.json").read_text())
        res["runs"] = old["runs"]
        if "retrieval" in old:
            res["retrieval"] = old["retrieval"]
    for mode in a.modes:
        for model in ([None] if mode == "tools" else a.models):
            name = mode if mode == "tools" else f"{mode} / {model}"
            print("running", name, flush=True)
            opts = {} if mode == "tools" else {"history_k": a.history_k, "focus_pass": a.focus}
            findings, times = run_reviews(mode, model or LLM_MODEL, pattern, **opts)
            (OUT / f"findings_{a.set}_{name.replace(' / ', '_').replace(':', '-')}.json").write_text(json.dumps(findings, indent=1))
            res["runs"][name] = {"score": score(findings, gt), "checks": extra_checks(findings, gt),
                                 "avg_seconds_per_file": round(sum(times.values()) / len(times), 1), "seconds": times}
    if not a.no_retrieval:
        res["retrieval"] = retrieval_hit_rate()
    (OUT / f"{out_name}.json").write_text(json.dumps(res, indent=2))
    (OUT / f"{out_name}.md").write_text(to_markdown(res))
    print(to_markdown(res))


if __name__ == "__main__":
    main()
