from dataclasses import dataclass
from datetime import datetime
from enum import Enum

# Absolute import from our own package (src/parking_lot/vehicle.py), like a Java
# `import parking_lot.vehicle.VehicleType;`. Standard-library imports come first, then ours
# (ruff's "I" rule enforces that order).
from parking_lot.clock import Clock
from parking_lot.vehicle import VehicleType


# Subclassing Enum works like a Java enum: SpotType.COVERED and SpotType.OPEN are the
# only instances. Each member has a value ("covered"), readable as SpotType.COVERED.value.
class SpotType(Enum):
    COVERED = "covered"
    OPEN = "open"


# @dataclass generates __init__, __eq__ and __repr__ from the annotated fields below
# (much like a Java record). frozen=True makes instances immutable: assigning a field
# after construction raises an error.
@dataclass(frozen=True)
class Spot:
    number: int
    type: SpotType


@dataclass(frozen=True)
class Visit:
    plate: str
    spot: Spot
    entered_at: datetime


@dataclass(frozen=True)
class Parked:
    visit: Visit


class RefusalReason(Enum):
    LOT_FULL = "lot full"
    VEHICLE_NOT_ACCEPTED = "vehicle not accepted"


@dataclass(frozen=True)
class Refused:
    reason: RefusalReason


# Entry returns one of these result types rather than raising exceptions, because a refusal
# is a normal business outcome. `Parked | Refused` (below) is a union type, similar to a
# Java sealed interface with two records; callers check which one with isinstance().


# Module-level constants. Python has no `final`/`const`; UPPER_CASE is the convention
# that says "don't reassign this" (mypy can enforce it with typing.Final if needed).
COVERED_SPOTS = 20
OPEN_SPOTS = 80


class ParkingLot:
    # __init__ is the constructor. `self` is Python's `this`, but it is passed explicitly
    # as the first parameter of every instance method. `-> None` is the return type hint.
    def __init__(self, clock: Clock) -> None:
        # List comprehension: [expression for item in iterable] builds a new list,
        # like a Java stream map().toList(). range(a, b) yields a .. b-1 (end is exclusive).
        covered = [Spot(n, SpotType.COVERED) for n in range(1, COVERED_SPOTS + 1)]
        # Trailing underscore: `open` is a built-in function, so `open_` avoids shadowing it.
        open_ = [
            Spot(n, SpotType.OPEN) for n in range(COVERED_SPOTS + 1, 1 + COVERED_SPOTS + OPEN_SPOTS)
        ]
        # A leading underscore means "private" by convention only; Python doesn't enforce it.
        # `+` on two lists concatenates them into a new list.
        self._spots = covered + open_
        # Attributes are created by assigning them in __init__ (no field declarations needed).
        # `: set[int]` is a type hint (like Set<Integer>); set() is an empty hash set.
        self._occupied: set[int] = set()
        # Dependency injection by constructor, as in Java; the type is the Clock Protocol.
        self._clock = clock

    # @property exposes a method as a read-only attribute: callers write `lot.spots`, not
    # `lot.spots()`. tuple[Spot, ...] is an immutable sequence of any length, so callers
    # can't modify the lot's internal list.
    @property
    def spots(self) -> tuple[Spot, ...]:
        return tuple(self._spots)

    def accepts(self, vehicle_type: VehicleType) -> bool:
        return vehicle_type is VehicleType.CAR

    def enter(self, plate: str, vehicle_type: VehicleType, wanted: SpotType) -> Parked | Refused:
        if not self.accepts(vehicle_type):
            return Refused(RefusalReason.VEHICLE_NOT_ACCEPTED)
        if self.is_full():
            return Refused(RefusalReason.LOT_FULL)
        return Parked(Visit(plate, self.occupy(wanted), self._clock.now()))

    def free_count(self, spot_type: SpotType) -> int:
        return len(self._free_spots(spot_type))

    def is_full(self) -> bool:
        return len(self._occupied) == len(self._spots)

    def occupy(self, spot_type: SpotType) -> Spot:
        spot = self._free_spots(spot_type)[0]
        self._occupied.add(spot.number)
        return spot

    def _free_spots(self, spot_type: SpotType) -> list[Spot]:
        # A comprehension with an `if` clause filters (like stream().filter()).
        # `is` compares identity, like == on references in Java; it is the idiomatic way to
        # compare enum members. `not in` is a membership test, O(1) on a set.
        return [
            spot
            for spot in self._spots
            if spot.type is spot_type and spot.number not in self._occupied
        ]
