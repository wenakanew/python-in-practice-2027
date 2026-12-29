"""Deliberately imperfect script for Session 1 live coding & refactoring.

Instructor note:
Walk participants through the code smells here BEFORE opening
`refactored_registrations.py`:
  1. Cryptic single-letter variable names (`d`, `r`, `x`, `t`).
  2. One monolithic function doing parsing, normalisation, filtering,
     and printing (no separation of concerns).
  3. No type hints or docstrings.
  4. Bare `except:` that silently swallows bugs.
  5. Fragile dict key access that drops records unpredictably.
  6. Hardcoded side effects (`print`) making automated testing hard.
"""


def proc(d):
    r = {}
    bad = 0
    for x in d:
        try:
            t = x["track"].strip().lower()
            if t == "backend" or t == "api" or t == "apis":
                t = "backend"
            elif t == "ai" or t == "ml" or t == "ai/ml":
                t = "ai-ml"
            elif t == "python" or t == "core python":
                t = "core-python"
            else:
                t = "other"
            if t in r:
                r[t] = r[t] + 1
            else:
                r[t] = 1
        except:
            bad = bad + 1
    print("results:", r)
    print("skipped:", bad)
    return r


SAMPLE_DATA = [
    {"name": "Amina", "track": "  Backend "},
    {"name": "Brian", "track": "AI/ML"},
    {"name": "Chidi", "track": "APIs"},
    {"name": "Damaris", "track": "Core Python"},
    {"name": "Elias"},  # missing track key
    {"name": "Fatima", "track": None},  # unexpected None
    {"name": "Grace", "track": "ai"},
    {"name": "Hassan", "track": "Game Dev"},
]

if __name__ == "__main__":
    proc(SAMPLE_DATA)
