from datetime import UTC, datetime

import pytest

from parking_lot.clock import Clock
from parking_lot.lot import ParkingLot

# Timezone-aware datetime (tzinfo=UTC). A datetime without a timezone is "naive", and
# comparing naive and aware datetimes raises an error.
NEW_YEAR = datetime(2027, 1, 1, 9, 0, tzinfo=UTC)


# Satisfies the Clock Protocol just by having now(); it doesn't inherit from Clock.
class FixedClock:
    def __init__(self, now: datetime) -> None:
        self._now = now

    def now(self) -> datetime:
        return self._now


# conftest.py is loaded by pytest automatically; its fixtures are available to every test
# below this folder without importing. A fixture is a factory: a test asks for one by naming
# a parameter after it (e.g. `lot: ParkingLot`), and pytest calls the fixture and passes
# the result in. Each test gets fresh objects (like JUnit's @BeforeEach, but injected).
@pytest.fixture
def clock() -> Clock:
    return FixedClock(NEW_YEAR)


# Fixtures can use other fixtures: `lot` receives the same `clock` the test sees.
@pytest.fixture
def lot(clock: Clock) -> ParkingLot:
    return ParkingLot(clock)
