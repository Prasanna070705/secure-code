"""Project paths and local-only service settings."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SRC_DIR = DATA_DIR / "ecu_src"
CHROMA_DIR = ROOT / "chroma_db"
DB_PATH = ROOT / "assistant.sqlite"
OUTBOX_DIR = ROOT / "outbox"

# Everything stays on this machine: Ollama is only ever reached on loopback.
OLLAMA_URL = "http://127.0.0.1:11434"
LLM_MODEL = "qwen2.5-coder:7b"
EMBED_MODEL = "nomic-embed-text"
