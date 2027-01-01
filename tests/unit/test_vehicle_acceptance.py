from parking_lot.lot import ParkingLot, SpotType
from parking_lot.vehicle import VehicleType


# `lot` is a pytest fixture (see tests/conftest.py): a fresh ParkingLot per test.
def test_car_is_accepted(lot: ParkingLot) -> None:
    assert lot.accepts(VehicleType.CAR)


def test_motorcycle_is_refused_even_though_spots_are_free(lot: ParkingLot) -> None:
    # Guard assertion: shows the refusal isn't because the lot is full.
    assert lot.free_count(SpotType.OPEN) > 0
    assert not lot.accepts(VehicleType.MOTORCYCLE)
