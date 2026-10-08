# Evaluation results

Answer key: 24 planted defects in 36 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tools | 14 | 10 | 10 | 58% | 58% | 58% | 0 | - | - | 0.2 | 58% / 58% / 58% |
| hybrid / qwen2.5-coder:7b | 20 | 37 | 4 | 35% | 83% | 49% | 0 | 100% | - | 22.3 | 51% / 75% / 61% |

## Per category: tools

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 4 | 1 | 0 | 80% | 100% |
| out-of-bounds | 0 | 0 | 4 | 0% | 0% |
| resource-leak | 4 | 3 | 0 | 57% | 100% |
| invalid-state | 0 | 0 | 0 | 0% | 0% |
| integer-overflow | 0 | 0 | 4 | 0% | 0% |
| uninitialised-var | 2 | 0 | 2 | 100% | 50% |
| insecure-api | 4 | 0 | 0 | 100% | 100% |
| misra | 0 | 6 | 0 | 0% | 0% |

Precision by confidence level: High - (0/0), Medium 58% (14/24), Low - (0/0)

Missed: JU-015, JU-019, JU-022, JU-024, JU-039, JU-043, JU-051, JU-055, JU-058, JU-060

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 4 | 9 | 0 | 31% | 100% |
| out-of-bounds | 3 | 9 | 1 | 25% | 75% |
| resource-leak | 4 | 5 | 0 | 44% | 100% |
| invalid-state | 0 | 0 | 0 | 0% | 0% |
| integer-overflow | 2 | 3 | 2 | 40% | 50% |
| uninitialised-var | 3 | 2 | 1 | 60% | 75% |
| insecure-api | 4 | 2 | 0 | 67% | 100% |
| misra | 0 | 7 | 0 | 0% | 0% |

Precision by confidence level: High 73% (11/15), Medium 30% (6/20), Low 14% (3/22)

Missed: JU-019, JU-039, JU-051, JU-055
