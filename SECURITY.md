# Security Policy

## Scope

This repository contains public educational materials, runnable Python exercises, event documentation, and the static website source for **Python in Practice 2027**, organised by **GDG on Campus Zetech**.

## Handling Secrets and API Keys

- **Never commit API keys, tokens, passwords, or `.env` files** to this repository.
- Session 3 uses a provider-neutral adapter with a deterministic local mock implementation so participants can complete all exercises without external API keys.
- Use `.env.example` strictly as a template with empty or placeholder values.
- Do not commit real participant registration data, personal email addresses, phone numbers, or attendance sheets.

## Reporting a Vulnerability

If you discover a security issue in any code example, dependency configuration, or the event website:

1. Do **not** open a public issue containing exploit details or exposed secrets.
2. Contact the organisers privately at: [gdgzetech@zetech.ac.ke](mailto:gdgzetech@zetech.ac.ke)
3. Include a concise description of the issue, the affected file path, and steps to reproduce.

## Educational Code Disclaimer

Code examples in `curriculum/`—especially the Session 2 FastAPI application and the Session 3 AI triage service—are intentionally scoped for in-person workshop instruction. They use in-memory data storage and deterministic mock adapters for accessibility. They are **not** hardened production deployments. Each session guide explicitly documents the authentication, persistence, rate limiting, logging, and security measures required before production use.

## Supported Versions

All curriculum materials target **Python 3.11 or newer** with pinned workshop dependencies listed in `curriculum/requirements.txt`.
