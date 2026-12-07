# LocalRAG

A lightweight, local-first Retrieval-Augmented Generation (RAG) system built with Python.

LocalRAG is an educational project aimed at understanding and implementing every stage of a RAG pipeline from scratch, without relying on high-level frameworks.

See [SPEC.md](SPEC.md) for the full architecture and roadmap.

## Prerequisites

- [uv](https://docs.astral.sh/uv/) (manages Python and the virtual environment)
- [Ollama](https://ollama.com/) (for local embeddings and LLM generation in upcoming steps)

## Setup

Install dependencies and create the local virtual environment:

```bash
uv sync
```

## Usage

Run the application entry point:

```bash
uv run python main.py
```

To read one known Markdown file, for example a local `documents/jardin.md`:

```python
from pathlib import Path
from src.document_loader import load_document

document = load_document(Path("documents"), Path("jardin.md"))
print(document["source"], document["text"])
```

To recursively load all Markdown files from a directory:

```python
from pathlib import Path
from src.document_loader import load_documents

documents = load_documents(Path("documents"))
for document in documents:
    print(document["source"])
```

Run the test suite:

```bash
uv run pytest
```

## Project Structure

```text
localRAG/
├── assets/          # Architecture diagrams and media
├── documents/       # Local Markdown knowledge base (gitignored)
├── src/             # Core RAG pipeline modules
├── storage/         # Local vector store files (gitignored)
├── tests/           # Pytest test suite
├── main.py          # CLI entry point
├── pyproject.toml   # Project metadata, dependencies, and pytest config
└── SPEC.md          # Project specification and roadmap
```
