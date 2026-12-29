"""Session 2 (STARTER) — In-memory data store for event sessions.

Workshop note:
An in-memory store keeps setup lightweight for a 90-minute session.
In production, replace this module with a real database layer (e.g.,
PostgreSQL via SQLAlchemy) so data persists across restarts and workers.
"""

from __future__ import annotations

try:
    from .models import SessionCategory, SessionCreate, SessionOut
except ImportError:
    from models import SessionCategory, SessionCreate, SessionOut  # type: ignore[no-redef]


class EventStore:
    """Simple in-memory store managing sessions and registrations."""

    def __init__(self) -> None:
        self._sessions: dict[str, SessionOut] = {}
        self._registrations: dict[str, set[str]] = {}
        self._next_id = 1
        self._seed()

    def _seed(self) -> None:
        self.add_session(
            SessionCreate(
                title="Python Under the Hood",
                category="python",
                start_time="09:15",
                end_time="10:45",
                duration_minutes=90,
                description="Clean code, type hints, debugging, testing, and refactoring.",
                capacity=60,
            )
        )
        self.add_session(
            SessionCreate(
                title="From Code to Production — APIs",
                category="backend",
                start_time="11:00",
                end_time="12:30",
                duration_minutes=90,
                description="REST APIs, FastAPI, Pydantic validation, and automated testing.",
                capacity=60,
            )
        )

    def list_sessions(self, category: SessionCategory | None = None) -> list[SessionOut]:
        """Return all sessions, optionally filtered by category."""
        # TODO: Filter sessions when `category` is provided.
        return list(self._sessions.values())

    def get_session(self, session_id: str) -> SessionOut | None:
        return self._sessions.get(session_id)

    def add_session(self, payload: SessionCreate) -> SessionOut:
        session_id = f"SES-{self._next_id:03d}"
        self._next_id += 1
        record = SessionOut(
            id=session_id,
            title=payload.title,
            category=payload.category,
            start_time=payload.start_time,
            end_time=payload.end_time,
            duration_minutes=payload.duration_minutes,
            description=payload.description,
            registered_count=0,
            capacity=payload.capacity,
        )
        self._sessions[session_id] = record
        self._registrations[session_id] = set()
        return record
