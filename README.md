# Document Q&A API

Backend API that ingests documents, processes them, and answers natural language questions using an LLM with source citations.

## How it works (Current)

Files detected by type → parsed to extract raw text → cleaned to normalize whitespace → ready for LLM processing. Parser preserves structure, cleaner normalizes. Every parser returns a string, cleaner always receives a string. Adding a new file type is one function.

## Built so far

`file_reader.py` — reads .txt and .docx from `/docs`, routes to correct parser, cleans text, skips bad files with logged messages, returns list of clean strings. This is the ingestion foundation everything else builds on.

## Coming next

- `document_processor.py`
- FastAPI `/ingest` and `/ask` endpoints
- LLM integration
- Prompt engineering
- Evaluation suite with CI gate

## Stack

**Current:** Python, python-docx, pathlib

**Building toward:** FastAPI, Pydantic, tiktoken, Qdrant, Docker, GitHub Actions, RAGAS

## Key decisions

- Parser separated from cleaner — different responsibilities, independently testable
- Consistent string interface — no conditional logic when adding new file types
- Skip bad files instead of crashing — one bad file shouldn't halt the batch
- Return `None` on failure, check before cleaning — prevents misleading downstream errors
- Only .txt and .docx for now — build for what exists, add when data demands it

---

Building in public: [@greyy_daze](https://twitter.com/greyy_daze)
