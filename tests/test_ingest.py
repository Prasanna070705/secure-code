from app import ingest

C_SRC = '''#include "x.h"

static int table[4];

int add(int a, int b)
{
    const char *s = "not a } brace {";
    /* comment with } brace */
    return a + b;
}

// trailing } comment
void reset(void)
{
    if (table[0]) {
        table[0] = 0;
    }
}
'''

GUIDE = """# Title

## ECU-R01: First
Category: null-pointer
text one

## ECU-R02: Second
text two

## ECU-R03: Third
text three
"""


def test_chunk_c_file_functions(tmp_path):
    p = tmp_path / "x.c"
    p.write_text(C_SRC)
    chunks = ingest.chunk_c_file(p, "x.c")
    funcs = [c for c in chunks if c["function"]]
    assert [(c["function"], c["start_line"], c["end_line"]) for c in funcs] == [("add", 5, 10), ("reset", 13, 18)]
    assert funcs[0]["id"] == "x.c:5-10" and funcs[0]["kind"] == "code"
    assert "return a + b;" in funcs[0]["text"]


def test_chunk_c_file_header_chunk(tmp_path):
    p = tmp_path / "x.c"
    p.write_text(C_SRC)
    header = [c for c in ingest.chunk_c_file(p, "x.c") if c["function"] is None]
    assert len(header) == 1 and "static int table[4];" in header[0]["text"]


def test_chunk_c_file_text_has_line_numbers(tmp_path):
    p = tmp_path / "x.c"
    p.write_text(C_SRC)
    add = [c for c in ingest.chunk_c_file(p, "x.c") if c["function"] == "add"][0]
    assert add["text"].splitlines()[-1].startswith("10:")


def test_chunk_guidelines():
    chunks = ingest.chunk_guidelines(GUIDE)
    assert [c["id"] for c in chunks] == ["ECU-R01", "ECU-R02", "ECU-R03"]
    assert chunks[0]["kind"] == "rule" and "text one" in chunks[0]["text"]
    assert "text two" not in chunks[0]["text"]


def test_chunk_history():
    chunks = ingest.chunk_history([{"id": "HF-1", "file": "a.c", "function": "f", "category": "misra",
                                    "rule": "ECU-R13", "finding": "x", "resolution": "y"}])
    assert chunks[0]["id"] == "HF-1" and chunks[0]["kind"] == "history"


def test_comment_opener_inside_string_or_line_comment(tmp_path):
    src = 'void a(void)\n{\n    log("path/*");\n}\n\n// see drivers/*.c\nvoid b(void)\n{\n}\n'
    p = tmp_path / "y.c"
    p.write_text(src)
    funcs = [(c["function"], c["start_line"], c["end_line"]) for c in ingest.chunk_c_file(p, "y.c") if c["function"]]
    assert funcs == [("a", 1, 4), ("b", 7, 9)]


def test_build_index_keeps_old_index_when_embedding_fails(monkeypatch, tmp_path):
    import chromadb
    monkeypatch.setattr(ingest, "CHROMA_DIR", tmp_path)
    client = chromadb.PersistentClient(path=str(tmp_path))
    ingest.collection("code", client).add(ids=["old"], documents=["d"], embeddings=[[0.1, 0.2]])

    def down(texts):
        raise ConnectionError("ollama down")
    monkeypatch.setattr(ingest, "embed", down)
    try:
        ingest.build_index()
    except ConnectionError:
        pass
    assert ingest.collection("code", chromadb.PersistentClient(path=str(tmp_path))).count() == 1


def test_default_history_is_the_measured_configuration():
    # Juliet tuning examples were an experiment that did not improve the blind test; they are not indexed by default
    hist = ingest.all_chunks()["history"]
    assert any(c["id"].startswith("HF-") for c in hist) and not any(c["id"].startswith("JU-") for c in hist)
