"""Session 1 — Practical Exercise 2 (SOLUTION): Event Registration Summary."""

from __future__ import annotations

from collections import Counter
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
    """Normalise a track string to its canonical display name."""
    if not isinstance(raw_track, str):
        return "Unspecified"

    cleaned = " ".join(raw_track.strip().lower().split())
    if not cleaned:
        return "Unspecified"

    return TRACK_MAP.get(cleaned, cleaned.title())


def build_registration_summary(
    records: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Build a deduplicated, normalised summary of event registrations."""
    seen_ids: set[str] = set()
    track_counts: Counter[str] = Counter()
    duplicates = 0
    invalid = 0

    for record in records:
        if not isinstance(record, Mapping):
            invalid += 1
            continue

        raw_id = record.get("participant_id")
        if not isinstance(raw_id, str) or not raw_id.strip():
            invalid += 1
            continue

        normalised_id = raw_id.strip().lower()
        if normalised_id in seen_ids:
            duplicates += 1
            continue

        seen_ids.add(normalised_id)
        track = normalise_track(record.get("track"))
        track_counts[track] += 1

    return {
        "total_received": len(records),
        "unique_valid": len(seen_ids),
        "duplicates_removed": duplicates,
        "invalid_records": invalid,
        "tracks": dict(sorted(track_counts.items())),
    }


def render_report(summary: Mapping[str, Any]) -> str:
    """Render a registration summary dictionary into a readable report."""
    lines = [
        "Python in Practice 2027 — Registration Summary",
        "-" * 46,
        f"Total records received : {summary['total_received']}",
        f"Unique valid records   : {summary['unique_valid']}",
        f"Duplicates removed     : {summary['duplicates_removed']}",
        f"Invalid records        : {summary['invalid_records']}",
        "",
        "Registrations by Track:",
    ]

    tracks: Mapping[str, int] = summary["tracks"]
    if not tracks:
        lines.append("  (no valid registrations)")
    else:
        for track_name, count in tracks.items():
            lines.append(f"  {track_name:<25} {count}")

    return "\n".join(lines)


if __name__ == "__main__":
    sample_records: list[dict[str, Any]] = [
        {"participant_id": "P-001", "track": "  backend "},
        {"participant_id": "P-002", "track": "AI/ML"},
        {"participant_id": "p-001", "track": "APIs"},  # duplicate ID
        {"participant_id": "P-003", "track": "core   python"},
        {"participant_id": "P-004"},  # missing track
        {"participant_id": "", "track": "ai"},  # invalid ID
        {"track": "fastapi"},  # missing ID
        {"participant_id": "P-005", "track": "Data Viz"},  # unmapped track
        {"participant_id": "P-006", "track": "ml"},
    ]
    print(render_report(build_registration_summary(sample_records)))
