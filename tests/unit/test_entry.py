from parking_lot.clock import Clock
from parking_lot.lot import Parked, ParkingLot, RefusalReason, Refused, SpotType
from parking_lot.vehicle import VehicleType


def test_driver_wanting_open_spot_is_assigned_a_numbered_open_spot(lot: ParkingLot) -> None:
    result = lot.enter("ABC123", VehicleType.CAR, SpotType.OPEN)

    # isinstance() checks the runtime type, like Java's `instanceof`. It also narrows the
    # type for mypy: after this line, mypy knows `result` is Parked and has `.visit`.
    assert isinstance(result, Parked)
    assert result.visit.plate == "ABC123"
    assert result.visit.spot.type is SpotType.OPEN


def test_driver_wanting_covered_spot_is_assigned_a_numbered_covered_spot(lot: ParkingLot) -> None:
    result = lot.enter("ABC123", VehicleType.CAR, SpotType.COVERED)

    assert isinstance(result, Parked)
    assert result.visit.spot.type is SpotType.COVERED


def test_assigned_spot_is_no_longer_free(lot: ParkingLot) -> None:
    first = lot.enter("ABC123", VehicleType.CAR, SpotType.OPEN)
    second = lot.enter("XYZ789", VehicleType.CAR, SpotType.OPEN)

    assert isinstance(first, Parked)
    assert isinstance(second, Parked)
    assert lot.free_count(SpotType.OPEN) == 78
    assert first.visit.spot.number != second.visit.spot.number


def test_driver_is_refused_when_lot_is_full(lot: ParkingLot) -> None:
    # Iterating over an Enum class yields its members (COVERED, then OPEN).
    for spot_type in SpotType:
        while lot.free_count(spot_type) > 0:
            lot.occupy(spot_type)
    assert lot.is_full()

    result = lot.enter("ABC123", VehicleType.CAR, SpotType.OPEN)

    # == on dataclasses compares field by field (generated __eq__), like Java's equals().
    assert result == Refused(RefusalReason.LOT_FULL)
    assert lot.is_full()


def test_motorcycle_is_refused_at_entry_and_takes_no_spot(lot: ParkingLot) -> None:
    result = lot.enter("MOTO1", VehicleType.MOTORCYCLE, SpotType.OPEN)

    assert result == Refused(RefusalReason.VEHICLE_NOT_ACCEPTED)
    assert lot.free_count(SpotType.OPEN) == 80


def test_entry_time_is_recorded_on_the_visit(lot: ParkingLot, clock: Clock) -> None:
    result = lot.enter("ABC123", VehicleType.CAR, SpotType.OPEN)

    assert isinstance(result, Parked)
    assert result.visit.entered_at == clock.now()
