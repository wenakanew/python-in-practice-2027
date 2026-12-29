"""Automated tests for Session 1 live-coding demo (refactored_registrations)."""

from __future__ import annotations

import pytest

from demo.refactored_registrations import (
    format_summary,
    normalise_track,
    process_registrations,
)


def test_demo_normalise_track_valid_and_fallback() -> None:
    assert normalise_track("  APIs ") == "backend"
    assert normalise_track("Machine   Learning") == "ai-ml"
    assert normalise_track("Core Python") == "core-python"
    assert normalise_track("Cybersecurity") == "other"


@pytest.mark.parametrize("bad_track", [None, "", "   ", 42])
def test_demo_normalise_track_rejects_invalid(bad_track: object) -> None:
    with pytest.raises(ValueError):
        normalise_track(bad_track)


def test_demo_process_registrations_counts_and_skips() -> None:
    records = [
        {"name": "A", "track": "backend"},
        {"name": "B", "track": "ai/ml"},
        {"name": "C"},
        {"name": "D", "track": None},
    ]
    summary = process_registrations(records)
    assert summary.total_records == 4
    assert summary.valid_records == 2
    assert summary.skipped_records == 2
    assert summary.counts_by_track == {"ai-ml": 1, "backend": 1}

    formatted = format_summary(summary)
    assert "ai-ml: 1" in formatted
    assert "backend: 1" in formatted
