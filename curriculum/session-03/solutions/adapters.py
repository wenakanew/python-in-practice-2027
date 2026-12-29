"""Session 3 (SOLUTION) — Provider-neutral model adapter layer.

Demonstrates how to keep application logic decoupled from any specific AI vendor:
- `DeterministicMockAdapter`: zero-cost, offline, predictable baseline.
- `ExternalHttpModelAdapter`: template showing how an external API is called
  using environment variables, timeouts, and zero hardcoded secrets.
"""

from __future__ import annotations

import os
import re
from typing import Any, Protocol

import httpx


class ModelAdapterError(RuntimeError):
    """Raised when an underlying model adapter fails or times out."""


class TriageModelAdapter(Protocol):
    """Common interface implemented by mock and external AI providers."""

    name: str

    def classify(self, message: str) -> dict[str, Any]:
        """Classify a pre-cleaned support message into a raw result dict."""
        ...


KEYWORD_RULES: dict[str, tuple[str, ...]] = {
    "python_setup": (
        "install",
        "venv",
        "virtual environment",
        "pip",
        "python",
        "path",
        "vscode",
        "vs code",
        "windows",
        "pytest",
        "module not found",
        "modulenotfounderror",
        "git",
    ),
    "backend_development": (
        "fastapi",
        "flask",
        "api",
        "rest",
        "http",
        "json",
        "endpoint",
        "status code",
        "404",
        "422",
        "500",
        "pydantic",
        "uvicorn",
        "database",
        "backend",
    ),
    "event_information": (
        "schedule",
        "agenda",
        "venue",
        "zetech",
        "ruiru",
        "lunch",
        "break",
        "registration",
        "certificate",
        "time",
        "check-in",
        "wifi",
        "wi-fi",
        "code of conduct",
    ),
    "ai_ml": (
        "ai",
        "ml",
        "machine learning",
        "model",
        "prompt",
        "llm",
        "embedding",
        "dataset",
        "hallucination",
        "bias",
        "inference",
        "training",
        "openai",
        "gemini",
        "transformer",
    ),
}


class DeterministicMockAdapter:
    """Offline, deterministic mock adapter for workshop exercises and CI tests."""

    name = "deterministic-mock"

    def classify(self, message: str) -> dict[str, Any]:
        lowered = message.lower()
        scores: dict[str, list[str]] = {}

        for category, keywords in KEYWORD_RULES.items():
            matched = []
            for kw in keywords:
                if " " in kw or "-" in kw:
                    if kw in lowered:
                        matched.append(kw)
                elif re.search(rf"\b{re.escape(kw)}\b", lowered):
                    matched.append(kw)
            if matched:
                scores[category] = matched

        if not scores:
            return {
                "category": "needs_human_review",
                "confidence": 0.35,
                "reason": "No clear domain keywords detected; requires human review.",
            }

        ranked = sorted(scores.items(), key=lambda item: len(item[1]), reverse=True)
        top_category, top_matches = ranked[0]

        # Ambiguity check: tie between two or more categories reduces confidence.
        if len(ranked) > 1 and len(ranked[1][1]) == len(top_matches):
            return {
                "category": "needs_human_review",
                "confidence": 0.50,
                "reason": (
                    f"Ambiguous message matching multiple categories "
                    f"({top_category}, {ranked[1][0]})."
                ),
            }

        confidence = min(0.95, 0.55 + 0.15 * len(top_matches))
        return {
            "category": top_category,
            "confidence": round(confidence, 2),
            "reason": f"Matched domain terms: {', '.join(top_matches[:4])}.",
        }


class ExternalHttpModelAdapter:
    """Optional provider-neutral HTTP adapter configured via environment variables.

    Expected environment variables (never hardcoded):
        - AI_API_URL: HTTPS endpoint returning JSON with category, confidence, reason.
        - AI_API_KEY: Bearer token read at runtime.
        - AI_MODEL: Model identifier string.
        - AI_TIMEOUT_SECONDS: Request timeout in seconds (default 10).
    """

    name = "external-http"

    def __init__(
        self,
        api_url: str | None = None,
        api_key: str | None = None,
        model: str | None = None,
        timeout_seconds: float | None = None,
    ) -> None:
        self.api_url = api_url or os.getenv("AI_API_URL", "")
        self.api_key = api_key or os.getenv("AI_API_KEY", "")
        self.model = model or os.getenv("AI_MODEL", "")
        raw_timeout = timeout_seconds or float(os.getenv("AI_TIMEOUT_SECONDS", "10"))
        self.timeout_seconds = raw_timeout

    def classify(self, message: str) -> dict[str, Any]:
        if not self.api_url or not self.api_key:
            raise ModelAdapterError(
                "External adapter is not configured (missing AI_API_URL or AI_API_KEY)."
            )

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "task": "support_message_triage",
            "allowed_categories": [
                "python_setup",
                "backend_development",
                "event_information",
                "ai_ml",
                "needs_human_review",
            ],
            "message": message,
        }

        try:
            response = httpx.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=self.timeout_seconds,
            )
            response.raise_for_status()
            data = response.json()
        except httpx.TimeoutException as exc:
            raise ModelAdapterError("External AI provider timed out.") from exc
        except httpx.HTTPError as exc:
            raise ModelAdapterError(f"External AI provider HTTP error: {exc}") from exc
        except ValueError as exc:
            raise ModelAdapterError("External AI provider returned invalid JSON.") from exc

        if not isinstance(data, dict):
            raise ModelAdapterError("Expected JSON object from external AI provider.")
        return data


def build_adapter_from_env() -> TriageModelAdapter:
    """Factory choosing the mock adapter by default for safe offline execution."""
    provider = os.getenv("AI_PROVIDER", "mock").strip().lower()
    if provider == "external":
        return ExternalHttpModelAdapter()
    return DeterministicMockAdapter()
