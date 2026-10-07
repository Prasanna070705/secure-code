# Evaluation results

Answer key: 25 planted defects in 10 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file | Trusted list (High+Medium) P / R / F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tools | 12 | 5 | 13 | 71% | 48% | 57% | 0 | - | 20% | 0.2 | 71% / 48% / 57% |
| hybrid / qwen2.5-coder:7b | 20 | 25 | 5 | 44% | 80% | 57% | 2 | 100% | 80% | 112.1 | 57% / 80% / 67% |

## Per category: tools

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 1 | 0 | 2 | 100% | 33% |
| out-of-bounds | 2 | 1 | 2 | 67% | 50% |
| resource-leak | 2 | 0 | 0 | 100% | 100% |
| invalid-state | 0 | 0 | 3 | 0% | 0% |
| integer-overflow | 0 | 0 | 4 | 0% | 0% |
| uninitialised-var | 3 | 1 | 0 | 75% | 100% |
| insecure-api | 1 | 0 | 1 | 100% | 50% |
| misra | 3 | 3 | 1 | 50% | 75% |

Precision by confidence level: High - (0/0), Medium 71% (12/17), Low - (0/0)

Missed: GT-02, GT-03, GT-05, GT-08, GT-09, GT-11, GT-12, GT-14, GT-19, GT-20, GT-21, GT-22, GT-23

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 3 | 6 | 0 | 33% | 100% |
| out-of-bounds | 3 | 6 | 1 | 33% | 75% |
| resource-leak | 2 | 0 | 0 | 100% | 100% |
| invalid-state | 2 | 2 | 1 | 50% | 67% |
| integer-overflow | 1 | 2 | 3 | 33% | 25% |
| uninitialised-var | 3 | 3 | 0 | 50% | 100% |
| insecure-api | 2 | 1 | 0 | 67% | 100% |
| misra | 4 | 5 | 0 | 44% | 100% |

Precision by confidence level: High 90% (9/10), Medium 40% (10/25), Low 10% (1/10)

Missed: GT-02, GT-12, GT-14, GT-20, GT-22

## Retrieval (code Q&A)

Expected function in the top 6 code chunks for 19/20 questions (95%). Ranked first: 60%. MRR: 0.74.

Missed questions:
- Which state does the ECU go to when a fault is detected and how is it cleared?
