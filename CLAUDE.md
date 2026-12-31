# Parking Lot

In-memory parking lot domain model, built spec-first with strict TDD.

## Tech stack
@doc/tech-stack.md

## Documentation layout
- `doc/specs/<feature>.md` – business rules, examples, counter-examples (Example Mapping). Source of truth for behaviour.
- `doc/tasks/<feature>/task<N>.md` – ordered implementation tasks for that spec, each with a test checklist.
- `doc/tasks/<feature>/progress.md` – task status per feature (see Progress tracking).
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

## Progress tracking
- Each feature has `doc/tasks/<feature>/progress.md` (task status, commit, carry-over notes).
- At the start of a session, read the progress file(s) to find where we left off; resume an
  in-progress task from the unticked checkboxes in its task file.
- After a task is done and committed, update its row (status + commit hash), mark the next
  task as next, and record any carry-over notes.

## Learning-oriented comments
The user is learning Python (background: C++, Java). In both `src/` and `tests/`:
- Add short inline comments explaining Python idioms that may be new to a C++/Java developer (e.g. dataclasses, comprehensions, `@property`, `is` vs `==`, naming conventions, pytest features), with a Java/C++ analogy where it helps.
- Explain each idiom where it first appears in a file; don't repeat it on every occurrence.
- Don't comment trivial code or restate what the code obviously does.

## Collaboration
- Show drafts (specs, tasks, plans, config) in chat for review before creating or changing files under `doc/` or root config.
- Don't change an approved spec without asking.
