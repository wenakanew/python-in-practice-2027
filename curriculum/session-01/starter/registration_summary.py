"""Session 1 — Practical Exercise 2 (STARTER): Event Registration Summary.

Complete the functions below to process event registration records:
1. Count registrations by normalised technical track.
2. Handle missing or malformed fields gracefully without crashing.
3. Normalise inconsistent category names (casing, extra whitespace, aliases).
4. Deduplicate repeated registrations by participant ID (case-insensitive).
5. Produce a clean, human-readable summary dictionary and formatted report.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any


TRACK_MAP: dict[str, str] = {
    "backend": "Backend & APIs",
    "apis": "Backend & APIs",
    "api": "Backend & APIs",
    "fastapi": "Backend & APIs",
    "ai": "AI & Machine Learning",
    "ml": "AI & Machine Learning",
    "ai/ml": "AI & Machine Learning",
    "machine learning": "AI & Machine Learning",
    "python": "Python Fundamentals",
    "core python": "Python Fundamentals",
    "automation": "Automation & Tooling",
}


def normalise_track(raw_track: Any) -> str:
    """Normalise a track string to its canonical display name.

    TODO:
    - If `raw_track` is missing, not a string, or blank, return "Unspecified".
    - Trim whitespace, collapse multiple internal spaces, and lowercase for lookup.
    - Return mapped canonical name if found, otherwise title-case the cleaned value.
    """
    raise NotImplementedError("Implement normalise_track")


def build_registration_summary(
    records: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Build a summary dict from raw registration records.

    Expected return keys:
        - "total_received": int
        - "unique_valid": int
        - "duplicates_removed": int
        - "invalid_records": int
        - "tracks": dict[str, int]  (sorted alphabetically by track name)

    Validation rules:
        - Each record must have a non-empty string `"participant_id"`.
        - Deduplicate by normalised lowercase `"participant_id"` (keep first occurrence).
    """
    raise NotImplementedError("Implement build_registration_summary")


def render_report(summary: Mapping[str, Any]) -> str:
    """Render the registration summary as a clean text report."""
    raise NotImplementedError("Implement render_report")
