from parking_lot.lot import ParkingLot, SpotType


# pytest finds tests by name: any function named test_* in a test_*.py file. No test class
# or @Test annotation is needed. A plain `assert` is enough; on failure pytest shows the
# values on both sides of the comparison. The `lot` parameter is a pytest fixture
# (see tests/conftest.py): pytest creates a fresh ParkingLot and passes it in.
def test_empty_lot_has_20_covered_and_80_open_spots_free(lot: ParkingLot) -> None:
    assert lot.free_count(SpotType.COVERED) == 20
    assert lot.free_count(SpotType.OPEN) == 80


def test_every_spot_has_a_unique_number(lot: ParkingLot) -> None:
    numbers = [spot.number for spot in lot.spots]

    assert len(numbers) == 100
    # set(...) removes duplicates, so the same length means every number is unique.
    assert len(set(numbers)) == 100


def test_occupying_a_covered_spot_decreases_only_covered_free_count(lot: ParkingLot) -> None:
    spot = lot.occupy(SpotType.COVERED)

    assert spot.type is SpotType.COVERED
    assert lot.free_count(SpotType.COVERED) == 19
    assert lot.free_count(SpotType.OPEN) == 80


def test_lot_with_all_open_spots_taken_is_not_full_while_covered_spots_remain(
    lot: ParkingLot,
) -> None:
    # `_` is the conventional name for a loop variable that isn't used.
    for _ in range(80):
        lot.occupy(SpotType.OPEN)

    assert lot.free_count(SpotType.OPEN) == 0
    assert not lot.is_full()
