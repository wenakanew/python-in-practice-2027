# Session 4 Participant Guide — Team Workflow & Demo Checklist

## Recommended Team Roles (5–8 People)

Rotate or pair up so beginners contribute actively rather than watching:

- **Problem & Product Lead:** Keeps scope tiny and realistic; writes problem statement and intended user.
- **Core Python Developers (2–3):** Pair-program the main feature inside `app/core.py` and `app/main.py` (or FastAPI routes).
- **Testing & Quality Lead (1–2):** Writes at least one `pytest` check covering normal input and one edge case; runs tests regularly.
- **Documentation & Demo Lead:** Keeps `README.md` accurate, notes known limitations, and runs the final walkthrough.

## How to Start Quickly

```bash
# Copy the starter project to a team folder
cp -r curriculum/session-04/starter-project my-team-project
cd my-team-project

# Run starter app and test immediately
python -m app.main --topic backend
pytest
```

On Windows PowerShell, use:
```powershell
Copy-Item -Recurse curriculum\session-04\starter-project my-team-project
```

## Golden Rule: Scope Small, Finish Cleanly

A **working 20-line CLI with 2 passing tests and a clear README** beats an unfinished 300-line web app that crashes during the demo!

## Pre-Demo Checklist (Complete by 4:10 PM)

- [ ] Does the app run with zero manual code edits?
- [ ] Does `pytest` pass?
- [ ] Does `README.md` list setup steps, known limitations, and future improvements?
- [ ] Have you confirmed **zero** secrets or real personal data are in the project?
- [ ] Does every teammate know what they contributed?
