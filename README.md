# Week 1 — Foundations

**Project:** Professional Python Agentic AI Repository
**Course:** Agentic AI Systems Engineering

**Focus:** Python project structure, Git/GitHub, testing, logging, configuration and clean code.

## Project structure

```
week01-foundations/
├── src/
│   └── agentic_app/
│       ├── __init__.py
│       ├── main.py            # entry point (command line)
│       ├── config.py          # settings from environment variables / .env
│       ├── tools/
│       │   ├── __init__.py
│       │   └── calculator.py  # deterministic calculator tool
│       └── services/
│           ├── __init__.py
│           └── processor.py   # turns "add 2 3" into a tool call, with logging
├── tests/
│   ├── __init__.py
│   └── test_calculator.py
├── data/
├── notebooks/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── pyproject.toml
```

## Setup

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

## Run the tests

```bash
pytest
```

## Run the application

```bash
cd src
python -m agentic_app.main add 2 3
python -m agentic_app.main divide 10 4
python -m agentic_app.main divide 1 0
```

Expected output: `5`, then `2.5`, then an error message (division by zero is handled safely).

## Configuration

Settings are read from environment variables or a local `.env` file (see `.env.example`):

| Variable | Default | Purpose |
|---|---|---|
| `APP_NAME` | Agentic AI Systems Engineering | Application name |
| `ENVIRONMENT` | development | Current environment |
| `LOG_LEVEL` | INFO | DEBUG, INFO, WARNING, ERROR or CRITICAL |

`.env` is listed in `.gitignore` and must never be committed.
