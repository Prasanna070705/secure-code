"""Shared vocabulary and record shapes."""
from typing import TypedDict

CATEGORIES = ("null-pointer", "out-of-bounds", "resource-leak", "invalid-state",
              "integer-overflow", "uninitialised-var", "insecure-api", "misra")
STATUSES = ("open", "accepted", "rejected", "fixed")
CONFIDENCES = ("High", "Medium", "Low")
SOURCES = ("tool", "llm", "hybrid")


class Finding(TypedDict):
    file: str
    function: str | None
    line: int
    category: str
    rule: str | None
    message: str
    evidence: str
    fix: str | None
    source: str
    confidence: str
    citations: list[str]


class Chunk(TypedDict):
    id: str
    kind: str  # code | rule | history
    text: str
    path: str
    function: str | None
    start_line: int
    end_line: int
