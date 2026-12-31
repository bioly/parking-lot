# Task 5 – Duplicate plate refusal

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must refuse entry to a plate that is already inside
**Depends on:** Task 3

## Goal
Refuse a plate that is already inside the lot.

## Tests (red → green)
- [ ] ABC123 parked → second entry of ABC123 refused.
- [ ] ABC123 exits, then re-enters → allowed as a new visit (requires minimal exit; full exit behaviour in Task 8).

## Done when
One plate can never hold two spots at once.
