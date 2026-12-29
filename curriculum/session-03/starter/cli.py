"""Session 3 (STARTER) — Simple CLI entrypoint for testing triage interactively."""

from __future__ import annotations

import json
import sys

try:
    from .adapters import DeterministicMockAdapter
    from .triage import triage_message
except ImportError:
    from adapters import DeterministicMockAdapter  # type: ignore[no-redef]
    from triage import triage_message  # type: ignore[no-redef]


def main() -> int:
    message = " ".join(sys.argv[1:]).strip()
    if not message:
        message = input("Enter a participant support message: ").strip()
    result = triage_message(message, DeterministicMockAdapter())
    print(json.dumps(result.__dict__, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
