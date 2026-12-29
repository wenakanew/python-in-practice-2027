# Session 2 Solution — Event Platform API (FastAPI)

Run the completed API locally:

```bash
cd curriculum/session-02/solutions
uvicorn main:app --reload
```

Interactive documentation:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Production Readiness Note
This API is an instructional demonstration using an in-memory dictionary store. Before deploying to production, you must add:
1. Persistent database storage (e.g., PostgreSQL with migrations via Alembic).
2. Authentication and authorisation (e.g., OAuth 2.0 / JWT with role checks).
3. Rate limiting, CORS restriction, and request size limits.
4. Structured logging, health/readiness probes, and error monitoring.
5. Secrets management via environment variables or a vault.
6. Containerisation, TLS/HTTPS termination, and CI/CD automated testing.
