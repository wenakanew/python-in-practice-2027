# macOS Setup Guide — Python in Practice 2027

## 1. Install Python 3.11+ & Git
Using Homebrew (recommended):
```bash
brew install python@3.12 git
python3 --version
git --version
```
Alternatively, download Python from https://www.python.org/downloads/macos/ and run `xcode-select --install` for Git.

## 2. Install Visual Studio Code
Download from https://code.visualstudio.com/ (drag to Applications) and install the official **Python** extension.

## 3. Clone & Set Up Your Virtual Environment
```bash
git clone <REPOSITORY_URL>
cd python-in-practice-2027

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r curriculum/requirements.txt
```

## 4. Verify Everything Works
```bash
pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests
cd curriculum/session-02/solutions && uvicorn main:app --reload
# Open http://127.0.0.1:8000/docs
```
