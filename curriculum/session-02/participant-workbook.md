# Session 2 Participant Workbook — From Code to Production: Building Real-World APIs

**Time:** 11:00 AM – 12:30 PM EAT (90 minutes)  
**Organiser:** GDG on Campus Zetech — Python in Practice 2027

---

## HTTP & REST Cheat Sheet

| Method | Typical Meaning | Workshop Endpoint | Success Status |
|---|---|---|---|
| `GET` | Read data (no side effects) | `GET /sessions?category=ai` | `200 OK` |
| `POST` | Create a new resource | `POST /sessions` | `201 Created` |
| `POST` | Create child record | `POST /sessions/SES-001/registrations` | `201 Created` |

**Common Error Codes:**
- `404 Not Found` — Session ID does not exist.
- `409 Conflict` — Duplicate registration handle or session at full capacity.
- `422 Unprocessable Entity` — JSON payload failed Pydantic validation.

---

## Step 1: Run & Explore the Starter API

```bash
cd curriculum/session-02/starter
uvicorn main:app --reload
```
Open `http://127.0.0.1:8000/docs` in your browser and try:
1. `GET /health`
2. `GET /sessions`
3. `GET /sessions/SES-999` (observe the `404` response)

---

## Step 2: Practical Exercise — Extend the Event Platform API

Edit the files inside `curriculum/session-02/starter/`:

### Task A — Strict Validation (`models.py`)
Update `SessionCreate` with Pydantic `Field` constraints:
- `title`: `min_length=3, max_length=120`
- `duration_minutes`: `ge=15, le=240`
- `description`: `min_length=5, max_length=500`
- `capacity`: `default=60, ge=1, le=500`

### Task B — Category Filtering (`store.py`)
In `list_sessions(self, category=None)`, filter results when `category` is not `None`:
```python
sessions = list(self._sessions.values())
if category is not None:
    sessions = [s for s in sessions if s.category == category]
return sessions
```

### Task C — Registration Endpoints (`routes.py`)
Add:
1. `POST /sessions` returning `201 Created`.
2. `POST /sessions/{session_id}/registrations` returning:
   - `201 Created` when registration succeeds.
   - `404 Not Found` if `session_id` does not exist.
   - `409 Conflict` if the participant handle is already registered or capacity is reached.
3. `GET /sessions/{session_id}/registrations` listing registered participants for that session.

---

## Sample JSON Payloads & Expected Responses

### Create a Session (`POST /sessions`)
Request body:
```json
{
  "title": "Developer Spotlight Panel",
  "category": "panel",
  "start_time": "16:30",
  "end_time": "16:55",
  "duration_minutes": 25,
  "description": "Discussion with invited practitioners (subject to confirmation).",
  "capacity": 60
}
```
Expected status: `201 Created` with a generated `"id"` (e.g., `"SES-005"`) and `"registered_count": 0`.

### Invalid Session Payload (`POST /sessions`)
Sending `"duration_minutes": 5` or `"category": "invalid"` returns `422` with a structured error array explaining which field failed validation.

---

## Extension Challenge: Thinking Like a Backend Engineer

Pick two items below and sketch how you would add them to the API:
1. **Database persistence:** Replace `_sessions` dict with SQLite or PostgreSQL using SQLAlchemy.
2. **Authentication:** Protect `POST /sessions` so only authenticated organisers can add sessions.
3. **Logging:** Log each request method, path, status code, and duration without logging secrets or personal data.
4. **Pagination:** Add `limit` and `offset` query parameters to `GET /sessions`.

---

## Verify Your Work

Compare with `curriculum/session-02/solutions/` and run:
```bash
pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests
```
