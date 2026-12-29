"""Session 2 (SOLUTION) — FastAPI application entrypoint."""

from __future__ import annotations

from fastapi import FastAPI

try:
    from .routes import router
except ImportError:
    from routes import router  # type: ignore[no-redef]

app = FastAPI(
    title="Python in Practice 2027 — Event Platform API",
    version="1.0.0",
    description=(
        "Instructional REST API built during Session 2 by GDG on Campus Zetech. "
        "Demonstrates routing, Pydantic validation, error handling, OpenAPI docs, "
        "and pytest testing. Uses an in-memory store; not for production use."
    ),
)

app.include_router(router)
