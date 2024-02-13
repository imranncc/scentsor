"""Observe a pair of displays at a shared cadence with a known offset."""
from dataclasses import dataclass
from math import floor
from reader import Frame
from response import level
from stimulus import number


@dataclass(frozen=True)
class Clock:
    step: float = 1
    phase: float = 0
    skew: float = 0
    count: int = 28

    def __post_init__(self):
        if (not all(map(number, (self.step, self.phase, self.skew))) or
                not 0 <= self.phase < self.step or not 0 <= self.skew < self.step or
                type(self.count) is not int or self.count < 1):
            raise ValueError("use positive count and phase and skew in [0, step)")

    def times(self, i):
        a = self.phase + i * self.step
        return a, a + self.skew


def observe(pair, tau=(0, 0), clock=Clock()):
    a, b = pair
    ta, tb = tau
    frames = []
    for i in range(clock.count):
        x, y = clock.times(i)
        frames.append(Frame(i, floor(level(a, x, ta) + 0.5), floor(level(b, y, tb) + 0.5)))
    return frames
