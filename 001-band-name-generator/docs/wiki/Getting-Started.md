**English**

# Getting Started

## Requirements

- Python 3.13 or newer
- No runtime dependencies (the tests use Python's built-in `unittest`)

## Setup

Create a local virtual environment named `.venv` in the project root and
activate it.

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Then install the project in editable mode:

```bash
python -m pip install -e .
```

## Run

```bash
python -m band_name_generator
```

Or use the installed command:

```bash
band-name-generator
```

## Test

```bash
python -m unittest discover -s tests
```

Back to [Home](Home).
