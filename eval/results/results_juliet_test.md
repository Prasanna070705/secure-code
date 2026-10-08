# Evaluation results

Answer key: 24 planted defects in 36 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hybrid / qwen2.5-coder:7b | 23 | 47 | 1 | 33% | 96% | 49% | 0 | 100% | - | 284.6 | 45% / 83% / 59% |

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 4 | 6 | 0 | 40% | 100% |
| out-of-bounds | 4 | 13 | 0 | 24% | 100% |
| resource-leak | 4 | 6 | 0 | 40% | 100% |
| invalid-state | 0 | 0 | 0 | 0% | 0% |
| integer-overflow | 4 | 11 | 0 | 27% | 100% |
| uninitialised-var | 3 | 3 | 1 | 50% | 75% |
| insecure-api | 4 | 2 | 0 | 67% | 100% |
| misra | 0 | 6 | 0 | 0% | 0% |

Precision by confidence level: High 92% (11/12), Medium 28% (9/32), Low 12% (3/26)

Missed: JU-039
