# Session 1 Instructor Guide — Python Under the Hood

**Duration:** 90 minutes (9:15 AM – 10:45 AM EAT)  
**Target Audience:** University students and emerging Python developers (expected 100+ participants; 6 planned mentors, 10:1 target ratio)  
**Tools Required:** Python 3.11+, VS Code (or any editor), terminal, `pytest`

---

## Learning Objectives

By the end of Session 1, participants will be able to:

1. Choose appropriate built-in data structures (`list`, `dict`, `set`, `Counter`) and comprehensions for real tasks.
2. Decompose monolithic scripts into small, single-responsibility functions with clear names.
3. Apply Python 3.11+ type hints and concise docstrings to improve clarity and tooling support.
4. Catch specific exceptions instead of bare `except:` blocks and validate inputs explicitly.
5. Debug edge cases systematically using tracebacks, minimal reproductions, and targeted `assert`/print checks.
6. Write and execute automated tests with `pytest`.
7. Create isolated virtual environments (`venv`) and manage pinned dependencies with `pip`.
8. Recognise basic time-complexity trade-offs (e.g., `O(n²)` list scans vs. `O(n)` set lookups).

---

## Minute-by-Minute Lesson Plan

| Time | Minutes | Segment | Activity & Instructor Focus |
|---|---:|---|---|
| 09:15 – 09:20 | 5 | Framing & Environment Check | Confirm everyone has Python 3.11+ and `venv` active. Explain *why* maintainable Python matters beyond syntax. |
| 09:20 – 09:32 | 12 | Data Structures & Comprehensions | Contrast `list`, `dict`, `set`, and `Counter` on registration data. Show a clean dict/list comprehension vs. overly clever nested comprehensions. |
| 09:32 – 09:50 | 18 | Live Coding: Refactoring Imperfect Code | Run `demo/legacy_registrations.py`. Ask the room to spot smells. Refactor step-by-step toward `demo/refactored_registrations.py`: naming, `normalise_track()`, type hints, `dataclass`, explicit `ValueError`, structured return object. |
| 09:50 – 10:00 | 10 | Debugging & `pytest` Basics | Introduce `pytest` assertions, `pytest.raises`, and `@pytest.mark.parametrize`. Run `pytest curriculum/session-01/tests/test_refactored_registrations.py`. |
| 10:00 – 10:05 | 5 | Virtual Environments & Packaging | Briefly walk through `python -m venv .venv`, activation on Windows/macOS/Linux, and `pip install -r curriculum/requirements.txt`. |
| 10:05 – 10:22 | 17 | Practical Exercise 1: Score Processor | Participants edit `starter/score_processor.py`. Highlight the Python `bool` is a subclass of `int` trap (`isinstance(True, int) == True`) and `math.isfinite()`. |
| 10:22 – 10:37 | 15 | Practical Exercise 2: Registration Summary | Participants edit `starter/registration_summary.py`. Mentors circulate to help with whitespace normalisation and case-insensitive ID deduplication. |
| 10:37 – 10:42 | 5 | Debrief & Extension Preview | Walk through one subtle edge case from Exercise 1 (`NaN`, `bool`) and briefly show `solutions/performance_comparison.py` (`O(n²)` vs. `O(n)`). |
| 10:42 – 10:45 | 3 | Wrap-up & Assessment Check | Ask 2 rapid verbal check-in questions. Remind participants to stretch during the 15-minute coffee break. |

---

## Live-Coding Talking Points

### 1. Diagnosing `demo/legacy_registrations.py`
Ask the room: *"If this script breaks on Friday morning with 100+ registrations, what makes it painful to fix?"*
Guide responses to these six concrete issues:
1. Cryptic names (`proc`, `d`, `r`, `x`, `t`) hide intent.
2. One function parses, normalises, counts, and prints — impossible to unit-test cleanly.
3. Bare `except:` hides `KeyError`, `AttributeError`, and even `KeyboardInterrupt`.
4. No type hints or docstrings — callers must read the whole body to know what goes in and comes out.
5. Long `if/elif` chains duplicate logic; a dictionary lookup table (`TRACK_ALIASES`) scales cleanly.
6. Side effects (`print`) mixed with computation make reusing the data in an API (Session 2!) awkward.

### 2. Deliberate Edge-Case Demonstration
Pass `{"name": "Participant F", "track": None}` and `{"name": "Participant G", "track": "   "}`.
- Show how `raw_track.strip()` raises `AttributeError` when `raw_track` is `None`.
- Show how checking `isinstance(raw_track, str)` and stripping before checking emptiness turns an unpredictable crash into a clear, testable `ValueError`.

### 3. Virtual Environment Rule of Thumb
Emphasise: *"One project, one `.venv`. Never commit `.venv/` to Git; commit `requirements.txt` or `pyproject.toml` so teammates can reproduce your environment."*

---

## Mentor Facilitation Notes

- **First 5 minutes of Exercise 1:** Ensure nobody is editing `solutions/` by mistake. Confirm files are saved before running `pytest`.
- **Supporting beginners:** Guide them to read the *bottom line* of the Python traceback first, then the line number in their file.
- **Keeping advanced learners engaged:** Point fast finishers to `solutions/performance_comparison.py` and ask them to predict runtime ratios before running `n=2000`, `n=6000`, `n=12000`.

---

## Common Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'solutions'` | Running `pytest` from the wrong directory | Run `pytest` from the repository root (`python-in-practice-2027/`), which loads `pyproject.toml`. |
| `isinstance(True, int)` passes validation | `bool` subclasses `int` in Python | Check `if isinstance(score, bool)` *before* `isinstance(score, (int, float))`. |
| `python` command not found on Windows | Python not on `PATH` | Use the `py -3.11` launcher instead. |
| PowerShell blocks `.venv\Scripts\Activate.ps1` | Windows execution policy | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` or use Command Prompt (`activate.bat`). |

---

## Post-Session Assessment Questions (Answers for Facilitator)

1. **Why is a bare `except:` considered bad practice?**  
   It catches *everything* including `KeyboardInterrupt`, `SystemExit`, and unexpected programming bugs like `NameError`, making defects silent and hard to diagnose.
2. **Why does `set` outperform `list` for repeated duplicate checks?**  
   `x in some_list` scans sequentially (`O(n)` per check, `O(n²)` total), whereas `x in some_set` uses hashing (`O(1)` average per check, `O(n)` total).
3. **Why should business logic return data instead of calling `print()` directly?**  
   Returning structured data (`dict`, `dataclass`) lets the same logic power a CLI, a FastAPI endpoint, and automated `pytest` assertions without scraping stdout.
