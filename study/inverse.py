"""Decode quantized traces by forward comparison with every allowed path."""
from .display import readout
from .history import paths
from .schema import Observation


def compatible(rows, lag=(1,1), tolerance=0):
    if type(tolerance) is not int or not 0 <= tolerance <= 100:
        raise ValueError("invalid error bound")
    if any(not isinstance(r, Observation) or r.tick != i for i,r in enumerate(rows)):
        raise ValueError("invalid observations")
    return [p for p in paths(len(rows)) if all(
        r.value is None or abs(r.value-y) <= tolerance for r,y in zip(rows, readout(p,lag)))]
