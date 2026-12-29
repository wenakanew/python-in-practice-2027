# Curriculum Overview — Python in Practice 2027

This directory contains **all runnable code, starter exercises, complete solutions, automated tests, instructor guides, participant workbooks, and presentation slides** for the four 90-minute technical sessions (**6 hours total hands-on instruction**).

| Session | Time (EAT) | Duration | Topic | Folder |
|---|---|---:|---|---|
| **Session 1** | 9:15 AM – 10:45 AM | 90 min | Python Under the Hood — Live Coding & Modern Development | [`session-01/`](session-01/README.md) |
| **Session 2** | 11:00 AM – 12:30 PM | 90 min | From Code to Production — Building Real-World APIs | [`session-02/`](session-02/README.md) |
| **Session 3** | 1:15 PM – 2:45 PM | 90 min | Python Meets AI — Building Intelligent Applications | [`session-03/`](session-03/README.md) |
| **Session 4** | 3:00 PM – 4:30 PM | 90 min | The Python Build Challenge — From Idea to Working Prototype | [`session-04/`](session-04/README.md) |

## Setup Once for All Sessions

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Windows CMD:        .venv\Scripts\activate.bat
# macOS / Linux:      source .venv/bin/activate
pip install -r curriculum/requirements.txt
```

## Run All Automated Tests

Each session has its own `pytest.ini` so package imports (`solutions`, `demo`, `app`) never collide:

```bash
pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests
pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests
pytest -c curriculum/session-03/pytest.ini curriculum/session-03/tests
pytest -c curriculum/session-04/starter-project/pytest.ini curriculum/session-04/starter-project/tests
```
