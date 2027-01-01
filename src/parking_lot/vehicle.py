from enum import Enum


# Enum of vehicle kinds (like a Java enum). MOTORCYCLE exists only so it can be refused:
# the spec accepts cars only.
class VehicleType(Enum):
    CAR = "car"
    MOTORCYCLE = "motorcycle"
