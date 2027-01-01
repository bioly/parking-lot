# Task 2 – Vehicle acceptance

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must accept cars only
**Depends on:** –

## Goal
Decide whether an arriving vehicle may enter at all.

## Tests (red → green)
- [x] A car is accepted.
- [x] A motorcycle (any non-car) is refused even though spots are free.

## Done when
Entry rejects non-cars before any spot is considered.
