"""Session 1 — Extension Challenge (SOLUTION): Performance & Time Complexity.

Compares O(n^2) duplicate detection using a list versus O(n) duplicate
detection using a set, measured with `time.perf_counter()`.

Run directly:
    python curriculum/session-01/solutions/performance_comparison.py
"""

from __future__ import annotations

import time
from collections.abc import Sequence


def find_duplicates_list(items: Sequence[str]) -> list[str]:
    """Find duplicates using list membership checks — O(n^2) worst case.

    Each ``item in seen`` scans the list linearly, so doubling input size
    roughly quadruples runtime.
    """
    seen: list[str] = []
    duplicates: list[str] = []
    for item in items:
        if item in seen:
            if item not in duplicates:
                duplicates.append(item)
        else:
            seen.append(item)
    return duplicates


def find_duplicates_set(items: Sequence[str]) -> list[str]:
    """Find duplicates using set membership checks — O(n) average case.

    Hash-table lookups in Python sets are O(1) on average while preserving
    first-seen duplicate order via a companion list.
    """
    seen: set[str] = set()
    added: set[str] = set()
    duplicates: list[str] = []
    for item in items:
        if item in seen:
            if item not in added:
                added.add(item)
                duplicates.append(item)
        else:
            seen.add(item)
    return duplicates


def benchmark(size: int = 10_000) -> dict[str, float]:
    """Measure runtime in milliseconds for both implementations."""
    dataset = [f"P-{i:05d}" for i in range(size)] + [f"P-{i:05d}" for i in range(0, size, 100)]

    start = time.perf_counter()
    list_result = find_duplicates_list(dataset)
    list_ms = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    set_result = find_duplicates_set(dataset)
    set_ms = (time.perf_counter() - start) * 1000

    assert list_result == set_result, "Implementations must return identical output!"

    return {
        "n": float(len(dataset)),
        "duplicates_found": float(len(set_result)),
        "list_ms": round(list_ms, 2),
        "set_ms": round(set_ms, 2),
        "speedup": round(list_ms / set_ms, 1) if set_ms > 0 else 0.0,
    }


if __name__ == "__main__":
    for n in (2_000, 6_000, 12_000):
        stats = benchmark(n)
        print(
            f"n={int(stats['n']):>6} | dupes={int(stats['duplicates_found']):>3} | "
            f"list O(n^2): {stats['list_ms']:>7.2f} ms | "
            f"set O(n): {stats['set_ms']:>5.2f} ms | "
            f"speedup: {stats['speedup']}x"
        )
