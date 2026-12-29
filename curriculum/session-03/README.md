# Session 3: Python Meets AI — Building Intelligent Applications

- **Time:** 1:15 PM – 2:45 PM EAT (90 minutes hands-on)
- **API Requirement:** **None** — uses a deterministic offline mock adapter behind a provider-neutral interface so every participant completes the workshop without paid accounts or API keys.
- **Prerequisites:** Basic Python functions, dicts, and Session 1–2 validation concepts

## Folder Contents

| Path | Purpose |
|---|---|
| `instructor-guide.md` | Detailed 90-minute teaching plan, live demo script, responsible AI discussion points |
| `participant-workbook.md` | Architecture walkthrough, exercises, expected outputs, edge cases, and extension challenge |
| `slides.md` | Projection-ready Marp presentation deck |
| `further-reading.md` | Curated free AI/ML engineering and responsible AI references |
| `.env.example` | Safe template showing optional environment variables (zero secrets) |
| `starter/` | Starter adapter, schema, triage service, and CLI |
| `solutions/` | Complete triage app with mock + optional HTTP adapter, strict Pydantic validation, fallbacks, and prompt-injection check |
| `tests/test_triage.py` | Automated `pytest` suite covering outages, hallucinations, low confidence, and injection risk |

## Quick Verification

```bash
python curriculum/session-03/solutions/cli.py "My FastAPI endpoint returns 422 JSON errors"
pytest -c curriculum/session-03/pytest.ini curriculum/session-03/tests
```
