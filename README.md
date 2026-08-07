# CineMind

# CineMind

A Python project for learning professional project structure and development practices.

## Project Structure

```
cinemind/
│
├── src/
│   └── cinemind/
├── README.md
├── pyproject.toml
├── config.toml
└── .gitignore
```


## Installation

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install ruff mypy
```

## Run the Project

```bash
PYTHONPATH=src python -m cinemind
```

## Check Code Quality

Run Ruff:

```bash
ruff check .
```

Run MyPy:

```bash
mypy src
```