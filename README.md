# Multi-Stage AI Workflow: Chat → IDE

A worked example of chaining two different AI UX types to build a working REST
API. A **chat-based AI** designs a structured API contract; an **IDE-based AI**
scaffolds and integrates the implementation and tests from that contract.

```
Stage 1 (Chat UX)              Stage 2 (IDE UX)
┌─────────────────┐   spec     ┌──────────────────────────┐
│ Design the API  │ ─────────▶ │ Scaffold code + tests    │
│ → openapi.yaml  │  hand-off  │ from the spec, run them  │
└─────────────────┘            └──────────────────────────┘
```

## Layout

| Path | Stage | What it is |
|------|-------|------------|
| `stage1_chat/01_chat_prompt.md` | 1 · Chat | The prompt given to the chat AI |
| `stage1_chat/openapi.yaml`      | 1 · Chat | The structured contract it produced (the hand-off) |
| `app/`                          | 2 · IDE  | FastAPI implementation scaffolded from the spec |
| `tests/`                        | 2 · IDE  | pytest suite generated from the spec's rules |
| `scripts/verify_contract.py`    | glue     | Proves the implementation still matches the spec |

## Run it

```bash
pip install -r requirements.txt
pytest -q                          # 5 passing tests
python scripts/verify_contract.py  # spec ↔ implementation check
uvicorn app.main:app --reload      # live API on http://localhost:8000
# → docs at http://localhost:8000/docs
```

## Why two UX types

The **chat** stage is where open-ended design happens — you converse, iterate,
and end with a machine-readable artifact (OpenAPI). The **IDE** stage is where
that artifact becomes running code in a real project, with the AI completing
functions inline and generating tests against the spec's constraints. The
OpenAPI file is the tool-agnostic contract between them: swap ChatGPT for Gemini,
or Copilot for Cursor, and the workflow is unchanged.
