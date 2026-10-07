# Evaluation results

Answer key: 7 planted defects in 2 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tools | 1 | 1 | 6 | 50% | 14% | 22% | 0 | - | - | 0.3 | 50% / 14% / 22% |
| hybrid / qwen2.5-coder:7b | 4 | 4 | 3 | 50% | 57% | 53% | 0 | 100% | - | 75.5 | 80% / 57% / 67% |

## Per category: tools

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 1 | 0 | 1 | 100% | 50% |
| out-of-bounds | 0 | 0 | 1 | 0% | 0% |
| resource-leak | 0 | 0 | 0 | 0% | 0% |
| invalid-state | 0 | 0 | 1 | 0% | 0% |
| integer-overflow | 0 | 0 | 2 | 0% | 0% |
| uninitialised-var | 0 | 0 | 0 | 0% | 0% |
| insecure-api | 0 | 0 | 1 | 0% | 0% |
| misra | 0 | 1 | 0 | 0% | 0% |

Precision by confidence level: High - (0/0), Medium 50% (1/2), Low - (0/0)

Missed: J-01, J-02, J-04, J-05, J-06, J-07

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 2 | 0 | 0 | 100% | 100% |
| out-of-bounds | 1 | 2 | 0 | 33% | 100% |
| resource-leak | 0 | 0 | 0 | 0% | 0% |
| invalid-state | 0 | 0 | 1 | 0% | 0% |
| integer-overflow | 1 | 1 | 1 | 50% | 50% |
| uninitialised-var | 0 | 0 | 0 | 0% | 0% |
| insecure-api | 0 | 0 | 1 | 0% | 0% |
| misra | 0 | 1 | 0 | 0% | 0% |

Precision by confidence level: High 100% (1/1), Medium 75% (3/4), Low 0% (0/3)

Missed: J-05, J-06, J-07
