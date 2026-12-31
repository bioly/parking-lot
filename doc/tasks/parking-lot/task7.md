# Task 7 – Daily cap

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must not charge more than the daily cap per 24-hour period
**Depends on:** Task 6

## Goal
Each full 24h period is capped (Open 40, Covered 64); the remainder is charged per started hour, capped again.

## Tests (red → green)
| Spot | Duration | Fee |
|---|---|---|
| Open | 8h | 40 (hourly equals cap) |
| Open | 10h | 40 (capped) |
| Covered | 9h | 64 (capped) |
| Open | 24h | 40 |
| Open | 25h | 45 |
| Open | 48h | 80 |

## Done when
All Task 6 tests still green plus all cap tests green.
