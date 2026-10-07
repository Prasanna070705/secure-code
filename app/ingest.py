"""Split code, guidelines and past findings into chunks and store them in a local ChromaDB index."""
import json
import re
from pathlib import Path

import requests

from app.config import CHROMA_DIR, DATA_DIR, EMBED_MODEL, OLLAMA_URL, SRC_DIR
from app.schema import Chunk

# A function definition header starts at column 0 and has no trailing ';'.
FUNC_HEADER = re.compile(r"^[A-Za-z_][\w\s\*]*?\b(\w+)\s*\([^;]*\)\s*\{?\s*$")
STRIP = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//.*')


def _code_only(lines: list[str]) -> list[str]:
    """Same lines with strings, char literals and comments removed, so braces can be counted."""
    out, in_block = [], False
    for line in lines:
        res, i = "", 0
        while i < len(line):
            if in_block:
                end = line.find("*/", i)
                i, in_block = (len(line), True) if end < 0 else (end + 2, False)
            elif line.startswith("//", i):
                break
            elif line.startswith("/*", i):
                i, in_block = i + 2, True
            elif line[i] in "\"'":
                m = STRIP.match(line, i)
                i = m.end() if m else len(line)
            else:
                res += line[i]
                i += 1
        out.append(res)
    return out


def _numbered(lines: list[str], start: int) -> str:
    return "\n".join(f"{start + i}: {l}" for i, l in enumerate(lines))


# ponytail: regex+brace chunker fits our synthetic C; swap for tree-sitter for macro-heavy real code.
def chunk_c_file(path: Path, rel: str) -> list[Chunk]:
    lines = path.read_text().splitlines()
    code = _code_only(lines)
    chunks: list[Chunk] = []
    outside: list[int] = []
    i = 0
    while i < len(lines):
        m = FUNC_HEADER.match(code[i])
        has_body = m and ("{" in code[i] or (i + 1 < len(code) and code[i + 1].strip() == "{"))
        if not has_body:
            outside.append(i)
            i += 1
            continue
        depth, j, opened = 0, i, False
        while j < len(lines):
            depth += code[j].count("{") - code[j].count("}")
            opened = opened or "{" in code[j]
            if opened and depth == 0:
                break
            j += 1
        chunks.append({"id": f"{rel}:{i + 1}-{j + 1}", "kind": "code", "path": rel, "function": m.group(1),
                       "start_line": i + 1, "end_line": j + 1, "text": _numbered(lines[i:j + 1], i + 1)})
        i = j + 1
    head = "\n".join(f"{n + 1}: {lines[n]}" for n in outside if lines[n].strip())
    if head:
        chunks.insert(0, {"id": f"{rel}:header", "kind": "code", "path": rel, "function": None,
                          "start_line": 1, "end_line": len(lines), "text": head})
    return chunks


def chunk_guidelines(md: str) -> list[Chunk]:
    chunks = []
    for part in re.split(r"(?m)^(?=## ECU-R\d\d:)", md):
        m = re.match(r"## (ECU-R\d\d):", part)
        if m:
            chunks.append({"id": m.group(1), "kind": "rule", "path": "guidelines/coding_guideline.md",
                           "function": None, "start_line": 0, "end_line": 0, "text": part.strip()})
    return chunks


def chunk_history(items: list[dict]) -> list[Chunk]:
    return [{"id": h["id"], "kind": "history", "path": "history/approved_findings.json", "function": h["function"],
             "file": h["file"], "start_line": 0, "end_line": 0,
             "text": f"{h['id']} [{h['category']}, {h['rule']}] {h['file']}:{h['function']} - "
                     f"Finding: {h['finding']} Resolution: {h['resolution']}"} for h in items]


def embed(texts: list[str]) -> list[list[float]]:
    from app.llm import LLMUnavailable
    try:
        r = requests.post(f"{OLLAMA_URL}/api/embed", json={"model": EMBED_MODEL, "input": texts}, timeout=300)
    except requests.RequestException as e:
        raise LLMUnavailable("Local search model unavailable: start Ollama") from e
    if r.status_code == 404:
        raise LLMUnavailable(f"Local search model missing: run 'ollama pull {EMBED_MODEL}'")
    r.raise_for_status()
    return r.json()["embeddings"]


def all_chunks() -> dict[str, list[Chunk]]:
    code = [c for p in sorted(SRC_DIR.glob("*.[ch]")) for c in chunk_c_file(p, p.name)]
    rules = chunk_guidelines((DATA_DIR / "guidelines" / "coding_guideline.md").read_text())
    hist = chunk_history([h for f in sorted((DATA_DIR / "history").glob("*.json")) for h in json.loads(f.read_text())])
    return {"code": code, "rules": rules, "history": hist}


def collection(name: str, client=None):
    import chromadb
    client = client or chromadb.PersistentClient(path=str(CHROMA_DIR))
    return client.get_or_create_collection(name, metadata={"hnsw:space": "cosine"})


def build_index() -> dict[str, int]:
    import chromadb
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    # Embed first: if Ollama is down, the existing index is left untouched.
    data = {name: (chunks, embed([f"search_document: {c['path']} {c['function'] or ''}\n{c['text']}" for c in chunks]))
            for name, chunks in all_chunks().items()}
    for name, (chunks, vectors) in data.items():
        if name in [c.name for c in client.list_collections()]:
            client.delete_collection(name)
        collection(name, client).add(
            ids=[c["id"] for c in chunks], documents=[c["text"] for c in chunks], embeddings=vectors,
            metadatas=[{"kind": c["kind"], "path": c["path"], "function": c["function"] or "", "file": c.get("file", ""),
                        "start_line": c["start_line"], "end_line": c["end_line"]} for c in chunks])
    return {name: len(chunks) for name, (chunks, _) in data.items()}


if __name__ == "__main__":
    print(build_index())
