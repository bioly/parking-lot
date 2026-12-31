# Parking Lot

An in-memory parking lot domain model in Python, built **spec-first** and with **strict TDD** (red → green → refactor).

The lot has 100 numbered spots: 20 covered spots that cost more, and 80 open spots. Drivers choose a spot type. If that zone is full they are offered the other type. They pay per started hour, and each 24 hours is capped at a daily maximum.

| Spot type | Spots | Hourly rate | Daily cap |
|---|---|---|---|
| Covered | 20 | 8 | 64 |
| Open | 80 | 5 | 40 |

Only cars are accepted, and a plate already inside can't enter again. The full business rules, with examples and counter-examples, are in the [spec](doc/specs/parking-lot.md).

## Status

Work in progress: see [progress](doc/tasks/parking-lot/progress.md).

## Getting started

Requires [uv](https://docs.astral.sh/uv/). uv installs Python 3.14 if you don't have it.

```bash
uv sync           # create .venv and install dev tools
uv run pytest     # run the tests
```

## Development commands

| Purpose | Command |
|---|---|
| Tests | `uv run pytest` |
| Coverage (≥ 95% required) | `uv run pytest --cov=parking_lot` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` |
| Type-check (strict) | `uv run mypy src tests` |

## How this project is built

1. **Spec:** business rules are captured with Example Mapping in [`doc/specs/`](doc/specs/).
2. **Tasks:** each spec is split into small, ordered tasks with test checklists in [`doc/tasks/<feature>/`](doc/tasks/parking-lot/).
3. **TDD:** each task is built one failing test at a time, then the least code to make it pass.

Stack and conventions: [`doc/tech-stack.md`](doc/tech-stack.md).

## Project structure

```
src/parking_lot/    domain code
tests/unit/         unit tests per domain concept
tests/acceptance/   end-to-end tests mapped to spec examples
doc/                spec, tasks, progress, tech stack
```
