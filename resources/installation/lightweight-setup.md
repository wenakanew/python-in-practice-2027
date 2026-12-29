# Lightweight Setup Guide (Low-Spec Laptops & Limited Bandwidth)

Python in Practice 2027 is intentionally designed so you **do not** need an expensive laptop or heavy IDE:

- **Minimum recommended specs:** Dual-core CPU, 4 GB RAM, 500 MB free disk space.
- **No GPU, Docker, or local LLMs required:** Session 3 uses a tiny pure-Python deterministic mock adapter.
- **Skip VS Code extensions you don't need:** Only the Python extension (or even plain `notepad++` / `nano` / `vim` / IDLE) is required.
- **Save bandwidth at the venue:** Download the repository and run `pip install -r curriculum/requirements.txt` while on stable Wi-Fi **before** Friday, June 18, 2027.
- **Skip PDF/website tooling if attending as a learner:** You do **not** need Node.js or `website/` installed to complete Sessions 1–4. You only need:
  ```bash
  pip install "fastapi>=0.115,<1.0" "uvicorn>=0.30" "pydantic>=2.7,<3.0" "pytest>=8.0" "httpx>=0.27"
  ```
- **No laptop on event day?** Pair-program with a teammate during exercises and notify organisers ahead of time so we can explore temporary shared-device options if available.
