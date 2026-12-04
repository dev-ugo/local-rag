"""Read local Markdown documents with their source paths."""

from pathlib import Path


def load_document(documents_dir: Path, source: Path) -> dict[str, str]:
    """Read one UTF-8 Markdown file relative to the documents directory."""
    root = documents_dir.resolve()
    if source.is_absolute() or source.suffix.lower() != ".md":
        raise ValueError("Expected a relative Markdown file path.")

    path = (root / source).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Document is outside the documents directory.")

    with path.open(encoding="utf-8", newline="") as document:
        return {"text": document.read(), "source": source.as_posix()}
