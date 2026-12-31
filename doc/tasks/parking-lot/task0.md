# Task 0 – Project setup

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** – (tooling only) · **Stack:** [tech-stack](../../tech-stack.md)
**Depends on:** –

## Goal
Empty, working Python project where every tool from `doc/tech-stack.md` runs green, so Task 1 can start with its first failing test.

## Steps
1. `uv init --package --python 3.14 --name parking-lot` (creates `pyproject.toml`, `.python-version`, `src/parking_lot/__init__.py`, git repo)
2. `uv sync` → `.venv/` with Python 3.14
3. `uv add --dev pytest pytest-cov ruff mypy` → `uv.lock`
4. Create `tests/unit/` and `tests/acceptance/`
5. Tool config in `pyproject.toml` (pytest, coverage `fail_under = 95`, ruff line length 100 / py314 / rules `E F I B UP SIM`, mypy strict)
6. `.gitignore` for venv, caches, coverage output
7. Smoke test `tests/test_smoke.py` (package imports) – pytest exits 5 with no tests; remove once Task 1 has real tests

## Verification
- [x] `uv run python --version` → 3.14.x
- [x] `uv run pytest` → green
- [x] `uv run pytest --cov=parking_lot` → green, coverage ≥ 95%
- [x] `uv run ruff check .` and `uv run ruff format --check .` → clean
- [x] `uv run mypy src tests` → clean

## Done when
All verification items pass; no domain code yet.
