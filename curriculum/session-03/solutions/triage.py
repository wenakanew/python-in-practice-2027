"""Session 3 (SOLUTION) — Resilient support-message triage orchestration."""

from __future__ import annotations

import re

from pydantic import ValidationError

try:
    from .adapters import ModelAdapterError, TriageModelAdapter
    from .schemas import CATEGORY_LABELS, RawModelOutput, TriageResult
except ImportError:
    from adapters import ModelAdapterError, TriageModelAdapter  # type: ignore[no-redef]
    from schemas import CATEGORY_LABELS, RawModelOutput, TriageResult  # type: ignore[no-redef]

CONFIDENCE_THRESHOLD = 0.65
MAX_MESSAGE_LENGTH = 2000

# Lightweight heuristic check for demonstration of prompt-injection awareness.
# Note: Real systems need architectural isolation & strict output validation, not regex alone.
SUSPICIOUS_PATTERNS = (
    re.compile(r"ignore\s+(all\s+)?(previous|prior)\s+instructions", re.IGNORECASE),
    re.compile(r"reveal\s+(the\s+)?(system\s+prompt|api\s+key|secret)", re.IGNORECASE),
    re.compile(r"disregard\s+rules", re.IGNORECASE),
)


def prepare_message(raw_message: str) -> str:
    """Validate and normalise raw user text before sending to any model."""
    if not isinstance(raw_message, str):
        raise TypeError("Support message must be a string.")

    cleaned = " ".join(raw_message.strip().split())
    if not cleaned:
        raise ValueError("Support message cannot be empty.")

    if len(cleaned) > MAX_MESSAGE_LENGTH:
        raise ValueError(
            f"Support message exceeds maximum allowed length of {MAX_MESSAGE_LENGTH} characters."
        )

    return cleaned


def detect_prompt_injection_risk(message: str) -> bool:
    """Return True when a message contains common instruction-override phrasing."""
    return any(pattern.search(message) for pattern in SUSPICIOUS_PATTERNS)


def _safe_fallback(provider: str, reason: str, warning: str) -> TriageResult:
    """Construct a predictable human-review fallback whenever AI output is unsafe."""
    return TriageResult(
        category="needs_human_review",
        category_label=CATEGORY_LABELS["needs_human_review"],
        confidence=0.0,
        reason=reason,
        needs_human_review=True,
        provider=provider,
        fallback_used=True,
        warnings=[warning],
    )


def triage_message(
    raw_message: str,
    adapter: TriageModelAdapter,
    confidence_threshold: float = CONFIDENCE_THRESHOLD,
) -> TriageResult:
    """Classify a support message safely with validation, fallbacks, and HITL flags."""
    cleaned = prepare_message(raw_message)
    warnings: list[str] = []

    if detect_prompt_injection_risk(cleaned):
        return _safe_fallback(
            provider=adapter.name,
            reason="Potential instruction-override phrasing detected; routed to human reviewer.",
            warning="prompt_injection_pattern_detected",
        )

    try:
        raw_output = adapter.classify(cleaned)
    except (ModelAdapterError, TimeoutError, RuntimeError) as exc:
        return _safe_fallback(
            provider=adapter.name,
            reason="Model provider unavailable; routed safely to human review.",
            warning=f"adapter_error: {exc}",
        )

    try:
        validated = RawModelOutput.model_validate(raw_output)
    except ValidationError as exc:
        return _safe_fallback(
            provider=adapter.name,
            reason="Model returned malformed or unrecognised category output.",
            warning=f"invalid_model_output: {exc.error_count()} validation error(s)",
        )

    needs_review = (
        validated.category == "needs_human_review"
        or validated.confidence < confidence_threshold
    )
    if validated.confidence < confidence_threshold and validated.category != "needs_human_review":
        warnings.append(
            f"confidence_below_threshold ({validated.confidence:.2f} < {confidence_threshold:.2f})"
        )

    return TriageResult(
        category=validated.category,
        category_label=CATEGORY_LABELS[validated.category],
        confidence=validated.confidence,
        reason=validated.reason,
        needs_human_review=needs_review,
        provider=adapter.name,
        fallback_used=False,
        warnings=warnings,
    )
