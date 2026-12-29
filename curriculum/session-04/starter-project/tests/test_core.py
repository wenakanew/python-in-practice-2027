"""Starter automated tests for the Python Build Challenge project."""

from __future__ import annotations

from app.core import filter_resources


def test_filter_resources_returns_all_by_default() -> None:
    results = filter_resources()
    assert len(results) == 4


def test_filter_resources_by_topic_case_insensitive() -> None:
    results = filter_resources(topic="  Backend ")
    assert len(results) == 1
    assert results[0].title == "FastAPI Official Tutorial"


def test_filter_resources_by_level_and_no_matches() -> None:
    beginners = filter_resources(level="beginner")
    assert len(beginners) == 2

    none_found = filter_resources(topic="quantum-computing")
    assert none_found == []
