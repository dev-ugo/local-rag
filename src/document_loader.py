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


def load_documents(documents_dir: Path) -> list[dict[str, str]]:
    """Recursively read all UTF-8 Markdown files in a directory."""
    root = documents_dir.resolve()
    if not root.exists():
        raise FileNotFoundError(f"Documents directory does not exist: {documents_dir}")
    if not root.is_dir():
        raise NotADirectoryError(f"Expected a directory: {documents_dir}")

    # Sort by POSIX relative path for consistent ordering across operating systems.
    paths = sorted(root.rglob("*"), key=lambda path: path.relative_to(root).as_posix())
    documents: list[dict[str, str]] = []
    for path in paths:
        if path.suffix.lower() != ".md" or (path.is_dir() and not path.is_symlink()):
            continue
        documents.append(load_document(root, path.relative_to(root)))

    return documents
