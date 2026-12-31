# Parking Lot

In-memory parking lot domain model, built spec-first with strict TDD.

## Tech stack
@doc/tech-stack.md

## Documentation layout
- `doc/specs/<feature>.md` – business rules, examples, counter-examples (Example Mapping). Source of truth for behaviour.
- `doc/tasks/<feature>/task<N>.md` – ordered implementation tasks for that spec, each with a test checklist.
- `doc/tech-stack.md` – language, tooling, commands, conventions.

## Workflow
1. New feature → write spec in `doc/specs/` → user approval.
2. Break spec into tasks in `doc/tasks/<feature>/` → user approval.
3. Implement one task at a time, in order, respecting "Depends on".
4. Never implement behaviour that isn't in the spec. If something is unclear or missing, stop and ask – then update the spec before coding.

## TDD rules (red → green → refactor)
- Write **one** failing test from the task checklist; run it and confirm it fails **for the expected reason** (red).
- Write the **minimal** code to make it pass; run the full suite (green).
- Refactor only while green; run tests, ruff and mypy after refactoring.
- No production code without a failing test requiring it.
- Tests use the spec's business language; one test per spec example / table row.
- After a test is green, tick its checkbox in the task file.
- A task is done when all checkboxes are ticked and the "Done when" criteria are met – then stop and report before starting the next task.

## Collaboration
- Show drafts (specs, tasks, plans, config) in chat for review before creating or changing files under `doc/` or root config.
- Don't change an approved spec without asking.
