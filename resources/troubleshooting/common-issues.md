# Troubleshooting Common Workshop Issues

| Problem | Cause | Solution |
|---|---|---|
| `'python' is not recognized` (Windows) | Python not added to `PATH` | Run `py --version` or reinstall Python with **"Add python.exe to PATH"** checked. |
| `Activate.ps1 cannot be loaded` (PowerShell) | Restricted script execution policy | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or switch to Command Prompt and run `.venv\Scripts\activate.bat`. |
| `ensurepip is not available` (Ubuntu/Debian) | Missing `python3-venv` package | Run `sudo apt install python3-venv` and recreate `.venv`. |
| `ModuleNotFoundError: No module named 'fastapi'` | `.venv` is not active or packages not installed | Activate `.venv` first (look for `(.venv)` in your prompt) and run `pip install -r curriculum/requirements.txt`. |
| `Router.__init__() got an unexpected keyword argument 'on_startup'` | Outdated FastAPI paired with newer Starlette | Upgrade inside `.venv` using the verified pins in `curriculum/requirements.txt` (`fastapi==0.170.2`, `starlette==1.11.2`). |
| `ModuleNotFoundError: No module named 'solutions'` | Running `pytest` without the session's `-c` config | Use `pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests` (and similarly for sessions 2–4). |
| `Address already in use` on port `8000` | Another `uvicorn` server is still running | Press `Ctrl+C` in the other terminal or run `uvicorn main:app --reload --port 8001`. |
| `422 Unprocessable Entity` from FastAPI | Invalid JSON request field | Read the `"detail"` array in the response; it names the exact field and validation rule violated. |
| `git push` asks for password and fails | GitHub requires Personal Access Token or SSH key | Authenticate via `gh auth login` (GitHub CLI) or configure an SSH key. |
| Browser shows `This site can't be reached` at `127.0.0.1:8000` | `uvicorn` server is not running | Keep the terminal running `uvicorn main:app --reload` open while testing `/docs`. |
