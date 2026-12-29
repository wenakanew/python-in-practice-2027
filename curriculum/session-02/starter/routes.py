"""Session 2 (STARTER) — FastAPI routes for the Developer Event Platform API."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query, status

try:
    from .models import SessionCategory, SessionCreate, SessionOut
    from .store import EventStore
except ImportError:
    from models import SessionCategory, SessionCreate, SessionOut  # type: ignore[no-redef]
    from store import EventStore  # type: ignore[no-redef]

router = APIRouter()
store = EventStore()


@router.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Basic liveness endpoint."""
    return {"status": "ok", "service": "event-platform-api"}


@router.get("/sessions", response_model=list[SessionOut], tags=["sessions"])
def list_sessions(
    category: SessionCategory | None = Query(
        default=None, description="Filter sessions by category"
    ),
) -> list[SessionOut]:
    """List available event sessions."""
    return store.list_sessions(category=category)


@router.get("/sessions/{session_id}", response_model=SessionOut, tags=["sessions"])
def get_session(session_id: str) -> SessionOut:
    """Retrieve a single session by its identifier."""
    session = store.get_session(session_id)
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session '{session_id}' was not found.",
        )
    return session


# TODO: Implement POST /sessions (status_code=201)
# TODO: Implement POST /sessions/{session_id}/registrations (status_code=201)
# TODO: Implement GET /sessions/{session_id}/registrations
