# Task 1 – Lot layout & availability

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must have exactly 100 numbered spots – 20 covered, 80 open
**Depends on:** –

## Goal
Model a lot of 100 uniquely numbered spots, each covered or open, and report free count per type.

## Tests (red → green)
- [x] Empty lot reports 20 covered free and 80 open free (100 total).
- [x] Every spot number is unique.
- [x] Occupying a spot of one type decreases only that type's free count.
- [x] All open spots occupied → lot reports open zone full, but lot is **not** full.

## Done when
The lot can answer "how many free of type X?" and "is the lot full?".
