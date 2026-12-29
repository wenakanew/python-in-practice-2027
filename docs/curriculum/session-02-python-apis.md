# Session 2: From Code to Production — Building Real-World APIs

- **Time:** 11:00 AM – 12:30 PM EAT (90 minutes hands-on)
- **Framework:** FastAPI + Pydantic v2 + Uvicorn + `pytest` (`TestClient`)
- **Prerequisites:** Basic Python functions, dicts, and Session 1 concepts
- **Source & Tests:** `curriculum/session-02/`

## Learning Objectives

1. Explain client-server architecture, HTTP methods, JSON payloads, and status codes (`200`, `201`, `404`, `409`, `422`, `500`).
2. Build RESTful endpoints using FastAPI with separated `models.py`, `store.py`, `routes.py`, and `main.py`.
3. Validate inputs strictly using Pydantic `Field` constraints and custom `@field_validator` rules.
4. Explore interactive OpenAPI documentation at `/docs` and `/redoc`.
5. Write automated endpoint tests using `pytest` and `TestClient`.
6. Articulate the engineering steps required to move a local demo API toward production.

## Detailed Lesson Plan (90 Minutes)

| Time | Minutes | Topic | Activity |
|---|---:|---|---|
| 11:00 – 11:10 | 10 | HTTP, REST & JSON | Draw client → HTTP → FastAPI → JSON cycle; status codes. |
| 11:10 – 11:20 | 10 | Project Architecture | Tour `models.py`, `store.py`, `routes.py`, `main.py`. |
| 11:20 – 11:42 | 22 | Live Coding: Event Platform API | Launch `uvicorn main:app --reload`; demo filtering, `404`, `201`, `422`, `/docs`. |
| 11:42 – 11:52 | 10 | Automated Testing | Run `pytest` with `TestClient` and `autouse` reset fixture. |
| 11:52 – 12:12 | 20 | Practical Exercise | Extend `starter/` with validation, category filtering, and registrations. |
| 12:12 – 12:22 | 10 | Demo vs. Production Discussion | Database persistence, auth, security, logging, deployment. |
| 12:22 – 12:30 | 8 | Debrief & Lunch Transition | Recap key HTTP codes and testing practices. |

## Core Implementation Code Snippet

```python
@router.post("/sessions/{session_id}/registrations", status_code=status.HTTP_201_CREATED)
def register_for_session(session_id: str, payload: RegistrationCreate) -> RegistrationOut:
    try:
        return store.register_participant(session_id, payload)
    except SessionNotFoundError as exc:
        raise HTTPException(status_code=404, detail=f"Session '{session_id}' was not found.") from exc
    except (DuplicateRegistrationError, SessionFullError) as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
```

## Practical Exercise & Expected Outputs

Inside `curriculum/session-02/starter/`:
1. Enforce `Field` validation constraints in `models.py`.
2. Add optional category filtering to `store.list_sessions(category=...)`.
3. Implement `POST /sessions` (`201 Created`) and `POST`/`GET /sessions/{session_id}/registrations`.
4. **Expected test verification:** `6 passed` via `pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests`.

## Extension Challenge: Production Readiness Checklist

The workshop API runs locally with an **in-memory dictionary** and is **not** production-ready. Before real deployment, teams must add:
- Persistent database (e.g., PostgreSQL + SQLAlchemy + Alembic migrations)
- Authentication & authorisation (OAuth 2.0 / JWT)
- Rate limiting, strict CORS allowlists, HTTPS/TLS, and secret management
- Structured logging, metrics, health/readiness probes, and CI/CD deployment

## Assessment Questions

1. Distinguish `404 Not Found`, `409 Conflict`, and `422 Unprocessable Entity`.
2. Why reset the in-memory store inside an `autouse=True` fixture?
3. What happens to created sessions if the demonstration server restarts?

## Further Reading

- [FastAPI Official Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Pydantic v2 Documentation](https://docs.pydantic.dev/latest/)
- [MDN HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
