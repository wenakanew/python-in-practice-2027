# Session 1: Python Under the Hood — Live Coding & Modern Development

- **Time:** 9:15 AM – 10:45 AM EAT (90 minutes hands-on)
- **Prerequisites:** Basic Python syntax (variables, loops, conditionals, simple functions)
- **Source & Tests:** `curriculum/session-01/`

## Learning Objectives

By the end of Session 1, participants can:

1. Select appropriate Python data structures (`list`, `dict`, `set`, `Counter`) and clean comprehensions.
2. Refactor monolithic scripts into modular, single-responsibility functions.
3. Apply Python 3.11+ type hints and concise docstrings.
4. Use specific exception handling instead of bare `except:` blocks.
5. Debug edge cases systematically and verify behaviour with `pytest`.
6. Create isolated virtual environments (`venv`) and manage pinned dependencies.
7. Recognise basic time-complexity differences (`O(n²)` vs. `O(n)`).

## Detailed Lesson Plan (90 Minutes)

| Time | Minutes | Topic | Activity |
|---|---:|---|---|
| 09:15 – 09:20 | 5 | Environment Check & Framing | Verify Python 3.11+ and `.venv`; why maintainable code matters. |
| 09:20 – 09:32 | 12 | Data Structures & Comprehensions | Compare `list`, `dict`, `set`, and `Counter` on registration data. |
| 09:32 – 09:50 | 18 | Live Refactoring Demo | Refactor `demo/legacy_registrations.py` into `demo/refactored_registrations.py`. |
| 09:50 – 10:00 | 10 | Debugging & `pytest` | Tracebacks, `pytest.raises`, `@pytest.mark.parametrize`. |
| 10:00 – 10:05 | 5 | Virtual Environments | `python -m venv .venv`, activation, `requirements.txt`. |
| 10:05 – 10:22 | 17 | Exercise 1: Score Processor | Complete `starter/score_processor.py` and verify edge cases. |
| 10:22 – 10:37 | 15 | Exercise 2: Registration Summary | Complete `starter/registration_summary.py`. |
| 10:37 – 10:42 | 5 | Debrief & Complexity Preview | Review `solutions/performance_comparison.py`. |
| 10:42 – 10:45 | 3 | Wrap-up & Check | Verbal check-in questions before coffee break. |

## Core Concept Example: Refactoring & Validation

**Before (fragile):** bare `except:`, cryptic names, mixed `print()` side effects.

**After (typed, testable):**
```python
def normalise_track(raw_track: Any) -> str:
    if not isinstance(raw_track, str):
        raise ValueError(f"Track must be a string, got {type(raw_track).__name__}.")
    cleaned = " ".join(raw_track.strip().lower().split())
    if not cleaned:
        raise ValueError("Track cannot be empty or whitespace only.")
    return TRACK_ALIASES.get(cleaned, "other")
```

## Practical Exercises & Expected Outputs

### Exercise 1 — Participant Score Processor (`starter/score_processor.py`)
- Validate scores in `[0, 100]`, explicitly rejecting `bool` (since `isinstance(True, int)` is `True`), strings, `None`, `NaN`, and infinities.
- Raise `ValueError` on empty input in `calculate_average()`.
- Return structured batch summary (`count_valid`, `count_invalid`, `average`, `min`, `max`, `errors`).
- **Expected output:** `Clean scores average: 78.1`; mixed batch yields `count_valid: 3, count_invalid: 4, average: 80.17`.

### Exercise 2 — Event Registration Summary (`starter/registration_summary.py`)
- Normalise aliases (`"  backend "`, `"APIs"` → `"Backend & APIs"`, `"ai/ml"` → `"AI & Machine Learning"`).
- Handle missing/blank track labels as `"Unspecified"`.
- Deduplicate case-insensitive `participant_id` values and produce a sorted summary report.
- **Expected output:** 9 received → 6 unique valid, 1 duplicate removed, 2 invalid records.

## Extension Challenge

Run `curriculum/session-01/solutions/performance_comparison.py`:
- Verified benchmark output (Python 3.13.2):
  - `n= 2020`: list `O(n²)` `49.03 ms` vs. set `O(n)` `0.50 ms` (**97.7× speedup**)
  - `n= 6060`: list `O(n²)` `512.17 ms` vs. set `O(n)` `7.57 ms` (**67.7× speedup**)
  - `n=12120`: list `O(n²)` `2241.40 ms` vs. set `O(n)` `2.13 ms` (**1050.2× speedup**)

## Assessment Questions

1. Why is a bare `except:` dangerous?
2. Why does `isinstance(True, int)` evaluate to `True` in Python, and how do you guard against it?
3. Why should business logic return structured data instead of printing directly?

## Further Reading

- [Official Python Tutorial](https://docs.python.org/3/tutorial/)
- [PEP 8 Style Guide](https://peps.python.org/pep-0008/)
- [`pytest` Getting Started](https://docs.pytest.org/en/stable/getting-started.html)
- [Python Time Complexity Wiki](https://wiki.python.org/moin/TimeComplexity)
