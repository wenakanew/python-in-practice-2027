"""Session 1 — Practical Exercise 1 (STARTER): Participant Score Processor.

Complete the functions below so that all requirements are satisfied:
1. Accept a sequence of numeric scores (0 to 100 inclusive).
2. Calculate the arithmetic mean rounded to 2 decimal places.
3. Handle empty input cleanly by raising ValueError (or returning None when
   using `calculate_average_safe`).
4. Reject invalid values: booleans, strings, None, NaN, or scores outside [0, 100].
5. Add accurate Python 3.11+ type hints and clear docstrings.
6. Run `pytest` to verify your implementation once complete.

Tip: Remember that in Python `isinstance(True, int)` is `True`! Check for `bool` explicitly.
"""

from __future__ import annotations

from collections.abc import Sequence


def validate_score(score: object, min_score: float = 0.0, max_score: float = 100.0) -> float:
    """Validate a single participant score and return it as a float.

    TODO:
    - Reject booleans (`isinstance(score, bool)`).
    - Reject non-numeric values (not `int` or `float`).
    - Reject NaN or infinite floats (`math.isfinite`).
    - Reject values outside `[min_score, max_score]`.
    """
    raise NotImplementedError("Implement validate_score")


def calculate_average(scores: Sequence[object]) -> float:
    """Return the mean score rounded to 2 decimal places.

    TODO:
    - Raise `ValueError` if `scores` is empty.
    - Validate every score using `validate_score`.
    - Compute the average and round to 2 decimal places.
    """
    raise NotImplementedError("Implement calculate_average")


def summarize_scores(scores: Sequence[object]) -> dict[str, int | float | list[str]]:
    """Process a mixed batch of scores, keeping valid ones and logging invalid entries.

    Expected return keys:
        - "count_valid": int
        - "count_invalid": int
        - "average": float (0.0 if no valid scores)
        - "min": float (0.0 if no valid scores)
        - "max": float (0.0 if no valid scores)
        - "errors": list[str]
    """
    raise NotImplementedError("Implement summarize_scores")


if __name__ == "__main__":
    sample_scores = [78, 85.5, 92, 64, 71]
    print("Average score:", calculate_average(sample_scores))
