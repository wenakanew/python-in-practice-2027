"""Refactored, modular, typed registration processor for Session 1 live coding.

Demonstrates:
- Clear naming and single-responsibility functions.
- Python 3.11+ type hints (`dataclass`, `Mapping`, `Sequence`, `Counter`).
- Explicit normalisation mapping instead of long `if/elif` chains.
- Specific exception handling instead of bare `except:`.
- Returning structured data so logic is easy to test with pytest.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

TRACK_ALIASES: dict[str, str] = {
    "backend": "backend",
    "api": "backend",
    "apis": "backend",
    "web api": "backend",
    "ai": "ai-ml",
    "ml": "ai-ml",
    "ai/ml": "ai-ml",
    "machine learning": "ai-ml",
    "python": "core-python",
    "core python": "core-python",
    "fundamentals": "core-python",
}


@dataclass(frozen=True)
class ProcessingSummary:
    """Structured result of processing event registration records."""

    total_records: int
    valid_records: int
    skipped_records: int
    counts_by_track: dict[str, int]


def normalise_track(raw_track: Any) -> str:
    """Normalise a raw track label into a canonical slug.

    Args:
        raw_track: Raw value extracted from a registration record.

    Returns:
        Canonical track slug such as ``"backend"``, ``"ai-ml"``,
        ``"core-python"``, or ``"other"``.

    Raises:
        ValueError: If ``raw_track`` is not a non-empty string.
    """
    if not isinstance(raw_track, str):
        raise ValueError(f"Track must be a string, got {type(raw_track).__name__}.")
    cleaned = " ".join(raw_track.strip().lower().split())
    if not cleaned:
        raise ValueError("Track cannot be empty or whitespace only.")
    return TRACK_ALIASES.get(cleaned, "other")


def process_registrations(
    records: Sequence[Mapping[str, Any]],
) -> ProcessingSummary:
    """Validate and aggregate registration records by canonical track.

    Records missing the ``"track"`` field or containing invalid values are
    counted under ``skipped_records`` rather than crashing the batch.
    """
    counter: Counter[str] = Counter()
    skipped = 0

    for record in records:
        if "track" not in record:
            skipped += 1
            continue
        try:
            canonical = normalise_track(record["track"])
        except ValueError:
            skipped += 1
            continue
        counter[canonical] += 1

    valid = sum(counter.values())
    return ProcessingSummary(
        total_records=len(records),
        valid_records=valid,
        skipped_records=skipped,
        counts_by_track=dict(sorted(counter.items())),
    )


def format_summary(summary: ProcessingSummary) -> str:
    """Format a :class:`ProcessingSummary` for terminal display."""
    lines = [
        f"Total records : {summary.total_records}",
        f"Valid records : {summary.valid_records}",
        f"Skipped       : {summary.skipped_records}",
        "Counts by track:",
    ]
    if not summary.counts_by_track:
        lines.append("  (none)")
    else:
        for track, count in summary.counts_by_track.items():
            lines.append(f"  - {track}: {count}")
    return "\n".join(lines)


SAMPLE_DATA: list[dict[str, Any]] = [
    {"name": "Participant A", "track": "  Backend "},
    {"name": "Participant B", "track": "AI/ML"},
    {"name": "Participant C", "track": "APIs"},
    {"name": "Participant D", "track": "Core Python"},
    {"name": "Participant E"},  # missing track key
    {"name": "Participant F", "track": None},  # invalid type
    {"name": "Participant G", "track": "ai"},
    {"name": "Participant H", "track": "Game Dev"},
]

if __name__ == "__main__":
    result = process_registrations(SAMPLE_DATA)
    print(format_summary(result))
