# Linux Setup Guide — Python in Practice 2027

## 1. Install Python 3.11+, `venv`, and Git
**Ubuntu / Debian:**
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
python3 --version
git --version
```

**Fedora:**
```bash
sudo dnf install -y python3 python3-pip git
```

## 2. Install Visual Studio Code (Optional)
Download the `.deb`/`.rpm` package from https://code.visualstudio.com/ or use any lightweight editor (`vim`, `nano`, `kate`, `gedit`).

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
