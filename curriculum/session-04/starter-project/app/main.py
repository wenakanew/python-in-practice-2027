"""Minimal CLI entrypoint for the Build Challenge starter project."""

from __future__ import annotations

import argparse

try:
    from app.core import filter_resources
except ImportError:
    from core import filter_resources  # type: ignore[no-redef]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Python Learning Resource Finder (Build Challenge Starter)"
    )
    parser.add_argument("--topic", help="Filter by topic (python, backend, testing, ai)")
    parser.add_argument("--level", help="Filter by level (beginner, intermediate)")
    args = parser.parse_args()

    matches = filter_resources(topic=args.topic, level=args.level)
    if not matches:
        print("No matching resources found.")
        return 0

    for item in matches:
        print(f"- [{item.topic.upper()} | {item.level}] {item.title}\n  {item.url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
