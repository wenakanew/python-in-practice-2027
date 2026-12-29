"""Session 1 — Practical Exercise 1 (SOLUTION): Participant Score Processor."""

from __future__ import annotations

import math
from collections.abc import Sequence


def validate_score(
    score: object,
    min_score: float = 0.0,
    max_score: float = 100.0,
) -> float:
    """Validate a single participant score and return it as a ``float``.

    Args:
        score: Candidate score value.
        min_score: Lower inclusive bound (default ``0.0``).
        max_score: Upper inclusive bound (default ``100.0``).

    Returns:
        Validated score coerced to ``float``.

    Raises:
        TypeError: If ``score`` is a boolean or not an ``int``/``float``.
        ValueError: If ``score`` is NaN, infinite, or outside bounds.
    """
    # Check bool BEFORE int because bool is a subclass of int in Python.
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError(f"Expected numeric score, got {type(score).__name__}: {score!r}")

    numeric = float(score)
    if not math.isfinite(numeric):
        raise ValueError(f"Score must be finite, got {score!r}")

    if not (min_score <= numeric <= max_score):
        raise ValueError(
            f"Score {numeric} is out of valid range [{min_score}, {max_score}]"
        )

    return numeric


def calculate_average(scores: Sequence[object]) -> float:
    """Return the arithmetic mean of ``scores`` rounded to 2 decimal places.

    Raises:
        ValueError: If ``scores`` is empty or contains an out-of-range/non-finite value.
        TypeError: If any entry in ``scores`` is not numeric.
    """
    if not scores:
        raise ValueError("Cannot calculate average of an empty score sequence.")

    validated = [validate_score(item) for item in scores]
    return round(sum(validated) / len(validated), 2)


def summarize_scores(scores: Sequence[object]) -> dict[str, int | float | list[str]]:
    """Process a batch of raw scores, separating valid entries from errors.

    Unlike :func:`calculate_average`, this function is designed for batch
    imports where invalid entries should be reported instead of aborting the
    entire run.
    """
    valid: list[float] = []
    errors: list[str] = []

    for index, raw_score in enumerate(scores):
        try:
            valid.append(validate_score(raw_score))
        except (TypeError, ValueError) as exc:
            errors.append(f"index {index}: {exc}")

    if valid:
        average = round(sum(valid) / len(valid), 2)
        min_val = min(valid)
        max_val = max(valid)
    else:
        average = 0.0
        min_val = 0.0
        max_val = 0.0

    return {
        "count_valid": len(valid),
        "count_invalid": len(errors),
        "average": average,
        "min": min_val,
        "max": max_val,
        "errors": errors,
    }


if __name__ == "__main__":
    clean_scores = [78, 85.5, 92, 64, 71]
    print("Clean scores average:", calculate_average(clean_scores))

    mixed_scores = [80, "N/A", 105, True, 90.5, float("nan"), 70]
    summary = summarize_scores(mixed_scores)
    print("Mixed batch summary:", summary)
