from eval.run_eval import match, prf

GT = [{"id": "GT-1", "file": "a.c", "line": 10, "category": "null-pointer"},
      {"id": "GT-2", "file": "a.c", "line": 40, "category": "misra"}]


def f(line, cat="null-pointer", file="a.c"):
    return {"file": file, "line": line, "category": cat}


def test_exact_and_tolerance():
    assert match([f(10)], GT)["tp"] == 1
    assert match([f(13)], GT)["tp"] == 1
    assert match([f(14)], GT) == {"tp": 0, "fp": 1, "fn": 2, "matched": [], "fps": [f(14)]}


def test_wrong_category_or_file_is_fp():
    r = match([f(10, cat="misra"), f(10, file="b.c")], GT)
    assert (r["tp"], r["fp"], r["fn"]) == (0, 2, 2)


def test_each_gt_matched_once():
    r = match([f(10), f(11)], GT)
    assert (r["tp"], r["fp"], r["fn"]) == (1, 1, 1)


def test_prf_zero_safe():
    assert prf(0, 0, 0) == (0.0, 0.0, 0.0)
    assert prf(1, 1, 1) == (0.5, 0.5, 0.5)


def test_rank_metrics():
    from eval.run_eval import rank_metrics
    ranks = [1, 3, None, 2]  # rank of expected chunk per question (None = not retrieved)
    m = rank_metrics(ranks, k=3)
    assert m["mrr"] == (1 + 1 / 3 + 0 + 1 / 2) / 4
    assert m["recall_at_1"] == 0.25 and m["recall_at_k"] == 0.75


def test_citation_validity_counts_reviewed_file_chunks():
    from eval.run_eval import extra_checks
    fs = [{"file": "heldout/door_lock.c", "function": "lock_get_state", "line": 21, "category": "misra",
           "message": "", "source": "llm", "citations": ["heldout/door_lock.c:20-23", "ECU-R13"]}]
    assert extra_checks(fs, [])["citation_validity"] == 1.0


def test_trusted_score_excludes_low_confidence():
    from eval.run_eval import score
    gt = [{"id": "G1", "file": "a.c", "line": 10, "category": "misra"}]
    fs = [{"file": "a.c", "line": 10, "category": "misra", "confidence": "High"},
          {"file": "a.c", "line": 50, "category": "misra", "confidence": "Low"}]
    assert score(fs, gt)["trusted"]["fp"] == 0 and score(fs, gt)["fp"] == 1
