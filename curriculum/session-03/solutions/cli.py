"""Session 3 (SOLUTION) — Interactive CLI for the support-message triage app."""

from __future__ import annotations

import json
import sys

try:
    from .adapters import build_adapter_from_env
    from .triage import triage_message
except ImportError:
    from adapters import build_adapter_from_env  # type: ignore[no-redef]
    from triage import triage_message  # type: ignore[no-redef]


def main() -> int:
    adapter = build_adapter_from_env()
    message = " ".join(sys.argv[1:]).strip()
    if not message:
        message = input("Enter a support message to triage: ").strip()

    try:
        result = triage_message(message, adapter)
    except (TypeError, ValueError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result.model_dump(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
