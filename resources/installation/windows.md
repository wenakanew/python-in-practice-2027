# Windows Setup Guide — Python in Practice 2027

## 1. Install Python 3.11+
1. Download the **Python 3.11+ 64-bit Windows Installer** from https://www.python.org/downloads/windows/.
2. **Important:** On the first installer screen, check **"Add python.exe to PATH"**.
3. Verify in PowerShell or Command Prompt:
   ```powershell
   py --version
   python --version
   ```

## 2. Install Git
1. Download **Git for Windows** from https://git-scm.com/download/win (defaults are fine).
2. Verify:
   ```powershell
   git --version
   ```

## 3. Install Visual Studio Code
1. Download from https://code.visualstudio.com/.
2. Install the official **Python** extension by Microsoft inside VS Code.

## 4. Clone & Set Up Your Virtual Environment
```powershell
git clone <REPOSITORY_URL>
cd python-in-practice-2027

py -m venv .venv
.\.venv\Scripts\Activate.ps1
# If PowerShell blocks activation, run ONCE:
# Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
# Or use Command Prompt: .venv\Scripts\activate.bat

python -m pip install --upgrade pip
pip install -r curriculum/requirements.txt
```

## 5. Verify Everything Works
```powershell
pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests
pytest -c curriculum/session-02/pytest.ini curriculum/session-02/tests
pytest -c curriculum/session-03/pytest.ini curriculum/session-03/tests
pytest -c curriculum/session-04/starter-project/pytest.ini curriculum/session-04/starter-project/tests
```
