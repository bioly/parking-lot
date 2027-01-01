from parking_lot.lot import ParkingLot, SpotType
from parking_lot.vehicle import VehicleType


# Each test builds its own ParkingLot: pytest runs every test in isolation, so no state
# leaks between them (there is no shared setup like JUnit's @BeforeEach here).
def test_car_is_accepted() -> None:
    lot = ParkingLot()

    assert lot.accepts(VehicleType.CAR)


def test_motorcycle_is_refused_even_though_spots_are_free() -> None:
    lot = ParkingLot()

    # Guard assertion: shows the refusal isn't because the lot is full.
    assert lot.free_count(SpotType.OPEN) > 0
    assert not lot.accepts(VehicleType.MOTORCYCLE)
