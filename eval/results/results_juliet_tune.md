# Evaluation results

Answer key: 24 planted defects in 36 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hybrid / qwen2.5-coder:7b | 21 | 70 | 3 | 23% | 88% | 37% | 0 | 100% | - | 30.0 | 30% / 83% / 44% |

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 4 | 8 | 0 | 33% | 100% |
| out-of-bounds | 3 | 17 | 1 | 15% | 75% |
| resource-leak | 4 | 6 | 0 | 40% | 100% |
| invalid-state | 0 | 1 | 0 | 0% | 0% |
| integer-overflow | 4 | 8 | 0 | 33% | 100% |
| uninitialised-var | 2 | 3 | 2 | 40% | 50% |
| insecure-api | 4 | 8 | 0 | 33% | 100% |
| misra | 0 | 19 | 0 | 0% | 0% |

Precision by confidence level: High 52% (12/23), Medium 18% (8/44), Low 4% (1/24)

Missed: JU-013, JU-045, JU-047
