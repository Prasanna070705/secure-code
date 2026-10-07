from urllib.parse import urlparse

from app.config import OLLAMA_URL
from app.schema import CATEGORIES


def test_ollama_is_local():
    assert urlparse(OLLAMA_URL).hostname in ("127.0.0.1", "localhost")


def test_categories():
    assert len(CATEGORIES) == 8
