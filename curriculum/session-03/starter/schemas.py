"""Session 3 (STARTER) — Structured schemas for AI support-message triage."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

TriageCategory = Literal[
    "python_setup",
    "backend_development",
    "event_information",
    "ai_ml",
    "needs_human_review",
]

ALLOWED_CATEGORIES: tuple[TriageCategory, ...] = (
    "python_setup",
    "backend_development",
    "event_information",
    "ai_ml",
    "needs_human_review",
)


@dataclass(frozen=True)
class TriageResult:
    """Validated triage decision returned by the application."""

    category: TriageCategory
    confidence: float
    reason: str
    needs_human_review: bool
    provider: str
    fallback_used: bool = False
