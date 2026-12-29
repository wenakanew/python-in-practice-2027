"""Session 3 (STARTER) — Support-message triage service."""

from __future__ import annotations

try:
    from .adapters import TriageModelAdapter
    from .schemas import TriageResult
except ImportError:
    from adapters import TriageModelAdapter  # type: ignore[no-redef]
    from schemas import TriageResult  # type: ignore[no-redef]

CONFIDENCE_THRESHOLD = 0.65
MAX_MESSAGE_LENGTH = 2000


def prepare_message(raw_message: str) -> str:
    """TODO: Strip whitespace, reject empty or non-string input, and check length."""
    raise NotImplementedError("Implement prepare_message")


def triage_message(
    raw_message: str,
    adapter: TriageModelAdapter,
    confidence_threshold: float = CONFIDENCE_THRESHOLD,
) -> TriageResult:
    """TODO:
    1. Validate/clean `raw_message` using `prepare_message`.
    2. Call `adapter.classify(cleaned)` inside try/except for timeouts/errors.
    3. Validate the returned category against `ALLOWED_CATEGORIES`.
    4. Validate confidence is a float between 0.0 and 1.0.
    5. Flag low-confidence, unknown-category, or failed calls as `needs_human_review`.
    """
    raise NotImplementedError("Implement triage_message")
