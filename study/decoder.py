"""Return all compatible switch states, including the empty set."""
from .ambiguity import BITS


def lamps(symbol, redundant=True):
    a, b = BITS[symbol]
    return (a, b, a ^ b) if redundant else (a, b)


def decode(reading):
    if len(reading) not in (2, 3) or any(
            x is not None and (type(x) is not int or x not in (0, 1)) for x in reading):
        raise ValueError("use two or three binary lamps with optional blanks")
    return {s for s in BITS if all(x is None or x == y
            for x, y in zip(reading, lamps(s, len(reading) == 3)))}
