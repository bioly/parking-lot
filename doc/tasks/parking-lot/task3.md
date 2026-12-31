# Task 3 – Entry with chosen type (happy path)

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must let the driver choose spot type and assign a specific free spot (table rows 1, 2, 5)
**Depends on:** Task 1, Task 2

## Goal
A car enters with a plate and a chosen type, gets a specific free spot of that type, and its entry time is recorded.

## Tests (red → green)
- [ ] Wants open, open free → assigned a numbered open spot.
- [ ] Wants covered, covered free → assigned a numbered covered spot.
- [ ] Lot full → refused, nothing changes.
- [ ] The assigned spot is no longer free.

## Done when
A parked visit records plate, spot number, spot type and entry time.

## Notes
- Tests assert spot **type and uniqueness**, not a specific number (assignment order is not in the spec).
- Introduce a test-controllable clock here – later fee tests depend on it.
