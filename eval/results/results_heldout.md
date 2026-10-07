# Evaluation results

Answer key: 10 planted defects in 3 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tools | 4 | 3 | 6 | 57% | 40% | 47% | 0 | - | - | 0.3 | 57% / 40% / 47% |
| hybrid / qwen2.5-coder:7b | 6 | 5 | 4 | 55% | 60% | 57% | 0 | 100% | - | 79.0 | 55% / 60% / 57% |

## Per category: tools

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 0 | 0 | 2 | 0% | 0% |
| out-of-bounds | 0 | 0 | 2 | 0% | 0% |
| resource-leak | 1 | 0 | 0 | 100% | 100% |
| invalid-state | 0 | 0 | 1 | 0% | 0% |
| integer-overflow | 0 | 1 | 1 | 0% | 0% |
| uninitialised-var | 1 | 1 | 0 | 50% | 100% |
| insecure-api | 1 | 0 | 0 | 100% | 100% |
| misra | 1 | 1 | 0 | 50% | 100% |

Precision by confidence level: High - (0/0), Medium 57% (4/7), Low - (0/0)

Missed: H-01, H-02, H-03, H-04, H-05, H-06

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 0 | 0 | 2 | 0% | 0% |
| out-of-bounds | 1 | 1 | 1 | 50% | 50% |
| resource-leak | 1 | 0 | 0 | 100% | 100% |
| invalid-state | 1 | 0 | 0 | 100% | 100% |
| integer-overflow | 0 | 2 | 1 | 0% | 0% |
| uninitialised-var | 1 | 1 | 0 | 50% | 100% |
| insecure-api | 1 | 0 | 0 | 100% | 100% |
| misra | 1 | 1 | 0 | 50% | 100% |

Precision by confidence level: High 33% (1/3), Medium 62% (5/8), Low - (0/0)

Missed: H-02, H-03, H-04, H-05
