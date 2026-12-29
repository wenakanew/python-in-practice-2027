# Session 1 Participant Workbook — Python Under the Hood

**Time:** 9:15 AM – 10:45 AM EAT (90 minutes)  
**Organiser:** GDG on Campus Zetech — Python in Practice 2027

---

## Goals for This Session

By the end of these 90 minutes, you will have:
- Refactored messy Python into clean, modular, type-hinted functions.
- Built and tested a **Participant Score Processor** handling real edge cases.
- Built a **Registration Summary** processor with deduplication and normalisation.
- Run your first automated test suite with `pytest`.

---

## Concept Quick Reference

### 1. Choosing the Right Data Structure
- **`list`** — ordered sequence when duplicates matter (e.g., scores).
- **`dict`** — key-value lookup, mapping aliases (`{"apis": "backend"}`).
- **`set`** — unique items with fast `O(1)` average membership checks (`seen_ids`).
- **`collections.Counter`** — clean frequency counting without manual `if key in counts:` boilerplate.

### 2. Type Hints & Docstrings
```python
def normalise_track(raw_track: object) -> str:
    """Convert raw track text into a canonical slug."""
    if not isinstance(raw_track, str):
        raise ValueError("Track must be a string.")
    cleaned = " ".join(raw_track.strip().lower().split())
    if not cleaned:
        raise ValueError("Track cannot be empty.")
    return cleaned
```
Type hints document expectations for humans, editors, and tools like `mypy` or VS Code IntelliSense.

### 3. Virtual Environments
Always isolate workshop packages inside `.venv`:
```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Windows (CMD):        .venv\Scripts\activate.bat
# macOS / Linux:        source .venv/bin/activate
pip install -r curriculum/requirements.txt
```

---

## Practical Exercise 1: Participant Score Processor

**File to edit:** `curriculum/session-01/starter/score_processor.py`

### Requirements
1. Implement `validate_score(score, min_score=0.0, max_score=100.0) -> float`:
   - Reject booleans (`True`, `False`) with `TypeError` (*hint: `bool` is a subclass of `int` in Python!*).
   - Reject non-numeric types (`str`, `None`, `list`) with `TypeError`.
   - Reject `NaN`, `inf`, `-inf` using `math.isfinite()` with `ValueError`.
   - Reject values `< 0` or `> 100` with `ValueError`.
2. Implement `calculate_average(scores) -> float`:
   - Raise `ValueError` if `scores` is empty.
   - Validate each score, return the arithmetic mean rounded to 2 decimal places.
3. Implement `summarize_scores(scores) -> dict`:
   - Separate valid scores from invalid ones without crashing the batch.
   - Return keys: `"count_valid"`, `"count_invalid"`, `"average"`, `"min"`, `"max"`, `"errors"`.
   - When there are zero valid scores, `"average"`, `"min"`, and `"max"` should be `0.0`.

### Expected Output Check
Running `python curriculum/session-01/solutions/score_processor.py` prints:
```text
Clean scores average: 78.1
Mixed batch summary: {'count_valid': 3, 'count_invalid': 4, 'average': 80.17, 'min': 70.0, 'max': 90.5, 'errors': [...]}
```

---

## Practical Exercise 2: Event Registration Summary

**File to edit:** `curriculum/session-01/starter/registration_summary.py`

### Requirements
1. `normalise_track(raw_track)`:
   - Return `"Unspecified"` for missing, non-string, or blank input.
   - Trim spaces, collapse internal spaces (`" ".join(s.split())`), lowercase for lookup in `TRACK_MAP`.
   - Return canonical name if mapped, otherwise `cleaned.title()`.
2. `build_registration_summary(records)`:
   - Require a non-empty string `"participant_id"`; otherwise count under `invalid_records`.
   - Deduplicate by lowercased, trimmed `"participant_id"` (keep the first valid occurrence).
   - Sort `"tracks"` alphabetically.
3. `render_report(summary)`:
   - Format a clear, readable multi-line summary.

### Expected Output Shape
```text
Python in Practice 2027 — Registration Summary
----------------------------------------------
Total records received : 9
Unique valid records   : 6
Duplicates removed     : 1
Invalid records        : 2

Registrations by Track:
  AI & Machine Learning     2
  Backend & APIs            1
  Data Viz                  1
  Python Fundamentals       1
  Unspecified               1
```

---

## Extension Challenge: Time Complexity

Open and run `curriculum/session-01/solutions/performance_comparison.py`.
```bash
python curriculum/session-01/solutions/performance_comparison.py
```
**Questions to reflect on:**
1. When input size `n` increases by 3× (from 2,000 to 6,000), roughly how much slower does `find_duplicates_list` get?
2. Why does `find_duplicates_set` stay fast even as `n` grows?
3. When would you still choose a `list` over a `set`?

---

## Self-Check Assessment

- [ ] Can I explain why bare `except:` hides real bugs?
- [ ] Did I remember to reject `True` and `False` as numeric scores?
- [ ] Do all Session 1 tests pass when I run `pytest curriculum/session-01/tests`?
- [ ] Can I describe one refactoring step I performed today?
