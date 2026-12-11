"""Document loading, cleaning, and chunking for the RAG knowledge base."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any


def resolve_docs_dir(base: Path | None = None) -> Path:
    here = (base or Path(__file__).resolve().parent)
    for name in ("capstone_docs", "docs"):
        path = here / name
        if path.exists() and any(path.glob("*.txt")):
            return path
    if any(here.glob("0*.txt")):
        return here
    return here / "docs"


def clean_text(text: str) -> str:
    text = text.replace("\u00a0", " ").replace("\x00", "")
    text = text.replace("Translation Practice Handbook", "")
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.isdigit():
            continue
        if stripped.lower().startswith("source:"):
            continue
        lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"(?<!\n)\n(?=[a-z])", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def parse_section(raw: str, fallback: str) -> str:
    for line in raw.splitlines():
        if line.lower().startswith("section:"):
            return line.split(":", 1)[1].strip()
    return fallback


def split_with_overlap(text: str, size: int, overlap: int) -> list[str]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    pieces: list[str] = []
    for para in paragraphs:
        if len(para) <= size:
            pieces.append(para)
            continue
        start = 0
        while start < len(para):
            end = min(start + size, len(para))
            pieces.append(para[start:end].strip())
            if end == len(para):
                break
            start = max(0, end - overlap)
    chunks: list[str] = []
    for i, piece in enumerate(pieces):
        if i == 0:
            chunks.append(piece)
            continue
        prefix = pieces[i - 1][-overlap:] if overlap else ""
        merged = f"{prefix} {piece}".strip() if prefix else piece
        chunks.append(merged)
    return [c for c in chunks if c]


def load_chunks(
    docs_dir: Path,
    chunk_size: int,
    chunk_overlap: int,
) -> tuple[list[dict[str, Any]], list[str]]:
    records: list[dict[str, Any]] = []
    errors: list[str] = []
    if not docs_dir.exists():
        return [], [f"Document folder not found: {docs_dir}"]
    paths = sorted(docs_dir.glob("*.txt"))
    if not paths:
        return [], [f"No .txt files in {docs_dir}"]
    for page, path in enumerate(paths, start=1):
        try:
            raw = path.read_text(encoding="utf-8")
        except Exception as exc:
            errors.append(f"Could not read {path.name}: {exc}")
            continue
        if not raw.strip():
            errors.append(f"{path.name} is empty.")
            continue
        section = parse_section(raw, path.stem.replace("_", " "))
        cleaned = clean_text(raw)
        parts = split_with_overlap(cleaned, chunk_size, chunk_overlap)
        for index, part in enumerate(parts, start=1):
            chunk_id = f"{path.stem}_{index:02d}"
            records.append(
                {
                    "id": chunk_id,
                    "text": part,
                    "source": path.name,
                    "section": section,
                    "page": page,
                }
            )
    return records, errors
