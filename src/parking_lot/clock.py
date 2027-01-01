from datetime import datetime
from typing import Protocol


# A Protocol is structural typing, like a Go interface or C++ concept: any class with a
# matching `now()` method counts as a Clock, with no `implements` needed. mypy checks it.
# The `...` (Ellipsis) body is a placeholder, like an abstract method with no body.
# The domain asks a Clock for the time instead of calling datetime.now(), so tests can
# control it.
class Clock(Protocol):
    def now(self) -> datetime: ...
