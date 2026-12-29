"""Automated tests for Session 1 — Practical Exercise 2 (registration_summary)."""

from __future__ import annotations

from solutions.performance_comparison import (
    find_duplicates_list,
    find_duplicates_set,
)
from solutions.registration_summary import (
    build_registration_summary,
    normalise_track,
    render_report,
)


def test_normalise_track_aliases_and_whitespace() -> None:
    assert normalise_track("  Backend  ") == "Backend & APIs"
    assert normalise_track("APIs") == "Backend & APIs"
    assert normalise_track("ai/ml") == "AI & Machine Learning"
    assert normalise_track("Machine   Learning") == "AI & Machine Learning"
    assert normalise_track("core python") == "Python Fundamentals"
    assert normalise_track("data viz") == "Data Viz"


def test_normalise_track_missing_or_blank() -> None:
    assert normalise_track(None) == "Unspecified"
    assert normalise_track("") == "Unspecified"
    assert normalise_track("   ") == "Unspecified"
    assert normalise_track(123) == "Unspecified"


def test_build_registration_summary_deduplicates_and_handles_invalid() -> None:
    records = [
        {"participant_id": "P-01", "track": "backend"},
        {"participant_id": "p-01", "track": "ai"},  # duplicate ID
        {"participant_id": "P-02", "track": "AI/ML"},
        {"participant_id": "P-03"},  # missing track
        {"participant_id": "   ", "track": "python"},  # blank ID
        {"track": "fastapi"},  # missing ID
        {"participant_id": "P-04", "track": "ml"},
    ]
    summary = build_registration_summary(records)
    assert summary["total_received"] == 7
    assert summary["unique_valid"] == 4
    assert summary["duplicates_removed"] == 1
    assert summary["invalid_records"] == 2
    assert summary["tracks"] == {
        "AI & Machine Learning": 2,
        "Backend & APIs": 1,
        "Unspecified": 1,
    }


def test_render_report_contains_key_sections() -> None:
    summary = build_registration_summary([{"participant_id": "P-10", "track": "apis"}])
    report = render_report(summary)
    assert "Python in Practice 2027" in report
    assert "Backend & APIs" in report
    assert "Unique valid records   : 1" in report


def test_duplicate_finders_match_output() -> None:
    data = ["a", "b", "c", "b", "d", "a", "b"]
    assert find_duplicates_list(data) == ["b", "a"]
    assert find_duplicates_set(data) == ["b", "a"]
