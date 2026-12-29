# Session 3: Python Meets AI — Building Intelligent Applications

- **Time:** 1:15 PM – 2:45 PM EAT (90 minutes hands-on)
- **API Keys Required:** **None** (deterministic local mock adapter included)
- **Prerequisites:** Basic Python functions, dicts, and Pydantic validation from Session 2
- **Source & Tests:** `curriculum/session-03/`

## Learning Objectives

1. Map Python's AI/ML ecosystem (`pandas`, `scikit-learn`, `PyTorch`, app integration libraries).
2. Distinguish **model training** from **model inference**.
3. Decouple application logic from vendors via a **provider-neutral `Protocol` adapter**.
4. Validate user inputs and model outputs strictly against allowed schemas.
5. Handle timeouts, malformed responses, unknown categories, and low confidence safely.
6. Apply responsible AI fundamentals: privacy, hallucinations, bias, prompt-injection awareness, and human-in-the-loop review.

## Detailed Lesson Plan (90 Minutes)

| Time | Minutes | Topic | Activity |
|---|---:|---|---|
| 13:15 – 13:25 | 10 | AI Ecosystem & Inference vs. Training | Where Python fits across data prep, ML, and app layers. |
| 13:25 – 13:35 | 10 | Provider-Neutral Adapter Pattern | Walkthrough `prepare_message → Adapter → Pydantic → Fallback`. |
| 13:35 – 13:55 | 20 | Live Demo: Support-Message Triage | Run `solutions/cli.py` on clear, ambiguous, and adversarial prompts. |
| 13:55 – 14:05 | 10 | Testing AI Failure Modes | `BrokenAdapter`, `UnknownCategoryAdapter`, `LowConfidenceAdapter`. |
| 14:05 – 14:27 | 22 | Practical Exercise | Complete `starter/adapters.py` and `starter/triage.py`. |
| 14:27 – 14:39 | 12 | Responsible AI & Real APIs | `.env.example`, `ExternalHttpModelAdapter`, privacy, bias, HITL. |
| 14:39 – 14:45 | 6 | Debrief & Refreshment Break | Check-in questions and transition to Session 4. |

## Core Concept: Structured Safe Validation

Categories supported:
- `python_setup` (*Python setup*)
- `backend_development` (*Backend development*)
- `event_information` (*Event information*)
- `ai_ml` (*AI/ML*)
- `needs_human_review` (*Needs human review*)

Any timeout, malformed JSON, unrecognised label, suspected instruction-override phrase, or confidence `< 0.65` safely routes to `needs_human_review` with explicit warnings.

## Expected CLI Output

```bash
python curriculum/session-03/solutions/cli.py "My FastAPI endpoint returns 422 JSON errors"
```
```json
{
  "category": "backend_development",
  "category_label": "Backend development",
  "confidence": 0.95,
  "reason": "Matched domain terms: fastapi, json, endpoint, 422.",
  "needs_human_review": false,
  "provider": "deterministic-mock",
  "fallback_used": false,
  "warnings": []
}
```

## Extension Challenge

- Inspect `ExternalHttpModelAdapter` in `solutions/adapters.py` and `.env.example` to see how a real HTTPS model endpoint is swapped in **without** modifying `triage_message()` or hardcoding secrets.
- Evaluate robustness on typo-heavy or local-dialect messages and discuss bias, hallucinations, prompt injection, and data minimisation.

## Assessment Questions

1. Why isolate external AI APIs behind a Python `Protocol` adapter?
2. What should happen when a model returns a category outside your allowed enum?
3. Why is human-in-the-loop (HITL) design important for automated triage?

## Further Reading

- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Google People + AI Guidebook](https://pair.withgoogle.com/guidebook/)
