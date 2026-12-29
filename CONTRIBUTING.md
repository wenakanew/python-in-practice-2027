# Contributing to Python in Practice 2027

Thank you for your interest in improving the **Python in Practice 2027** public learning repository, organised by **GDG on Campus Zetech**.

All community contributions are governed by our [Code of Conduct](CODE_OF_CONDUCT.md).

## How You Can Contribute

- **Fix typos or clarify explanations** in `docs/`, `curriculum/`, or `resources/`.
- **Improve exercises, hints, or edge-case tests** inside `curriculum/session-01` through `curriculum/session-04`.
- **Add troubleshooting tips** for Windows, macOS, or Linux in `resources/troubleshooting/`.
- **Report broken links or setup issues** using the GitHub Issue templates.
- **Suggest further reading** from authoritative, free, and accessible sources.

## Contribution Rules

1. **Preserve factual accuracy**: Do not add unconfirmed speakers, mentors, sponsors, or institutional endorsements.
2. **Never commit secrets or participant data**: No real emails, tokens, API keys, or `.env` files.
3. **Keep exercises beginner-accessible**: All core exercises must run locally on standard student laptops without paid APIs or external cloud accounts.
4. **Maintain test coverage**: Every change to solution code under `curriculum/` must pass `pytest`.
5. **Match repository style**: Use Python 3.11+ type hints, clear docstrings, and PEP 8 conventions.

## Local Verification Steps

Before opening a pull request, run:

```bash
# 1. Run all curriculum automated tests
pytest

# 2. Validate repository structure, schedule hours, budget math, and secret checks
python scripts/validate-curriculum.py

# 3. Validate internal Markdown links
python scripts/validate-links.py

# 4. Regenerate PDFs if you edited curriculum, agenda, or sponsorship sources
python scripts/build-pdfs.py
```

## Pull Request Checklist

- [ ] Code examples execute cleanly on Python 3.11+
- [ ] `pytest` passes with no failures
- [ ] `python scripts/validate-curriculum.py` passes
- [ ] `python scripts/validate-links.py` passes
- [ ] Documentation remains accurate about confirmed vs. prospective details
- [ ] No secrets, `.env` files, or fabricated contact details added

## Licensing

By contributing to this repository, you agree that your contributions will be licensed under the [MIT License](LICENSE).
