# Session 2 Instructor Guide — From Code to Production: Building Real-World APIs

**Duration:** 90 minutes (11:00 AM – 12:30 PM EAT)  
**Framework:** FastAPI (chosen for automatic OpenAPI documentation, built-in Pydantic validation, modern Python type-hint alignment with Session 1, and low boilerplate).

---

## Learning Objectives

By the end of Session 2, participants will be able to:

1. Explain client-server architecture, HTTP methods (`GET`, `POST`, `PUT`, `DELETE`), JSON payloads, and status codes (`200`, `201`, `400`, `404`, `409`, `422`, `500`).
2. Design clean REST endpoints around resource nouns (e.g., `/sessions`, `/sessions/{id}/registrations`).
3. Define strict request and response schemas using Pydantic models and field validators.
4. Separate API routing (`routes.py`), data schemas (`models.py`), and storage logic (`store.py`).
5. Inspect and test live endpoints using FastAPI's interactive Swagger UI (`/docs`).
6. Write automated API integration tests using `pytest` and `TestClient`.
7. Identify the concrete engineering gaps between a local demo API and a production deployment.

---

## Minute-by-Minute Lesson Plan

| Time | Minutes | Segment | Activity & Instructor Focus |
|---|---:|---|---|
| 11:00 – 11:10 | 10 | HTTP, REST & JSON Foundations | Draw a simple client → HTTP request → FastAPI → JSON response flow on the board. Clarify `GET` vs `POST`, query vs path parameters, and status codes. |
| 11:10 – 11:20 | 10 | Project Tour & Architecture | Walk through `models.py`, `store.py`, `routes.py`, `main.py`. Show how Session 1's separation of concerns applies directly to web backends. |
| 11:20 – 11:42 | 22 | Live Coding: Building the Event Platform API | Launch `uvicorn main:app --reload`. Demonstrate `GET /health`, `GET /sessions`, `GET /sessions?category=ai`, `GET /sessions/SES-002`, `GET /sessions/SES-999` (`404`), and `POST /sessions` (`201` vs `422`). Show `/docs`. |
| 11:42 – 11:52 | 10 | Testing with `TestClient` | Run `pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests`. Explain the `autouse=True` fixture resetting the in-memory store between tests. |
| 11:52 – 12:12 | 20 | Practical Exercise (Extend the API) | Participants work in `starter/` to add category filtering, `POST /sessions`, and `POST/GET /sessions/{id}/registrations` with `404` and `409` handling. |
| 12:12 – 12:22 | 10 | What Changes Before Production? | Cover persistence (PostgreSQL/SQLAlchemy + migrations), auth (OAuth2/JWT), security (rate limits, CORS, secret management), structured logging, and deployment. |
| 12:22 – 12:30 | 8 | Debrief & Lunch Transition | Recap 3 key takeaways, verify everyone saw `/docs`, and announce the 45-minute lunch break. |

---

## Key Talking Points: Demo vs. Production

Explicitly tell participants: *"Just because `uvicorn main:app` runs on `127.0.0.1:8000` does NOT mean it is production-ready."*

Before serving real users, you would add:
- **Database persistence:** Replace the in-memory Python dict with PostgreSQL (or SQLite for tiny tools) and schema migrations (Alembic).
- **Authentication & Authorisation:** Require verified tokens (OAuth 2.0 / JWT) before modifying sessions or viewing participant registrations.
- **Security hardening:** Restrict CORS origins, add rate limiting, enforce HTTPS/TLS, validate payload sizes, and avoid exposing stack traces to clients.
- **Privacy:** Never return unnecessary personal details on unauthenticated endpoints.
- **Observability & Operations:** Add structured logging, request IDs, readiness checks, metrics, CI/CD pipelines, and backups.

---

## Common Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `Address already in use` | Another `uvicorn` instance running | Stop the old terminal (`Ctrl+C`) or pass `--port 8001`. |
| `422 Unprocessable Entity` when calling `POST /sessions` | Payload fails Pydantic constraint (e.g., invalid `HH:MM` or unknown `category`) | Inspect the JSON `"detail"` list — FastAPI pinpoints the exact field. |
| `ModuleNotFoundError: No module named 'httpx'` | `TestClient` requires `httpx` | Install dependencies from `curriculum/requirements.txt`. |
| Changes not reflected | Forgot `--reload` flag | Restart with `uvicorn main:app --reload`. |

---

## Assessment Questions (with Answers)

1. **What is the difference between `404 Not Found`, `409 Conflict`, and `422 Unprocessable Entity`?**  
   `404` means the target resource ID does not exist; `409` means the request is syntactically valid but conflicts with current state (e.g., duplicate registration or full capacity); `422` means the payload failed input/schema validation.
2. **Why do we use a `reset_store` fixture in `test_api.py`?**  
   So each test starts from a known state and test order cannot cause flaky failures.
3. **What happens to data in `EventStore` when the server restarts?**  
   All runtime changes are lost because `_sessions` and `_registrations` live only in RAM.
