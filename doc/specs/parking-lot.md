# Parking Lot – Spec

## Rule: Must have exactly 100 numbered spots – 20 covered, 80 open
- Example: The one where the lot opens empty and reports 20 covered and 80 open spots free.
- Counter-example: The one where all 80 open spots are taken but covered spots remain – the lot is not full, only the open zone is.

## Rule: Must accept cars only
- Example: The one where a car arrives and is let in.
- Counter-example: The one where a motorcycle arrives and is refused even though spots are free.

## Rule: Must let the driver choose spot type (covered/open) and assign a specific free spot of that type

| Driver wants | Covered free | Open free | Outcome |
|---|---|---|---|
| Open | any | ≥1 | Let in, assigned numbered open spot |
| Covered | ≥1 | any | Let in, assigned numbered covered spot |
| Covered | 0 | ≥1 | Offered open spot at open rate |
| Open | ≥1 | 0 | Offered covered spot at covered rate |
| Any | 0 | 0 | Refused – lot full |

- Counter-example: The one where the driver declines the offered alternative – they are not let in and no spot is taken.

## Rule: Must refuse entry to a plate that is already inside
- Example: The one where ABC123 is parked and ABC123 tries to enter again – refused.
- Counter-example: The one where ABC123 has left and comes back – new valid visit, new spot.

## Rule: Must charge per started hour at the rate of the spot actually used, with no grace period
Rates: Open 5/h (daily cap 40), Covered 8/h (daily cap 64).

| Spot | Duration | Fee |
|---|---|---|
| Open | 1 min | 5 |
| Open | 1h 00m | 5 |
| Open | 1h 01m | 10 |
| Covered | 2h 30m | 24 |
| Covered (offered because open was full) | 1h | 8 |

## Rule: Must not charge more than the daily cap per 24-hour period

| Spot | Duration | Fee |
|---|---|---|
| Open | 8h | 40 (hourly equals cap) |
| Open | 10h | 40 (capped) |
| Covered | 9h | 64 (capped) |
| Open | 24h | 40 |
| Open | 25h | 45 (1 full day + 1 started hour) |
| Open | 48h | 80 |

## Rule: Must free the spot when its car exits
- Example: The one where the last covered spot frees up on exit and the next driver asking for covered gets it instead of being offered open.
- Counter-example: The one where a covered car exits while open is full – only the covered count increases; the next open-seeking driver is still offered covered.
