---
marp: true
theme: default
paginate: true
header: "Python in Practice 2027 · GDG on Campus Zetech"
footer: "Session 3: Python Meets AI (1:15 – 2:45 PM EAT)"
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

# Python Meets AI
## Building Intelligent Applications

**Session 3 · 1:15 PM – 2:45 PM EAT (90 min)**  
Python in Practice 2027 · GDG on Campus Zetech

---

## Python's Role in the AI Ecosystem

- **Data preparation & cleaning:** `pandas`, `polars`, standard library
- **Classical ML:** `scikit-learn` (classification, regression, evaluation)
- **Deep learning:** `PyTorch`, `TensorFlow`, `JAX`
- **AI application engineering:** `FastAPI`, `Pydantic`, `httpx`, provider adapters

> Most production teams focus on **integrating models reliably**, not training foundation models from scratch.

---

## Training vs. Inference

| Aspect | Model Training | Model Inference |
|---|---|---|
| Goal | Learn weights from data | Generate predictions from input |
| Cost / Hardware | High (GPUs, large datasets) | Low–moderate (API or small CPU/GPU) |
| Frequency | Periodic / offline | Every user request |
| Primary Skill | ML research & data pipelines | Clean Python engineering & validation |

Today we focus on **safe, testable inference integration**.

---

## Provider-Neutral Adapter Architecture

```text
  User Input
      │
      ▼
  prepare_message()          ← Clean, validate length, reject empty
      │
      ▼
  TriageModelAdapter         ← Protocol interface
   ├─ DeterministicMock      ← Free, offline, reproducible (today!)
   └─ ExternalHttpAdapter    ← Optional env-configured API
      │
      ▼
  RawModelOutput (Pydantic)  ← Enforce allowed categories & [0, 1] confidence
      │
      ▼
  TriageResult + HITL Flag   ← Safe fallback if anything fails
```

---

## Never Hardcode Secrets

Use `.env.example` (committed) + `.env` (gitignored):
```bash
AI_PROVIDER=mock
AI_API_URL=
AI_API_KEY=
AI_MODEL=
AI_TIMEOUT_SECONDS=10
```

Read at runtime with `os.getenv("AI_API_KEY")`.  
**Rule:** If a secret ever hits a public Git commit, treat it as compromised and rotate it immediately.

---

## Treat Model Outputs as Untrusted Data

Models can return:
- **Unknown/hallucinated labels** (`"magic_billing_department"`)
- **Out-of-range confidence** (`1.5` or `-0.2`)
- **Malformed JSON** or empty bodies
- **Timeouts / HTTP 5xx** errors

Solution: validate with Pydantic + wrap calls with `try/except` + route failures to `needs_human_review`.

---

## Safe Fallback Example

```python
try:
    validated = RawModelOutput.model_validate(raw_output)
except ValidationError as exc:
    return _safe_fallback(
        provider=adapter.name,
        reason="Model returned malformed or unrecognised category output.",
        warning=f"invalid_model_output: {exc.error_count()} validation error(s)",
    )
```

Graceful degradation beats a `500 Internal Server Error` or a silent bad guess.

---

## Responsible AI Essentials

1. **Hallucinations** — constrain outputs to strict schemas; verify high-stakes claims.
2. **Bias & Fairness** — test across diverse phrasings, typos, and dialects.
3. **Prompt Injection** — treat user text as untrusted data; never store secrets in prompts.
4. **Data Privacy** — minimise personal data sent to external APIs.
5. **Human-in-the-Loop (HITL)** — flag uncertain or sensitive cases for human review.

---

## Hands-On Exercise (22 Minutes)

Inside `curriculum/session-03/starter/`:
1. Complete `DeterministicMockAdapter.classify()` in `adapters.py`.
2. Complete `prepare_message()` & `triage_message()` in `triage.py`.
3. Test edge cases: empty text, ambiguous tie, timeout, unknown label, low confidence.
4. Run `pytest -c curriculum/session-03/pytest.ini curriculum/session-03/tests`.

---

## Key Takeaways

1. Isolate AI vendors behind a clean **Python adapter interface**.
2. Use a **deterministic mock** so tests are fast, free, and repeatable.
3. Validate **inputs AND model outputs** strictly.
4. Always design a **safe fallback** and **human-in-the-loop** path.
5. Never commit API keys or share unnecessary participant data.

**Next up:** 15-minute Refreshment Break → Session 4 (The Python Build Challenge)!
