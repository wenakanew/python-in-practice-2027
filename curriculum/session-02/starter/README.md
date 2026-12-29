# Session 2 Starter — Event Platform API (FastAPI)

Run the starter API locally:

```bash
cd curriculum/session-02/starter
uvicorn main:app --reload
```

Open interactive API documentation at:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Your Tasks
1. Complete the `SessionCreate` and `RegistrationCreate` Pydantic models in `models.py`.
2. Implement `filter_by_category` and `register_participant` in `store.py`.
3. Complete the `POST /sessions` and `POST /sessions/{session_id}/registrations` endpoints in `routes.py`.
4. Return proper HTTP status codes (`201 Created`, `404 Not Found`, `409 Conflict`, `422 Unprocessable Entity`).
