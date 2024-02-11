"""Ideal rectangular commands on an invented continuous clock."""
from dataclasses import dataclass
from math import isfinite


def number(value):
    return type(value) in (float, int) and isfinite(value)


@dataclass(frozen=True)
class Pulse:
    start: float
    width: float

    def __post_init__(self):
        if not all(map(number, (self.start, self.width))) or self.start < 0 or self.width < 0:
            raise ValueError("pulse needs a nonnegative start and width")
        if not isfinite(self.end):
            raise ValueError("pulse exceeds clock range")

    @property
    def end(self):
        return self.start + self.width

    def active(self, t):
        return self.start <= t < self.end


def overlap(a, b):
    return max(0, min(a.end, b.end) - max(a.start, b.start))


def commands(delay=0, width=6):
    if not number(delay) or abs(delay) > 8:
        raise ValueError("delay must fit the eight-unit lead")
    return Pulse(8, width), Pulse(8 + delay, width)
