"""Session 2 (SOLUTION) — In-memory data store with capacity & duplicate checks.

Important: Data resets on server restart. Use a persistent database in production.
"""

from __future__ import annotations

try:
    from .models import (
        RegistrationCreate,
        RegistrationOut,
        SessionCategory,
        SessionCreate,
        SessionOut,
    )
except ImportError:
    from models import (  # type: ignore[no-redef]
        RegistrationCreate,
        RegistrationOut,
        SessionCategory,
        SessionCreate,
        SessionOut,
    )


class SessionNotFoundError(KeyError):
    """Raised when a requested session ID does not exist."""


class DuplicateRegistrationError(ValueError):
    """Raised when a participant handle is already registered for a session."""


class SessionFullError(ValueError):
    """Raised when a session has reached maximum capacity."""


class EventStore:
    """In-memory repository for sessions and participant registrations."""

    def __init__(self) -> None:
        self._sessions: dict[str, SessionOut] = {}
        self._registrations: dict[str, dict[str, RegistrationOut]] = {}
        self._next_id = 1
        self._seed()

    def _seed(self) -> None:
        initial_sessions = [
            SessionCreate(
                title="Python Under the Hood",
                category="python",
                start_time="09:15",
                end_time="10:45",
                duration_minutes=90,
                description="Clean code, type hints, debugging, pytest, and refactoring.",
                capacity=60,
            ),
            SessionCreate(
                title="From Code to Production — Building Real-World APIs",
                category="backend",
                start_time="11:00",
                end_time="12:30",
                duration_minutes=90,
                description="REST APIs, FastAPI, Pydantic validation, testing, and OpenAPI docs.",
                capacity=60,
            ),
            SessionCreate(
                title="Python Meets AI — Building Intelligent Applications",
                category="ai",
                start_time="13:15",
                end_time="14:45",
                duration_minutes=90,
                description="Provider-neutral AI adapters, validation, error handling, and responsible AI.",
                capacity=60,
            ),
            SessionCreate(
                title="The Python Build Challenge",
                category="challenge",
                start_time="15:00",
                end_time="16:30",
                duration_minutes=90,
                description="Team-based Python prototype development with mentor support.",
                capacity=60,
            ),
        ]
        for session in initial_sessions:
            self.add_session(session)

    def reset(self) -> None:
        """Reset store to seeded initial state (useful for deterministic tests)."""
        self._sessions.clear()
        self._registrations.clear()
        self._next_id = 1
        self._seed()

    def list_sessions(self, category: SessionCategory | None = None) -> list[SessionOut]:
        sessions = list(self._sessions.values())
        if category is not None:
            sessions = [s for s in sessions if s.category == category]
        return sessions

    def get_session(self, session_id: str) -> SessionOut | None:
        return self._sessions.get(session_id)

    def add_session(self, payload: SessionCreate) -> SessionOut:
        session_id = f"SES-{self._next_id:03d}"
        self._next_id += 1
        record = SessionOut(
            id=session_id,
            **payload.model_dump(),
            registered_count=0,
        )
        self._sessions[session_id] = record
        self._registrations[session_id] = {}
        return record

    def register_participant(
        self, session_id: str, payload: RegistrationCreate
    ) -> RegistrationOut:
        session = self._sessions.get(session_id)
        if session is None:
            raise SessionNotFoundError(session_id)

        handle_key = payload.participant_handle.lower()
        session_regs = self._registrations[session_id]

        if handle_key in session_regs:
            raise DuplicateRegistrationError(
                f"Handle '{payload.participant_handle}' is already registered for '{session_id}'."
            )

        if len(session_regs) >= session.capacity:
            raise SessionFullError(f"Session '{session_id}' is at full capacity.")

        registration = RegistrationOut(
            session_id=session_id,
            participant_name=payload.participant_name,
            participant_handle=payload.participant_handle,
        )
        session_regs[handle_key] = registration
        self._sessions[session_id] = session.model_copy(
            update={"registered_count": len(session_regs)}
        )
        return registration

    def list_registrations(self, session_id: str) -> list[RegistrationOut]:
        if session_id not in self._sessions:
            raise SessionNotFoundError(session_id)
        return list(self._registrations[session_id].values())
