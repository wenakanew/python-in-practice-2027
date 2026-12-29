# Session 1: Python Under the Hood — Live Coding & Modern Development

- **Time:** 9:15 AM – 10:45 AM EAT (90 minutes hands-on)
- **Format:** Live coding, guided refactoring, paired exercises, and pytest verification
- **Prerequisites:** Basic familiarity with Python variables, loops, and functions (no prior testing or packaging experience required)

## Folder Contents

| Path | Purpose |
|---|---|
| `instructor-guide.md` | Minute-by-minute teaching plan, live-coding script, facilitation notes, and troubleshooting |
| `participant-workbook.md` | Concept walkthrough, step-by-step exercises, expected outputs, checkpoints, and reflection prompts |
| `slides.md` | Projection-ready Marp presentation deck |
| `further-reading.md` | Curated free references for continued learning |
| `demo/legacy_registrations.py` | Deliberately imperfect script used at the start of live refactoring |
| `demo/refactored_registrations.py` | Modular, typed, testable version produced during live refactoring |
| `starter/score_processor.py` | Exercise 1 starter template |
| `starter/registration_summary.py` | Exercise 2 starter template |
| `solutions/score_processor.py` | Complete Exercise 1 solution |
| `solutions/registration_summary.py` | Complete Exercise 2 solution |
| `solutions/performance_comparison.py` | Extension challenge comparing `O(n²)` vs. `O(n)` duplicate detection |
| `tests/` | Automated `pytest` suite covering demo and exercise solutions |

## Quick Verification

```bash
# Run the legacy vs. refactored demos
python curriculum/session-01/demo/legacy_registrations.py
python curriculum/session-01/demo/refactored_registrations.py

# Run solutions
python curriculum/session-01/solutions/score_processor.py
python curriculum/session-01/solutions/registration_summary.py
python curriculum/session-01/solutions/performance_comparison.py

# Run automated tests for Session 1
pytest curriculum/session-01/tests
```
