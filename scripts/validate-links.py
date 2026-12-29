"""Internal Markdown link validator for the Python in Practice 2027 repository.

Checks every relative Markdown link `[label](target)` across docs/, curriculum/,
resources/, deliverables/, and root Markdown files (skipping external URLs,
anchors, mailto links, and generated/vendor directories).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_DIRS = {".git", ".venv", "node_modules", ".next", "out", "__pycache__", ".pytest_cache"}


def strip_code_fences(text: str) -> str:
    """Remove fenced code blocks so example snippets are not checked as links."""
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def main() -> int:
    broken: list[str] = []
    checked = 0

    for md_file in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in md_file.parts):
            continue
        raw = strip_code_fences(md_file.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(raw):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#", "<")):
                continue
            target_path_str = target.split("#", 1)[0].strip()
            if not target_path_str:
                continue
            resolved = (md_file.parent / target_path_str).resolve()
            checked += 1
            if not resolved.exists():
                rel_src = md_file.relative_to(ROOT)
                broken.append(f"{rel_src} -> {target}")

    if broken:
        print(f"BROKEN LINKS FOUND ({len(broken)} of {checked} checked):")
        for item in broken:
            print(f"  - {item}")
        return 1

    print(f"Link check PASSED: {checked} internal Markdown links verified, 0 broken.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
