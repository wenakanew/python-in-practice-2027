# Session 2: From Code to Production — Building Real-World APIs

- **Time:** 11:00 AM – 12:30 PM EAT (90 minutes hands-on)
- **Framework:** FastAPI + Pydantic v2 + Uvicorn + `pytest` (`TestClient`)
- **Prerequisites:** Basic Python functions, dicts, and Session 1 concepts (no prior API experience required)

## Folder Contents

| Path | Purpose |
|---|---|
| `instructor-guide.md` | Minute-by-minute lesson plan, HTTP/REST talking points, live demo script, production-readiness notes |
| `participant-workbook.md` | REST & HTTP reference, guided FastAPI exercises, expected responses, extension challenges |
| `slides.md` | Projection-ready Marp presentation deck |
| `further-reading.md` | Curated free FastAPI, HTTP, OpenAPI, and API security resources |
| `starter/` | Incomplete FastAPI project ready for hands-on extension |
| `solutions/` | Complete Event Platform REST API with validation, duplicate/capacity checks, and docs |
| `tests/test_api.py` | Automated `pytest` suite using FastAPI's `TestClient` |

## Running Locally

```bash
cd curriculum/session-02/solutions
uvicorn main:app --reload
```

Open Swagger UI at `http://127.0.0.1:8000/docs` or ReDoc at `http://127.0.0.1:8000/redoc`.

## Running Tests

```bash
pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests
```

> **Production Readiness Disclaimer:** This demonstration API uses an in-memory dictionary store so every participant can run it offline with zero database installation. It is **not** production-ready as written. See the production checklist in `instructor-guide.md` and `solutions/README.md`.
