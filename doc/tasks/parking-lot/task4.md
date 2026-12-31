# Task 4 – Alternative offer when chosen zone is full

**Spec:** [parking-lot](../../specs/parking-lot.md) · **Rules:** Must let the driver choose spot type… (table rows 3, 4 + counter-example)
**Depends on:** Task 3

## Goal
When the chosen zone is full but the other has space, offer the other type; the driver accepts or declines.

## Tests (red → green)
- [ ] Covered full, open free → offered open; accepts → open spot at open rate.
- [ ] Open full, covered free → offered covered; accepts → covered spot at covered rate.
- [ ] Driver declines the offer → not let in, no spot taken.

## Done when
The visit records the type actually used, not the type requested.
