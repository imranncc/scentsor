"""Translate a saturated display into an interval of possible signal scores."""
from .schema import Observation


def interval(value, ambient):
    lo,hi=ambient
    if any(type(v) is not int for v in ambient) or not 0 <= lo <= hi <= 100:
        raise ValueError("invalid ambient bounds")
    Observation(0,value)
    if value is None:
        return 0,100
    if value < lo:
        return None
    return max(0,value-hi),100 if value==100 else value-lo
