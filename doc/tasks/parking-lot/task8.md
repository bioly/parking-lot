# Task 8 – Exit: fee & freeing the spot

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must free the spot when its car exits; Must charge … at the rate of the spot actually used
**Depends on:** Task 4, Task 5, Task 7

## Goal
On exit, charge the visit and release its spot.

## Tests (red → green)
- [ ] Car exits → its spot becomes free; fee matches duration and spot type.
- [ ] Car that accepted a covered offer (open was full) pays the covered rate.
- [ ] Last covered spot freed → next covered-seeking driver is assigned covered directly (no offer).
- [ ] Covered car exits while open is full → only covered count increases; next open-seeking driver is still offered covered.

## Done when
Full visit lifecycle (enter → stay → exit) works and lot counts stay consistent.
