"""Session 2 (STARTER) — FastAPI application entrypoint."""

from __future__ import annotations

from fastapi import FastAPI

try:
    from .routes import router
except ImportError:
    from routes import router  # type: ignore[no-redef]

app = FastAPI(
    title="Python in Practice 2027 — Event Platform API (Starter)",
    version="0.1.0",
    description=(
        "Workshop demonstration REST API for GDG on Campus Zetech. "
        "Uses an in-memory store for learning; not hardened for production."
    ),
)

app.include_router(router)
