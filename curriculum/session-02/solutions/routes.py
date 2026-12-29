"""Session 2 (SOLUTION) — FastAPI routes with proper status codes and error handling."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query, status

try:
    from .models import (
        RegistrationCreate,
        RegistrationOut,
        SessionCategory,
        SessionCreate,
        SessionOut,
    )
    from .store import (
        DuplicateRegistrationError,
        EventStore,
        SessionFullError,
        SessionNotFoundError,
    )
except ImportError:
    from models import (  # type: ignore[no-redef]
        RegistrationCreate,
        RegistrationOut,
        SessionCategory,
        SessionCreate,
        SessionOut,
    )
    from store import (  # type: ignore[no-redef]
        DuplicateRegistrationError,
        EventStore,
        SessionFullError,
        SessionNotFoundError,
    )

router = APIRouter()
store = EventStore()


@router.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Liveness check for monitoring and local verification."""
    return {"status": "ok", "service": "python-in-practice-2027-event-api"}


@router.get("/sessions", response_model=list[SessionOut], tags=["sessions"])
def list_sessions(
    category: SessionCategory | None = Query(
        default=None,
        description="Optional filter by session category",
    ),
) -> list[SessionOut]:
    """List all scheduled sessions, optionally filtered by category."""
    return store.list_sessions(category=category)


@router.get("/sessions/{session_id}", response_model=SessionOut, tags=["sessions"])
def get_session(session_id: str) -> SessionOut:
    """Retrieve a single event session by ID."""
    session = store.get_session(session_id)
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session '{session_id}' was not found.",
        )
    return session


@router.post(
    "/sessions",
    response_model=SessionOut,
    status_code=status.HTTP_201_CREATED,
    tags=["sessions"],
)
def create_session(payload: SessionCreate) -> SessionOut:
    """Create a new event session after validating the JSON payload."""
    return store.add_session(payload)


@router.post(
    "/sessions/{session_id}/registrations",
    response_model=RegistrationOut,
    status_code=status.HTTP_201_CREATED,
    tags=["registrations"],
)
def register_for_session(
    session_id: str, payload: RegistrationCreate
) -> RegistrationOut:
    """Register a participant for a specific session."""
    try:
        return store.register_participant(session_id, payload)
    except SessionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session '{session_id}' was not found.",
        ) from exc
    except (DuplicateRegistrationError, SessionFullError) as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


@router.get(
    "/sessions/{session_id}/registrations",
    response_model=list[RegistrationOut],
    tags=["registrations"],
)
def get_session_registrations(session_id: str) -> list[RegistrationOut]:
    """List participants registered for a specific session."""
    try:
        return store.list_registrations(session_id)
    except SessionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session '{session_id}' was not found.",
        ) from exc
