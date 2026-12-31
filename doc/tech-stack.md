# Tech Stack

## Language & runtime
- **Python 3.14** (local: 3.14.11)
- Virtual environment in `.venv/` (managed by uv, not committed)

## Dependency management
- **uv** – project defined in `pyproject.toml`, lockfile `uv.lock` committed
- Add runtime dependency: `uv add <pkg>`
- Add dev dependency: `uv add --dev <pkg>`
- Sync environment: `uv sync`

## Testing
- **pytest** (+ `pytest-cov` for coverage)
- Layout:
  - `tests/unit/` – one test module per domain concept (lot, entry, pricing, exit…)
  - `tests/acceptance/` – spec-level tests (Task 9), one test per spec example
- Naming: files `test_<topic>.py`, functions `test_<behaviour_in_plain_words>`
  (e.g. `test_driver_declining_offer_is_not_let_in`)
- Table-based spec rules → `@pytest.mark.parametrize`, one row per table row
- TDD flow: write failing test → confirm **red** → minimal code → confirm **green** → refactor

## Commands
| Purpose | Command |
|---|---|
| Run all tests | `uv run pytest` |
| Run one file | `uv run pytest tests/unit/test_pricing.py` |
| Run one test | `uv run pytest -k <name>` |
| Coverage | `uv run pytest --cov=parking_lot --cov-report=term-missing` |
| Lint | `uv run ruff check .` |
| Lint + autofix | `uv run ruff check --fix .` |
| Format | `uv run ruff format .` |
| Type-check | `uv run mypy src tests` |

## Code quality
- **ruff** – linting and formatting (line length 100)
- **mypy** – `strict = true`
- Coverage target: **≥ 95%** of `src/`
- "Green" means: tests pass **and** ruff + mypy are clean

## Project structure
```
src/parking_lot/      # domain code (package: parking_lot)
tests/unit/
tests/acceptance/
doc/
  tech-stack.md
  specs/<feature>.md
  tasks/<feature>/task<N>.md
pyproject.toml
uv.lock
```

## Conventions
- Pure domain model – standard library only, no frameworks
- Type hints everywhere; prefer `@dataclass(frozen=True)` for value objects and `Enum` for fixed sets (spot type, vehicle type)
- **Business outcomes are return values, not exceptions** (e.g. refused, lot full, alternative offered); exceptions only for programming errors
- **Money:** `int` in whole currency units (all spec rates are whole numbers)
- **Time:** `datetime` / `timedelta`; current time comes from an injected clock so tests control it – never call `datetime.now()` in domain code
- Names follow the spec's business language (covered / open spot, visit, fee, daily cap)

## Constraints
- No UI, no database, no network – in-memory domain only for now
- No runtime dependencies unless a task justifies one
