<p align="center"><img src="report/media/secure_code_logo.png" width="320" alt="Secure Code logo"></p>

# Secure Code: Debugging and Review Assistant (Case Study 4)

A locally hosted AI assistant that helps ECU software engineers understand, debug and review C code. It
combines deterministic static analysis (cppcheck + MISRA add-on, clang analyzer, compiler warnings) with a local
LLM grounded by retrieval over the code, an internal coding guideline and past approved findings. Every finding
cites its evidence and rule, carries a confidence level, and needs a human decision. Suggested fixes must build,
clear a re-scan and pass unit tests before they can be marked fixed.

**Nothing leaves the machine.** The model runs in Ollama on `127.0.0.1`, the vector index is a local ChromaDB
folder, and the API and UI listen on `127.0.0.1` only. No cloud service or paid API is used.

All input data is **synthetic** (made up for this project); see `data/`.

## Prerequisites (macOS)

- Python 3.12 (`brew install python@3.12`)
- [Ollama](https://ollama.com) (free), running
- Homebrew (installs `cppcheck`), Xcode command-line tools (`clang`, `make`)
- About 6 GB of disk for the models; 16 GB RAM recommended

## Setup and run

```sh
make setup      # venv + Python packages + cppcheck + both Ollama models (one-time, ~5 GB download)
make index      # build the local search index (code, guideline rules, past findings)
make test       # 93 Python tests + C unit tests

make api        # terminal 1: backend on http://127.0.0.1:8000
make ui         # terminal 2: open http://127.0.0.1:8501
```

## Run locally with Docker

Install and start Docker Desktop, then from the project directory run:

```sh
docker compose up --build -d
```

Open [http://localhost:8501](http://localhost:8501). The first launch downloads the Ollama image and the two local
models (about 6 GB), then builds the searchable code index; allow a few minutes for startup. Inference stays on this
device after setup. The web UI is published on `127.0.0.1` only; the API and Ollama are reachable only inside the
Compose network. The default demo accounts are listed above.

Docker keeps the Ollama models, application database and review exports, and edited source files in named volumes,
so they survive container replacement and restarts. To stop the app, run `docker compose down`. To start it again,
run `docker compose up -d`. Avoid `docker compose down -v` unless you intend to erase the stored application data.

To use another local port, run `SECURE_CODE_PORT=8502 docker compose up -d` and open
`http://localhost:8502`.

Demo accounts: `dev1` / `dev1pass` (developer, sees can_handler, sensor_adc, uds_parser) and `lead1` / `lead1pass`
(reviewer, sees everything and the activity log).

```sh
make eval       # full evaluation: tools-only, LLM-only, hybrid; writes eval/results/results.md
.venv/bin/python -m eval.run_eval --models qwen2.5-coder:7b qwen3:8b   # compare two models
make logs       # regenerate data/logs/build.log and cppcheck.xml
```

## Isolation checklist for the demo

- Disk encryption: **not enabled on the demo machine.** For real use, turn on macOS FileVault (System Settings →
  Privacy & Security → FileVault) so code and the index are encrypted at rest.
- Services bound to `127.0.0.1` only (see `Makefile`, `.streamlit/config.toml`, `app/config.py`).
- Turn Wi-Fi off after setup: the whole demo works offline (fonts are bundled in `ui/static`).
- Streamlit usage statistics are disabled (`gatherUsageStats = false`).

## Project layout

| Path | What it is |
|---|---|
| `app/config.py`, `app/schema.py` | Paths, local-only settings, shared record shapes |
| `app/ingest.py` | Splits code into per-function chunks, guideline into rules; builds the ChromaDB index |
| `app/rag.py` | Authorized retrieval and cited code Q&A |
| `app/analyzers.py` | cppcheck / clang / compiler-warning runners and parsers |
| `app/llm.py` | Ollama client, prompt-injection guards, strict JSON validation of model output |
| `app/review.py` | Hybrid review engine: merge tool + LLM findings, confidence rule, summaries |
| `app/fixcheck.py` | Tries a fix in a temporary copy: build, re-scan, unit tests |
| `app/db.py` | SQLite: users (scrypt hashes), findings + status, audit log, path authorization |
| `app/api.py` | FastAPI service |
| `ui/streamlit_app.py`, `ui/glossary.py` | Engineering UI and the plain-English glossary |
| `data/ecu_src/` | Synthetic ECU C code (10 modules) with 25 planted defects and C unit tests |
| `data/ground_truth.json` | Answer key for the planted defects |
| `data/guidelines/coding_guideline.md` | Internal coding guideline (30 rules, own wording, MISRA numbers referenced) |
| `data/history/approved_findings.json` | Synthetic past approved review findings |
| `eval/` | Evaluation harness, Q&A test questions, results |
| `data/ecu_src/heldout*/`, `data/ecu_src/juliet/` | Held-out sets and the NIST Juliet benchmark subset (built by `scripts/prepare_juliet.py`) |
| `docs/HOW_IT_WORKS.md` | Plain-English walkthrough and Q&A preparation |
| `report/` | Technical report and demo video script |
| `declarations.md` | Academic integrity and AI-tool usage declarations |
