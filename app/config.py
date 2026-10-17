"""Project paths and local-only service settings."""
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
STATE_DIR = Path(os.environ.get("SECURE_CODE_STATE_DIR", ROOT)).expanduser()
SRC_DIR = Path(os.environ.get("SECURE_CODE_SRC_DIR", DATA_DIR / "ecu_src")).expanduser()
CHROMA_DIR = STATE_DIR / "chroma_db"
DB_PATH = STATE_DIR / "assistant.sqlite"
OUTBOX_DIR = STATE_DIR / "outbox"

# The default keeps the native development setup local; Docker overrides this with its private service name.
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
LLM_MODEL = "qwen2.5-coder:7b"
EMBED_MODEL = "nomic-embed-text"
