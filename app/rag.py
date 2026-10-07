"""Authorized retrieval over the local index and cited code Q&A."""
import re

from app.db import is_allowed
from app.ingest import collection, embed
from app.llm import QA_SYSTEM, chat, wrap_untrusted
from app.schema import Chunk


def _search(kind: str, query: str, n: int) -> list[tuple[Chunk, float]]:
    res = collection(kind).query(query_embeddings=embed(["search_query: " + query]), n_results=n)
    out = []
    for cid, doc, meta, dist in zip(res["ids"][0], res["documents"][0], res["metadatas"][0], res["distances"][0]):
        out.append(({"id": cid, "kind": meta["kind"], "text": doc, "path": meta["path"],
                     "function": meta["function"] or None, "start_line": meta["start_line"],
                     "end_line": meta["end_line"]}, dist))
    return out


def retrieve(query: str, user: dict, kinds=("code", "rules", "history"), k: int = 6) -> list[Chunk]:
    """Up to k code chunks plus a few rules/history, by similarity; code the user may not see is dropped first."""
    quota = {"code": k, "rules": max(1, k // 3), "history": max(1, k // 6)}
    hits = []
    for kind in kinds:
        allowed = [(c, d) for c, d in _search(kind, query, 4 * k) if c["kind"] != "code" or is_allowed(user, c["path"])]
        hits += allowed[:quota[kind]]
    return [c for c, _ in sorted(hits, key=lambda h: h[1])]


def _context(chunks: list[Chunk]) -> str:
    return "\n\n".join(f"[{c['id']}]\n" + (wrap_untrusted(c["text"]) if c["kind"] == "code" else c["text"])
                       for c in chunks)


def answer(question: str, user: dict) -> dict:
    chunks = retrieve(question, user)
    reply = chat(QA_SYSTEM, f"Context chunks:\n\n{_context(chunks)}\n\nQuestion: {question}")
    by_id = {c["id"]: c for c in chunks}
    cited = list(dict.fromkeys(i for i in re.findall(r"\[([^\]\[]+)\]", reply) if i in by_id))
    return {"answer": reply, "citations": cited, "sources": [by_id[i] for i in cited]}
