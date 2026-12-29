---
marp: true
theme: default
paginate: true
header: "Python in Practice 2027 · GDG on Campus Zetech"
footer: "Session 2: From Code to Production — APIs (11:00 AM – 12:30 PM EAT)"
style: |
  section {
    background-color: #0b1220;
    color: #f1f5f9;
    font-family: 'Segoe UI', system-ui, sans-serif;
  }
  h1, h2 { color: #38bdf8; }
  code { background: #1e293b; color: #5eead4; padding: 0.1em 0.3em; border-radius: 4px; }
  pre { background: #0f172a; border: 1px solid #334155; border-radius: 8px; }
  strong { color: #2dd4bf; }
---

# From Code to Production
## Building Real-World APIs with FastAPI

**Session 2 · 11:00 AM – 12:30 PM EAT (90 min)**  
Python in Practice 2027 · GDG on Campus Zetech

---

## Client–Server Request Lifecycle

```text
[ Browser / Mobile / CLI ]
          │
          │  HTTP Request  (GET /sessions?category=ai)
          ▼
   [ FastAPI Server ] ──► Pydantic validation ──► EventStore
          │
          │  HTTP Response (200 OK + JSON body)
          ▼
[ Client renders data ]
```

Every web app, mobile app, and AI frontend speaks HTTP + JSON.

---

## HTTP Methods & Status Codes

| Status | Meaning | Example |
|---|---|---|
| `200 OK` | Success | `GET /sessions` |
| `201 Created` | New record created | `POST /sessions` |
| `404 Not Found` | Unknown ID | `GET /sessions/SES-999` |
| `409 Conflict` | State rule violation | Duplicate handle / full room |
| `422 Unprocessable` | Validation failure | Invalid `HH:MM` or negative capacity |
| `500 Server Error` | Unhandled backend bug | Fix & log immediately |

---

## Clean FastAPI Project Layout

```text
curriculum/session-02/solutions/
├── main.py      # FastAPI app & metadata
├── routes.py    # HTTP endpoints & status codes
├── models.py    # Pydantic request/response schemas
├── store.py     # Data access layer (in-memory for workshop)
└── requirements.txt
```

Swapping the in-memory store for PostgreSQL later only changes `store.py`.

---

## Strict Input Validation with Pydantic

```python
class SessionCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    category: Literal["python", "backend", "ai", "challenge", "panel"]
    start_time: str
    end_time: str
    duration_minutes: int = Field(..., ge=15, le=240)
    capacity: int = Field(default=60, ge=1, le=500)
```

One model powers **runtime validation**, **editor typing**, and **OpenAPI docs**.

---

## Clear Routes & Explicit Errors

```python
@router.post("/sessions/{session_id}/registrations", status_code=201)
def register_for_session(session_id: str, payload: RegistrationCreate):
    try:
        return store.register_participant(session_id, payload)
    except SessionNotFoundError as exc:
        raise HTTPException(status_code=404, detail=f"Session '{session_id}' not found.")
    except (DuplicateRegistrationError, SessionFullError) as exc:
        raise HTTPException(status_code=409, detail=str(exc))
```

Domain logic raises meaningful Python exceptions; HTTP routes map them to status codes.

---

## Automatic Interactive Documentation

Run:
```bash
cd curriculum/session-02/solutions
uvicorn main:app --reload
```

Visit:
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

No manual YAML files required — FastAPI derives OpenAPI directly from your type hints.

---

## Automated API Testing with `TestClient`

```python
def test_get_single_session_and_404() -> None:
    found = client.get("/sessions/SES-002")
    assert found.status_code == 200
    assert found.json()["category"] == "backend"

    missing = client.get("/sessions/SES-999")
    assert missing.status_code == 404
```

Test both the **happy path** (`200`/`201`) and **failure paths** (`404`/`409`/`422`).

---

## Hands-On Exercise (20 Minutes)

Inside `curriculum/session-02/starter/`:
1. Add Pydantic `Field` bounds in `models.py`.
2. Finish category filtering in `store.py`.
3. Add `POST /sessions` (`201`) in `routes.py`.
4. Add `POST` & `GET /sessions/{id}/registrations` (`201` / `404` / `409`).
5. Verify your endpoints in `/docs` and run `pytest`.

---

## Before Real Production Deployment

Our demo runs locally — **do not** ship an in-memory demo straight to users!

Production checklist:
- **Persistence:** PostgreSQL + SQLAlchemy + Alembic migrations
- **Auth & Roles:** OAuth 2.0 / JWT protection on mutating endpoints
- **Security:** HTTPS/TLS, CORS allowlist, rate limiting, secret vault
- **Observability:** Structured JSON logs, metrics, health/readiness probes
- **Delivery:** Automated CI tests, containers, zero-downtime deploys

---

## Key Takeaways

1. REST maps HTTP verbs + status codes cleanly onto domain resources.
2. Pydantic protects your backend from malformed inputs automatically.
3. Layer your code: `routes` → `models` → `store`.
4. Test every status code (`200`, `201`, `404`, `409`, `422`) with `pytest`.

**Next up:** 45-minute Lunch & Networking Break → Session 3 (Python Meets AI)!
