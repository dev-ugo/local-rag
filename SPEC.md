# LocalRAG - Project Specification

## 1. Overview

LocalRAG is a lightweight, locally running Retrieval-Augmented Generation (RAG) system built with Python.

It allows users to ask questions about their own documents and receive AI-generated answers grounded in relevant sources.

The main objective is to understand and implement the fundamental components of a RAG system without relying on high-level frameworks.

## 2. Core Features

- Load Markdown documents from a local directory.
- Split documents into smaller text chunks.
- Generate vector embeddings for each chunk.
- Store embeddings and associated metadata locally.
- Retrieve relevant chunks using cosine similarity.
- Generate answers using a local LLM.
- Display the sources used to generate each answer.
- Handle questions when insufficient context is available.

## 3. Architecture

![LocalRAG Architecture](assets/architecture.svg)

- **Indexing Pipeline:** `Documents` → `Chunking` → `Embeddings` → `Vector Storage`
- **Retrieval & Generation Pipeline:** `Question` → `Embedding` → `Similarity Search` → `Context Retrieval` → `LLM` → `Answer`

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Ollama | Local AI models |
| NumPy | Vector operations |
| JSON | Local vector storage |
| Markdown | Knowledge base |
| Pytest | Automated testing |

## 5. Development Roadmap

- [x] Project initialization
- [ ] Document loading (single-file reader implemented, directory loading pending)
- [ ] Text chunking
- [ ] Embedding generation
- [ ] Vector storage
- [ ] Semantic search
- [ ] Prompt construction
- [ ] LLM integration
- [ ] Source attribution
- [ ] Testing and evaluation

## 6. Future Improvements

- PDF and plain text support
- Vector database integration
- REST API with FastAPI
- Web interface
- Hybrid search
- Retrieval and generation evaluation

## 7. Design Principles

- Local-first execution
- Simple and modular architecture
- Minimal dependencies
- Separation of responsibilities
- Testable components
- Grounded answers
- Learning before optimization