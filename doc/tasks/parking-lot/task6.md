# Task 6 – Hourly fee calculation

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must charge per started hour at the rate of the spot actually used, with no grace period
**Depends on:** – (pure calculation)

## Goal
Compute the fee from spot type and duration. Rates: Open 5/h, Covered 8/h.

## Tests (red → green)
| Spot | Duration | Fee |
|---|---|---|
| Open | 1 min | 5 |
| Open | 1h 00m | 5 |
| Open | 1h 01m | 10 |
| Covered | 2h 30m | 24 |

## Done when
A standalone calculation (spot type + duration → fee) passes all rows.
