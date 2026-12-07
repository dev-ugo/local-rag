from pathlib import Path

import pytest

from src.document_loader import load_document, load_documents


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


def test_load_documents_recursively_in_deterministic_order(tmp_path: Path) -> None:
    (tmp_path / "b.MD").write_text("# B\n", encoding="utf-8")
    (tmp_path / "a.md").write_text("# A\n", encoding="utf-8")
    nested = tmp_path / "notes" / "deep"
    nested.mkdir(parents=True)
    (nested / "c.md").write_text("# C\n", encoding="utf-8")

    assert load_documents(tmp_path) == [
        {"text": "# A\n", "source": "a.md"},
        {"text": "# B\n", "source": "b.MD"},
        {"text": "# C\n", "source": "notes/deep/c.md"},
    ]


def test_load_documents_ignores_non_markdown_and_md_directories(
    tmp_path: Path,
) -> None:
    (tmp_path / "keep.md").write_text("Keep\n", encoding="utf-8")
    (tmp_path / "ignore.txt").write_text("Ignore\n", encoding="utf-8")
    (tmp_path / "data.json").write_text("{}", encoding="utf-8")
    (tmp_path / "folder.md").mkdir()

    assert load_documents(tmp_path) == [{"text": "Keep\n", "source": "keep.md"}]


def test_load_documents_empty_directory(tmp_path: Path) -> None:
    assert load_documents(tmp_path) == []


@pytest.mark.parametrize("create_target", [True, False])
def test_load_documents_rejects_symlink_outside_directory(
    tmp_path: Path, create_target: bool
) -> None:
    root = tmp_path / "documents"
    root.mkdir()
    outside = tmp_path / "outside.md"
    if create_target:
        outside.write_text("Secret\n", encoding="utf-8")
    (root / "link.md").symlink_to(outside)

    with pytest.raises(ValueError):
        load_documents(root)


def test_load_documents_missing_directory(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_documents(tmp_path / "missing")


def test_load_documents_not_a_directory(tmp_path: Path) -> None:
    file_path = tmp_path / "single.md"
    file_path.write_text("# Solo\n", encoding="utf-8")

    with pytest.raises(NotADirectoryError):
        load_documents(file_path)
