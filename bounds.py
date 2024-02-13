"""Exact bounds on confirmation when a score is missing."""
from dataclasses import dataclass
from itertools import product
from reader import Policy


@dataclass(frozen=True)
class Bounds:
    possible: bool
    certain: bool
    ever_possible: bool
    ever_certain: bool


def bounds(frames, policy=Policy()):
    # Each live path retains the latches, capped streak and prior event bit.
    states = {(False, False, 0, False)}
    out = []
    for i, frame in enumerate(frames):
        if frame.tick != i:
            raise ValueError("invalid clock")
        after = set()
        for a, b, streak, seen in states:
            # Any missing score can release at zero or enter at 100.
            def choices(value, held):
                if value is None:
                    return (False, True)
                return (value > policy.low if held else value >= policy.high,)
            for x, y in product(choices(frame.a, a), choices(frame.b, b)):
                n = min(policy.dwell, streak + 1) if x and y else 0
                after.add((x, y, n, seen or n == policy.dwell))
        states = after
        now = {n == policy.dwell for _, _, n, _ in states}
        ever = {s for _, _, _, s in states}
        out.append(Bounds(any(now), all(now), any(ever), all(ever)))
    if not out:
        raise ValueError("empty trace")
    return out
