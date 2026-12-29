---
marp: true
theme: default
paginate: true
header: "Python in Practice 2027 · GDG on Campus Zetech"
footer: "Session 1: Python Under the Hood (9:15 – 10:45 AM EAT)"
style: |
  section {
    background-color: #0b1220;
    color: #f1f5f9;
    font-family: 'Segoe UI', system-ui, sans-serif;
  }
  h1, h2 { color: #38bdf8; }
  code { background: #1e293b; color: #5eead4; padding: 0.1em 0.3em; border-radius: 4px; }
  pre { background: #0f172a; border: 1px solid #334155; border-radius: 8px; }
  strong { color: #2dd4bf; }
---

# Python Under the Hood
## Live Coding & Modern Development

**Session 1 · 9:15 AM – 10:45 AM EAT (90 min)**  
Python in Practice 2027 · GDG on Campus Zetech

---

## Session Roadmap

1. **Beyond Syntax** — what makes Python maintainable?
2. **Data Structures** — `list`, `dict`, `set`, `Counter`, comprehensions
3. **Live Refactoring** — turning fragile code into clean modules
4. **Errors & Debugging** — explicit exceptions & reading tracebacks
5. **Automated Testing** — verifying edge cases with `pytest`
6. **Environments** — `venv` & pinned dependencies
7. **Hands-On Lab** — Score Processor & Registration Summary

---

## Why Clean Python Matters

Code is written once, **read ten times**, and modified under deadlines.

Compare these goals:
- **Works on my laptop once** → brittle, untested script
- **Ready for teammates** → clear names, small functions, type hints, tests

Everything you build in Sessions 2, 3, and 4 relies on this foundation.

---

## Picking the Right Data Structure

| Structure | Strength | Workshop Use Case |
|---|---|---|
| `list` | Ordered, allows duplicates | Raw participant scores |
| `dict` | Key → value lookup (`O(1)` avg) | Track alias mapping |
| `set` | Unique items (`O(1)` avg lookup) | Deduplicating IDs |
| `Counter` | Counting frequencies cleanly | Registrations per track |

**Rule of thumb:** Pick the data structure first — the code simplifies automatically.

---

## Comprehensions: Clear vs. Clever

Good (easy to scan in 2 seconds):
```python
valid_tracks = [t.strip().lower() for t in raw_tracks if t]
```

Too clever (hard to debug under pressure):
```python
res = {k: [x for x in v if x and x.strip()] for k, v in d.items() if k in s}
```

> Readability beats one-liner compactness every time.

---

## Spot the Code Smells

```python
def proc(d):
    r = {}
    for x in d:
        try:
            t = x["track"].strip().lower()
            r[t] = r.get(t, 0) + 1
        except:
            pass
    print(r)
```

What breaks silently here?
- Cryptic names (`proc`, `d`, `r`, `x`, `t`)
- Bare `except:` hides **all** errors (even bugs!)
- Mixes parsing, counting, and `print()` side effects
- No type hints or return value for testing

---

## Refactored Architecture

```python
@dataclass(frozen=True)
class ProcessingSummary:
    total_records: int
    valid_records: int
    skipped_records: int
    counts_by_track: dict[str, int]

def normalise_track(raw_track: Any) -> str:
    if not isinstance(raw_track, str):
        raise ValueError(f"Expected str, got {type(raw_track).__name__}")
    cleaned = " ".join(raw_track.strip().lower().split())
    if not cleaned:
        raise ValueError("Track cannot be empty.")
    return TRACK_ALIASES.get(cleaned, "other")
```

Small, pure functions are **easy to reason about and test**.

---

## Classic Python Edge Case: `bool` vs `int`

```python
>>> isinstance(True, int)
True
>>> True + 1
2
```

In Python, `bool` is a **subclass of `int`**.

Always check booleans **first**:
```python
if isinstance(score, bool) or not isinstance(score, (int, float)):
    raise TypeError(f"Expected numeric score, got {type(score).__name__}")
```

---

## Automated Testing with `pytest`

```python
@pytest.mark.parametrize("bad_value", [True, False, "85", None])
def test_validate_score_rejects_invalid(bad_value: object) -> None:
    with pytest.raises(TypeError):
        validate_score(bad_value)
```

Run from the repository root:
```bash
pytest curriculum/session-01/tests
```

Fast feedback lets you refactor **without fear**.

---

## Virtual Environments & Reproducibility

```bash
# Create isolated environment
python -m venv .venv

# Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate (macOS / Linux)
source .venv/bin/activate

# Install pinned packages
pip install -r curriculum/requirements.txt
```

Commit `requirements.txt` — **never** commit `.venv/`.

---

## Hands-On Exercises (32 Minutes)

### Exercise 1 — Score Processor (17 min)
`curriculum/session-01/starter/score_processor.py`
- Validate range `[0, 100]`, reject `bool`, `str`, `None`, `NaN`, `inf`.
- Calculate rounded mean & batch error summary.

### Exercise 2 — Registration Summary (15 min)
`curriculum/session-01/starter/registration_summary.py`
- Normalise track aliases, remove duplicate IDs, render clean report.

---

## Extension Challenge: `O(n²)` vs. `O(n)`

Compare `find_duplicates_list` vs. `find_duplicates_set`:
```bash
python curriculum/session-01/solutions/performance_comparison.py
```

- List scan inside a loop: work grows **quadratically** with `n`.
- Set hash lookup inside a loop: work grows **linearly** with `n`.

Ask: *When does simplicity win over premature optimisation?*

---

## Key Takeaways

1. Choose `set` / `dict` / `Counter` deliberately.
2. Separate pure business logic from I/O (`print`, network, files).
3. Catch **specific** exceptions and validate inputs early.
4. Write `pytest` tests for edge cases (`""`, `None`, `bool`, `NaN`).
5. Isolate every project inside a virtual environment.

**Next up:** 15-minute Coffee & Networking Break → Session 2 (APIs with FastAPI)!
