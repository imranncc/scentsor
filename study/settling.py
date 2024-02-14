"""Retrospective stability over a finite observed suffix."""
from typing import NamedTuple
from stimulus import number


class Stability(NamedTuple):
    first: object
    last_outside: object
    settled: object


def stability(values, target, tolerance, minimum):
    if not values or type(minimum) is not int or minimum < 1:
        raise ValueError("need observations and a positive minimum")
    if not number(target) or not number(tolerance) or tolerance < 0:
        raise ValueError("invalid band")
    first = last = None
    for i, x in enumerate(values):
        if x is None or not number(x) or abs(x-target) > tolerance:
            last = i
        elif first is None:
            first = i
    start = 0 if last is None else last+1
    return Stability(first, last, start if len(values)-start >= minimum else None)
