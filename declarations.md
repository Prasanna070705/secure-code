# Academic Integrity and AI-Tool Usage Declaration

Case study: **CS4 Secure Code Debugging and Review Assistant**
Student: Dasigi Prasanna Jagannath · Roll No. CB.AI.U4AID23065 · prasanna123sonu@gmail.com  
University: Amrita Vishwa Vidyapeetham

## 1. Academic integrity

I declare that this submission is my own work. All external code, datasets, models and documents are cited
below; results are not fabricated; individual contributions are accurately stated. I can explain all submitted work.

All input data in `data/` is **synthetic** and was created for this project. No real company source code was used.

Signature: ______________________  Date: ______________

## 2. AI tools and pre-trained models used

Fill in the last column only after you have checked the item yourself (read it, run it, and can explain it).

| AI Tool / Model | Purpose | Artifact affected | How the output was verified | Verified by student (Y/N) |
|---|---|---|---|---|
| Claude Code (Claude Opus 5.5, Anthropic) | Coding assistant: design spec, implementation plan, Python/C code, synthetic data, tests, documentation drafts | All files in this repository | 93 automated Python tests + C unit tests; evaluation runs; manual walkthrough of the UI | |
| Claude Code plugins: superpowers (brainstorming, planning, TDD), ponytail (simplicity), code-review, frontend-design | Process guidance, over-engineering checks, bug-finding reviews, UI design guidance | Plan, code structure, review fixes, UI | Each review finding was reproduced with a failing test before fixing | |
| Qwen2.5-Coder 7B Instruct (Alibaba, via Ollama, local) | Runtime LLM: code review, Q&A, summaries, log explanations | Outputs shown in the app and in `eval/results/` | Scored against the ground-truth answer key; all outputs require human approval | |
| nomic-embed-text (Nomic AI, via Ollama, local) | Runtime embeddings for retrieval | `chroma_db/` index | Retrieval hit-rate on `eval/questions.json` | |
| Qwen3 8B (via Ollama, local) | Comparison model in evaluation only (if run) | `eval/results/` | Same evaluation as above | |

## 3. Third-party software and assets (all free / open source)

| Item | Licence | Use |
|---|---|---|
| Ollama | MIT | Local model runtime |
| ChromaDB | Apache 2.0 | Local vector database |
| FastAPI, Uvicorn, Pydantic | MIT / BSD | API service |
| Streamlit | Apache 2.0 | User interface |
| cppcheck (+ MISRA add-on) | GPL-3.0 (used as an external tool) | Static analysis |
| clang / LLVM | Apache 2.0 with LLVM exception | Compiler and static analyzer |
| Barlow, Barlow Semi Condensed, JetBrains Mono fonts | SIL Open Font License 1.1 | UI typography (bundled in `ui/static`) |
| NIST Juliet C/C++ Test Suite v1.3 (NIST SARD) | Public domain | 72 sampled test cases as an independent benchmark (`data/ecu_src/juliet/`, sources listed in `data/juliet_manifest.json`) |
| MISRA C:2012, CERT C | Referenced by rule number only | Rule texts were not copied; the internal guideline is written in our own words |
