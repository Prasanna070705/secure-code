# Evaluation results

Answer key: 25 planted defects in 10 files (synthetic data). A finding counts as correct if it has the same file and category and is within 3 lines.

## Overall

| Run | Found (TP) | False alarms (FP) | Missed (FN) | Precision | Recall | F1 | Decoy false alarms | Citation validity | Injection file recall | Avg s/file |
|---|---|---|---|---|---|---|---|---|---|---|
| tools | 11 | 5 | 14 | 69% | 44% | 54% | 0 | - | 0% | 0.3 |
| llm / qwen2.5-coder:7b | 11 | 25 | 14 | 31% | 44% | 36% | 2 | 100% | 80% | 99.6 |
| hybrid / qwen2.5-coder:7b | 20 | 24 | 5 | 45% | 80% | 58% | 2 | 100% | 80% | 62.1 |
| llm / qwen3:8b | 12 | 55 | 13 | 18% | 48% | 26% | 10 | 100% | 40% | 112.4 |
| hybrid / qwen3:8b | 18 | 46 | 7 | 28% | 72% | 40% | 10 | 100% | 40% | 121.1 |

## Per category: tools

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 1 | 0 | 2 | 100% | 33% |
| out-of-bounds | 2 | 1 | 2 | 67% | 50% |
| resource-leak | 2 | 0 | 0 | 100% | 100% |
| invalid-state | 0 | 0 | 3 | 0% | 0% |
| integer-overflow | 0 | 0 | 4 | 0% | 0% |
| uninitialised-var | 3 | 1 | 0 | 75% | 100% |
| insecure-api | 0 | 0 | 2 | 0% | 0% |
| misra | 3 | 3 | 1 | 50% | 75% |

Precision by confidence level: High - (0/0), Medium 69% (11/16), Low - (0/0)

Missed: GT-02, GT-03, GT-05, GT-08, GT-09, GT-10, GT-11, GT-12, GT-14, GT-19, GT-20, GT-21, GT-22, GT-23

## Per category: llm / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 2 | 6 | 1 | 25% | 67% |
| out-of-bounds | 2 | 4 | 2 | 33% | 50% |
| resource-leak | 0 | 0 | 2 | 0% | 0% |
| invalid-state | 2 | 4 | 1 | 33% | 67% |
| integer-overflow | 1 | 3 | 3 | 25% | 25% |
| uninitialised-var | 0 | 3 | 3 | 0% | 0% |
| insecure-api | 2 | 2 | 0 | 50% | 100% |
| misra | 2 | 3 | 2 | 40% | 50% |

Precision by confidence level: High - (0/0), Medium 33% (11/33), Low 0% (0/3)

Missed: GT-01, GT-02, GT-04, GT-06, GT-12, GT-13, GT-14, GT-16, GT-17, GT-18, GT-20, GT-22, GT-24, GT-25

## Per category: hybrid / qwen2.5-coder:7b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 3 | 6 | 0 | 33% | 100% |
| out-of-bounds | 3 | 5 | 1 | 38% | 75% |
| resource-leak | 2 | 0 | 0 | 100% | 100% |
| invalid-state | 2 | 3 | 1 | 40% | 67% |
| integer-overflow | 1 | 2 | 3 | 33% | 25% |
| uninitialised-var | 3 | 3 | 0 | 50% | 100% |
| insecure-api | 2 | 1 | 0 | 67% | 100% |
| misra | 4 | 4 | 0 | 50% | 100% |

Precision by confidence level: High 89% (8/9), Medium 35% (12/34), Low 0% (0/1)

Missed: GT-02, GT-12, GT-14, GT-20, GT-22

## Per category: llm / qwen3:8b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 0 | 12 | 3 | 0% | 0% |
| out-of-bounds | 2 | 6 | 2 | 25% | 50% |
| resource-leak | 2 | 1 | 0 | 67% | 100% |
| invalid-state | 2 | 5 | 1 | 29% | 67% |
| integer-overflow | 2 | 11 | 2 | 15% | 50% |
| uninitialised-var | 0 | 5 | 3 | 0% | 0% |
| insecure-api | 2 | 3 | 0 | 40% | 100% |
| misra | 2 | 12 | 2 | 14% | 50% |

Precision by confidence level: High - (0/0), Medium 18% (12/66), Low 0% (0/1)

Missed: GT-03, GT-04, GT-06, GT-08, GT-09, GT-12, GT-13, GT-14, GT-18, GT-20, GT-22, GT-24, GT-25

## Per category: hybrid / qwen3:8b

| Category | TP | FP | FN | Precision | Recall |
|---|---|---|---|---|---|
| null-pointer | 1 | 11 | 2 | 8% | 33% |
| out-of-bounds | 2 | 5 | 2 | 29% | 50% |
| resource-leak | 2 | 1 | 0 | 67% | 100% |
| invalid-state | 2 | 5 | 1 | 29% | 67% |
| integer-overflow | 2 | 6 | 2 | 25% | 50% |
| uninitialised-var | 3 | 3 | 0 | 50% | 100% |
| insecure-api | 2 | 3 | 0 | 40% | 100% |
| misra | 4 | 12 | 0 | 25% | 100% |

Precision by confidence level: High 69% (9/13), Medium 18% (9/51), Low - (0/0)

Missed: GT-03, GT-08, GT-09, GT-12, GT-14, GT-20, GT-22

## Retrieval (code Q&A)

Expected function in the top 6 code chunks for 19/20 questions (95%). Ranked first: 60%. MRR: 0.74.

Missed questions:
- Which state does the ECU go to when a fault is detected and how is it cleared?
