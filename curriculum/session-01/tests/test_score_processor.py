"""Automated tests for Session 1 — Practical Exercise 1 (score_processor)."""

from __future__ import annotations

import math

import pytest

from solutions.score_processor import (
    calculate_average,
    summarize_scores,
    validate_score,
)


def test_validate_score_accepts_boundaries_and_floats() -> None:
    assert validate_score(0) == 0.0
    assert validate_score(100) == 100.0
    assert validate_score(75.5) == 75.5


@pytest.mark.parametrize("bad_value", [True, False, "85", None, [50]])
def test_validate_score_rejects_non_numeric_and_booleans(bad_value: object) -> None:
    with pytest.raises(TypeError):
        validate_score(bad_value)


@pytest.mark.parametrize("out_of_range", [-0.1, 100.1, float("nan"), float("inf"), float("-inf")])
def test_validate_score_rejects_out_of_range_and_non_finite(out_of_range: float) -> None:
    with pytest.raises(ValueError):
        validate_score(out_of_range)


def test_calculate_average_valid_scores() -> None:
    assert calculate_average([80, 90, 100]) == 90.0
    assert calculate_average([70, 75, 82]) == 75.67


def test_calculate_average_empty_raises_value_error() -> None:
    with pytest.raises(ValueError, match="empty"):
        calculate_average([])


def test_calculate_average_rejects_invalid_entry() -> None:
    with pytest.raises(TypeError):
        calculate_average([80, "ninety", 70])


def test_summarize_scores_mixed_batch() -> None:
    result = summarize_scores([80, "bad", True, 110, math.nan, 90, 70])
    assert result["count_valid"] == 3
    assert result["count_invalid"] == 4
    assert result["average"] == 80.0
    assert result["min"] == 70.0
    assert result["max"] == 90.0
    assert len(result["errors"]) == 4


def test_summarize_scores_all_invalid_returns_zero_metrics() -> None:
    result = summarize_scores(["bad", None, 999])
    assert result["count_valid"] == 0
    assert result["count_invalid"] == 3
    assert result["average"] == 0.0
    assert result["min"] == 0.0
    assert result["max"] == 0.0
