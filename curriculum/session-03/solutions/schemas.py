"""Session 3 (SOLUTION) — Validated schemas for AI support-message triage."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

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

CATEGORY_LABELS: dict[TriageCategory, str] = {
    "python_setup": "Python setup",
    "backend_development": "Backend development",
    "event_information": "Event information",
    "ai_ml": "AI/ML",
    "needs_human_review": "Needs human review",
}


class RawModelOutput(BaseModel):
    """Strict schema validated against every model/adapter response."""

    category: TriageCategory
    confidence: float = Field(..., ge=0.0, le=1.0)
    reason: str = Field(..., min_length=1, max_length=300)


class TriageResult(BaseModel):
    """Final safe application result returned to callers or UIs."""

    category: TriageCategory
    category_label: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    reason: str
    needs_human_review: bool
    provider: str
    fallback_used: bool = False
    warnings: list[str] = Field(default_factory=list)
