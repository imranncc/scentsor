"""Classify two fictional instrument channels on a shared clock."""
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Frame:
    tick: int
    a: Optional[int]
    b: Optional[int]

    def __post_init__(self):
        if type(self.tick) is not int or self.tick < 0:
            raise ValueError("expected a nonnegative integer tick")
        for value in (self.a, self.b):
            if value is not None and (type(value) is not int or not 0 <= value <= 100):
                raise ValueError("expected a score from 0 to 100 or a missing sample")


@dataclass(frozen=True)
class Policy:
    high: int = 70
    low: int = 50
    dwell: int = 3

    def __post_init__(self):
        if any(type(n) is not int for n in (self.high, self.low, self.dwell)):
            raise ValueError("use integer settings")
        if not 0 <= self.low < self.high <= 100 or self.dwell < 1:
            raise ValueError("require 0 <= low < high <= 100 and positive dwell")


@dataclass(frozen=True)
class Reading:
    frame: Frame
    raw: str
    state: str
    run: int
    confirmed: bool


def label(a, b):
    return ("quiet", "A", "B", "both")[int(a) + 2 * int(b)]


def replay(frames, policy=Policy()):
    previous = -1
    a = b = False
    run = 0
    result = []
    for frame in frames:
        if frame.tick != previous + 1:
            raise ValueError("ticks must start at zero and advance by one")
        previous = frame.tick
        if frame.a is None or frame.b is None:
            # Never pair a fresh sample with an old value from the other channel.
            a = b = False
            run = 0
            result.append(Reading(frame, "gap", "gap", 0, False))
            continue
        raw = label(frame.a >= policy.high, frame.b >= policy.high)
        a = frame.a > policy.low if a else frame.a >= policy.high
        b = frame.b > policy.low if b else frame.b >= policy.high
        run = run + 1 if a and b else 0
        result.append(Reading(frame, raw, label(a, b), run, run >= policy.dwell))
    if not result:
        raise ValueError("empty replay")
    return result
