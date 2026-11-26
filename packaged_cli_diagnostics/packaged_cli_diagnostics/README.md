# Packaged CLI Diagnostics Tool

A small installable Python command-line application that checks:
- Python version (requires Python 3.9 or newer)
- Free disk space for a selected directory/drive
- Required environment variables
- Developer commands (`git`, `python`, and `pip` by default)

It prints a readable report or structured JSON and returns a useful process exit code.

## 1. Create and activate a virtual environment

### Windows (PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install the package

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
```

## 3. Run the tool

```bash
machine-diagnostics
machine-diagnostics --json
machine-diagnostics --path .
machine-diagnostics --require-env PATH --require-env HOME
machine-diagnostics --tool git --tool python --tool pip
```

If the shell says the command is not found, activate `.venv` again or run:
```bash
python -m machine_diagnostics.cli
```

## 4. Run unit tests

```bash
python -m pytest -v
```

## Exit codes
- `0`: all checks passed or only warnings were reported
- `1`: one or more checks failed

## JSON output
The JSON report contains a `summary` object and a list of individual `checks`.
Each check includes `name`, `status`, and `details`.

## Project structure

```text
packaged_cli_diagnostics/
├── pyproject.toml
├── README.md
├── src/
│   └── machine_diagnostics/
│       ├── __init__.py
│       └── cli.py
│       └── diagnostics.py
└── tests/
    └── test_diagnostics.py
```
