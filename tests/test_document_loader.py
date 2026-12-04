from pathlib import Path

import pytest

from src.document_loader import load_document


def test_load_document_preserves_text_and_source(tmp_path: Path) -> None:
    source = Path("notes/jardin.md")
    (tmp_path / source).parent.mkdir()
    text = "# Semis\r\nLes tomates ont germé.\r\n"
    (tmp_path / source).write_bytes(text.encode("utf-8"))

    assert load_document(tmp_path, source) == {
        "text": text,
        "source": "notes/jardin.md",
    }


@pytest.mark.parametrize("source", ["../outside.md", "notes.txt", "/outside.md"])
def test_rejects_invalid_source(tmp_path: Path, source: str) -> None:
    with pytest.raises(ValueError):
        load_document(tmp_path, Path(source))


def test_rejects_symlink_outside_directory(tmp_path: Path) -> None:
    root = tmp_path / "documents"
    root.mkdir()
    (root / "link.md").symlink_to(tmp_path / "outside.md")

    with pytest.raises(ValueError):
        load_document(root, Path("link.md"))


def test_missing_document(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_document(tmp_path, Path("missing.md"))
