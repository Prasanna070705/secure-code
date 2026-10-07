PY := .venv/bin/python

.PHONY: setup test index api ui eval logs

setup:
	python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
	brew list cppcheck >/dev/null 2>&1 || brew install cppcheck
	ollama pull qwen2.5-coder:7b && ollama pull nomic-embed-text

test:
	$(PY) -m pytest -q
	$(MAKE) -C data/ecu_src test clean

logs:
	./scripts/gen_logs.sh

index:
	$(PY) -m app.ingest

api:
	.venv/bin/uvicorn app.api:app --host 127.0.0.1 --port 8000

ui:
	.venv/bin/streamlit run ui/streamlit_app.py --server.address 127.0.0.1

eval:
	$(PY) -m eval.run_eval
