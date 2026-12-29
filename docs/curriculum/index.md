# Technical Curriculum Overview — Python in Practice 2027

Python in Practice 2027 delivers **6 hours (360 minutes) of structured, hands-on Python instruction** across four 90-minute technical sessions. Every core exercise runs locally on standard student laptops using **Python 3.11+**, free open-source libraries, and zero paid API keys.

## Session Matrix

| Session | Time (EAT) | Duration | Core Skills | Runnable Code |
|---|---|---:|---|---|
| [Session 1: Python Under the Hood](session-01-python-under-the-hood.md) | 9:15 – 10:45 AM | 90 min | Data structures, modular refactoring, type hints, exceptions, debugging, `pytest`, `venv`, Big-O | `curriculum/session-01/` |
| [Session 2: From Code to Production — APIs](session-02-python-apis.md) | 11:00 AM – 12:30 PM | 90 min | HTTP, REST, JSON, FastAPI, Pydantic validation, OpenAPI docs, `TestClient`, production readiness | `curriculum/session-02/` |
| [Session 3: Python Meets AI](session-03-python-ai.md) | 1:15 – 2:45 PM | 90 min | AI ecosystem, inference vs. training, provider-neutral adapters, strict validation, fallbacks, responsible AI | `curriculum/session-03/` |
| [Session 4: The Python Build Challenge](session-04-build-challenge.md) | 3:00 – 4:30 PM | 90 min | Scoping, collaborative coding, testing, README documentation, demos, and peer reflection | `curriculum/session-04/` |
| **Total Hands-On Instruction** | | **6 hours (360 min)** | | |

> Registration, opening remarks, the 15-minute ecosystem lightning talk, coffee/refreshment breaks, lunch, the 25-minute Developer Spotlight panel, and closing remarks are **not** counted toward the 6 instructional hours.

## Shared Environment & Verified Dependencies

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Windows CMD:        .venv\Scripts\activate.bat
# macOS / Linux:      source .venv/bin/activate
pip install -r curriculum/requirements.txt
```

Pinned, verified core libraries: `fastapi==0.170.2`, `starlette==1.11.2`, `pydantic==2.14.4`, `uvicorn==0.58.0`, `pytest==9.2.0`, `httpx==0.29.0`.

## Downloadable PDFs

- Detailed Curriculum PDF: `deliverables/curriculum/python-in-practice-2027-detailed-curriculum.pdf`
- Combined Participant Workbook PDF: `deliverables/workbooks/python-in-practice-2027-participant-workbook.pdf`
- Facilitator Guide PDF: `deliverables/workbooks/python-in-practice-2027-facilitator-guide.pdf`
- Session Slide Decks (PDF): `deliverables/slides/session-01-slides.pdf` through `session-04-slides.pdf`
