# Participant Preparation & Installation Guide

Please complete this lightweight setup **before** arriving on Friday, June 18, 2027 so our morning check-in stays smooth and we start coding promptly at 9:15 AM EAT.

> **Hardware Friendly:** You do **not** need a high-end laptop, GPU, or paid AI subscription. Every core exercise runs smoothly on a standard laptop with Python 3.11+, 4–8 GB RAM, and a text editor.

## Quick Setup Checklist

- [ ] Install **Python 3.11 or newer**
- [ ] Install **Git**
- [ ] Install **Visual Studio Code** (or any lightweight Python editor)
- [ ] Clone this repository
- [ ] Create and activate a virtual environment (`.venv`)
- [ ] Install packages from `curriculum/requirements.txt`
- [ ] Run one test command and verify `pytest` passes

## OS-Specific Guides

- [Windows Installation Guide](../resources/installation/windows.md)
- [macOS Installation Guide](../resources/installation/macos.md)
- [Linux Installation Guide](../resources/installation/linux.md)
- [Lightweight / Low-Spec Laptop Setup](../resources/installation/lightweight-setup.md)
- [Troubleshooting Common Issues](../resources/troubleshooting/common-issues.md)

## Universal Verification Steps

```bash
# 1. Confirm Python & Git versions
python --version   # Python 3.11+ (Windows fallback: py -3.11 --version)
git --version

# 2. Clone the repository
git clone <REPOSITORY_URL>
cd python-in-practice-2027

# 3. Create & activate a virtual environment
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Windows CMD:        .venv\Scripts\activate.bat
# macOS / Linux:      source .venv/bin/activate

# 4. Install workshop dependencies
pip install -r curriculum/requirements.txt

# 5. Run Session 1 tests
pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests

# 6. Run Session 2 FastAPI server locally
cd curriculum/session-02/solutions
uvicorn main:app --reload
# Open http://127.0.0.1:8000/docs in your browser
```

## Submitting Code Changes with Git (Team Challenge)

```bash
git status
git checkout -b my-team-feature
git add app/ tests/ README.md
git commit -m "Add resource search filter and test"
```

*Never run `git add .env` or commit `.venv/`!* Both are already excluded in `.gitignore`.
