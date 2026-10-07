"""Authorized retrieval over the local index and cited code Q&A."""
import re

from app.config import SRC_DIR
from app.db import is_allowed
from app.ingest import collection, embed
from app.llm import QA_SYSTEM, chat, wrap_untrusted
from app.schema import Chunk


def _search(kind: str, query: str, n: int) -> list[tuple[Chunk, float]]:
    res = collection(kind).query(query_embeddings=embed(["search_query: " + query]), n_results=n)
    out = []
    for cid, doc, meta, dist in zip(res["ids"][0], res["documents"][0], res["metadatas"][0], res["distances"][0]):
        out.append(({"id": cid, "kind": meta["kind"], "text": doc, "path": meta["path"],
                     "function": meta["function"] or None, "file": meta.get("file", ""), "start_line": meta["start_line"],
                     "end_line": meta["end_line"]}, dist))
    return out


def _visible(c: Chunk, user: dict) -> bool:
    """Code needs path access; past findings about a file in this repo need access to that file."""
    if c["kind"] == "code":
        return is_allowed(user, c["path"])
    f = c.get("file")
    return not (c["kind"] == "history" and f and (SRC_DIR / f).exists() and not is_allowed(user, f))


def retrieve(query: str, user: dict, kinds=("code", "rules", "history"), k: int = 6) -> list[Chunk]:
    """Up to k code chunks plus a few rules/history, by similarity; code the user may not see is dropped first."""
    quota = {"code": k, "rules": max(1, k // 3), "history": max(1, k // 6)}
    hits = []
    for kind in kinds:
        allowed = [(c, d) for c, d in _search(kind, query, 4 * k) if _visible(c, user)]
        hits += allowed[:quota[kind]]
    return [c for c, _ in sorted(hits, key=lambda h: h[1])]


def _context(chunks: list[Chunk]) -> str:
    return "\n\n".join(f"[{c['id']}]\n" + (wrap_untrusted(c["text"]) if c["kind"] == "code" else c["text"])
                       for c in chunks)


HISTORY_TURNS = 3  # earlier exchanges sent with a follow-up question
CONV = re.compile(r"<(\s*/?\s*conversation\s*)>", re.I)


def _conversation(history: list[dict]) -> str:
    """Last few exchanges as a data block; any fake delimiter inside them is escaped."""
    turns = [f"User: {h.get('question', '')[:500]}\nAssistant: {h.get('answer', '')[:1500]}" for h in history]
    return "<conversation>\n" + CONV.sub(r"&lt;\1&gt;", "\n\n".join(turns)) + "\n</conversation>\n\n"


def answer(question: str, user: dict, history: list[dict] | None = None) -> dict:
    """Cited answer. `history` (earlier question/answer pairs) lets follow-ups like 'explain that' work."""
    history = (history or [])[-HISTORY_TURNS:]
    # A follow-up such as "explain that more simply" has no topic words of its own: search with the last question too.
    query = f"{history[-1].get('question', '')} {question}" if history else question
    chunks = retrieve(query, user)
    conv = _conversation(history) if history else ""
    reply = chat(QA_SYSTEM, f"{conv}Context chunks:\n\n{_context(chunks)}\n\nQuestion: {question}")
    by_id = {c["id"]: c for c in chunks}
    cited = list(dict.fromkeys(i for i in re.findall(r"\[([^\]\[]+)\]", reply) if i in by_id))
    return {"answer": reply, "citations": cited, "sources": [by_id[i] for i in cited]}
