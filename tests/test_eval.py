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
