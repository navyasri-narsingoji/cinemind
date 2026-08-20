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

## Why hashability implies immutability

Hash-based collections such as sets and dictionaries use an object's hash value to store and locate it efficiently. If an object's data changes after it has been added to one of these collections, its hash value may also change, making the object difficult or impossible to find correctly. For this reason, hashable objects should be immutable. In this project, the dataclasses are defined with `frozen=True`, and mutable fields such as `list` were replaced with immutable types like `tuple` so that Python can safely generate a `__hash__()` method.

Hashable objects should not change after they are created. Sets and dictionaries use an object's hash value to store it. If the object's data changes, its hash may change, causing lookup problems. Using `frozen=True` makes the dataclass immutable, which allows Python to safely generate a `__hash__()` method.

Why did you change list to tuple?

A list is mutable.
A tuple is immutable.
Since Movie should be immutable, genres was changed from list[Genre] to tuple[Genre, ...].

## Slotted dataclasses

Slotted dataclasses generally used less memory than unslotted dataclasses in my test. This is because slots=True removes the per-instance __dict__, reducing memory overhead. The difference becomes more noticeable when creating many objects. The trade-off is that slotted objects cannot have new attributes added dynamically. Slotted dataclasses are a good choice when creating many fixed-structure objects.
