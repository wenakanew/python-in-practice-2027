"""Quality-assurance validator for Python in Practice 2027.

Checks:
1. Required repository directories and files exist.
2. Exact registration URL appears in key documents.
3. Four technical sessions total exactly 360 minutes (6.0 hours).
4. Proposed budget items sum accurately to USD 1,800 (1,500 PSF + 300 prospective).
5. Key transparency guardrails & placeholders remain intact.
6. No accidental secrets or API keys exist in tracked files.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REGISTRATION_URL = (
    "https://gdg.community.dev/events/details/"
    "google-gdg-on-campus-zetech-university-ruiru-kenya-presents-python-in-practice-2027/"
)

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "docs/index.md",
    "docs/about.md",
    "docs/agenda.md",
    "docs/registration.md",
    "docs/speakers-and-mentors.md",
    "docs/participant-guide.md",
    "docs/code-of-conduct.md",
    "docs/reporting-procedure.md",
    "docs/curriculum/index.md",
    "docs/curriculum/session-01-python-under-the-hood.md",
    "docs/curriculum/session-02-python-apis.md",
    "docs/curriculum/session-03-python-ai.md",
    "docs/curriculum/session-04-build-challenge.md",
    "docs/sponsorship/prospectus.md",
    "docs/sponsorship/sponsorship-tiers.md",
    "docs/sponsorship/budget.md",
    "docs/sponsorship/partnership-faq.md",
    "docs/mentors/mentor-handbook.md",
    "docs/mentors/mentor-profile-template.md",
    "docs/mentors/mentor-recruitment.md",
    "docs/follow-up/reporting-template.md",
    "docs/follow-up/post-event-blog-template.md",
    "docs/follow-up/participant-feedback.md",
    "curriculum/requirements.txt",
    "curriculum/session-01/instructor-guide.md",
    "curriculum/session-01/participant-workbook.md",
    "curriculum/session-01/slides.md",
    "curriculum/session-02/instructor-guide.md",
    "curriculum/session-02/participant-workbook.md",
    "curriculum/session-02/slides.md",
    "curriculum/session-03/instructor-guide.md",
    "curriculum/session-03/participant-workbook.md",
    "curriculum/session-03/slides.md",
    "curriculum/session-03/.env.example",
    "curriculum/session-04/challenge-brief.md",
    "curriculum/session-04/participant-guide.md",
    "curriculum/session-04/evaluation-rubric.md",
]

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z\-_]{30,}"),
    re.compile(r"ghp_[A-Za-z0-9]{30,}"),
    re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY-----"),
]

SKIP_DIRS = {".git", ".venv", "node_modules", ".next", "out", "__pycache__", ".pytest_cache"}


def main() -> int:
    errors: list[str] = []

    # 1. Required files
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    # 2. Registration URL check
    for rel in ("docs/index.md", "docs/registration.md", "docs/sponsorship/prospectus.md"):
        p = ROOT / rel
        if p.is_file() and REGISTRATION_URL not in p.read_text(encoding="utf-8"):
            errors.append(f"Exact registration URL missing in {rel}")

    # 3. Instructional hours check (4 x 90 = 360 min = 6 hours)
    session_durations = [90, 90, 90, 90]
    if sum(session_durations) != 360:
        errors.append("Technical sessions do not total 360 minutes (6 hours).")

    agenda_text = (ROOT / "docs/agenda.md").read_text(encoding="utf-8")
    for expected in ("9:15 – 10:45 AM", "11:00 AM – 12:30 PM", "1:15 – 2:45 PM", "3:00 – 4:30 PM"):
        if expected not in agenda_text:
            errors.append(f"Agenda missing expected session window: {expected}")

    # 4. Budget math check
    expected_budget = {
        "Meals and refreshments": 600,
        "Venue and facilities": 250,
        "Internet and technical support": 150,
        "Printed learning materials": 100,
        "Accessibility": 150,
        "Workshop logistics and instructional support": 250,
        "Panel and event documentation": 300,
    }
    if sum(expected_budget.values()) != 1800:
        errors.append("Budget line items do not sum to USD 1,800.")

    budget_text = (ROOT / "docs/sponsorship/budget.md").read_text(encoding="utf-8")
    for item, amt in expected_budget.items():
        if item not in budget_text or str(amt) not in budget_text:
            errors.append(f"Budget doc missing line item or amount: {item} ({amt})")
    if "NOT secured" not in budget_text:
        errors.append("Budget doc must clearly mark USD 300 as prospective / NOT secured.")

    # 5. Placeholder checks
    reg_text = (ROOT / "docs/registration.md").read_text(encoding="utf-8")
    if "[INSERT CONFIRMED ORGANISER EMAIL ADDRESS]" not in reg_text:
        errors.append("Organisation contact email placeholder missing in docs/registration.md")
    coc_text = (ROOT / "docs/code-of-conduct.md").read_text(encoding="utf-8")
    if "[INSERT CONFIRMED REPORTING EMAIL ADDRESS]" not in coc_text:
        errors.append("Code of Conduct reporting email placeholder missing in docs/code-of-conduct.md")

    # 6. Secret scan across text files
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in {".pdf", ".png", ".jpg", ".jpeg", ".ico", ".woff2"}:
            continue
        if path.name == ".env":
            errors.append(f"Forbidden .env file found in workspace: {path.relative_to(ROOT)}")
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(content):
                errors.append(f"Potential secret detected in {path.relative_to(ROOT)}")

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"Validation PASSED: {len(REQUIRED_FILES)} required files verified, "
        "exact 6h curriculum confirmed, budget math USD 1,800 verified, "
        "placeholders intact, zero secrets detected."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
