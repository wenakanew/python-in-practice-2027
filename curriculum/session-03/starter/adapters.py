"""Session 3 (STARTER) — Provider-neutral model adapter interface."""

from __future__ import annotations

from typing import Any, Protocol


class TriageModelAdapter(Protocol):
    """Contract that any mock or external AI model provider must satisfy."""

    name: str

    def classify(self, message: str) -> dict[str, Any]:
        """Return a raw prediction dictionary for a single support message."""
        ...


class DeterministicMockAdapter:
    """Offline mock adapter — works for every participant without API keys."""

    name = "deterministic-mock"

    def classify(self, message: str) -> dict[str, Any]:
        """TODO: Implement keyword-scoring triage returning:
        `{"category": ..., "confidence": float, "reason": str}`.
        """
        raise NotImplementedError("Implement DeterministicMockAdapter.classify")
