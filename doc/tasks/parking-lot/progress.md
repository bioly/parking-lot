# Progress – parking-lot

Spec: [parking-lot](../../specs/parking-lot.md)

| Task | Title | Status | Commit |
|---|---|---|---|
| [0](task0.md) | Project setup | ✅ done | 10042e6 |
| [1](task1.md) | Lot layout & availability | ✅ done | fd18840 |
| [2](task2.md) | Vehicle acceptance | ✅ done | 6420c1e |
| [3](task3.md) | Entry with chosen type (happy path) | ⏳ next | |
| [4](task4.md) | Alternative offer when chosen zone is full | ⬜ todo | |
| [5](task5.md) | Duplicate plate refusal | ⬜ todo | |
| [6](task6.md) | Hourly fee calculation | ⬜ todo | |
| [7](task7.md) | Daily cap | ⬜ todo | |
| [8](task8.md) | Exit: fee & freeing the spot | ⬜ todo | |
| [9](task9.md) | End-to-end acceptance against the spec | ⬜ todo | |

## Notes / carry-over
- Entering when only the wanted zone is full still raises a raw `IndexError` from `occupy()` – Task 4 replaces it with the offer.
