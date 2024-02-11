"""Small, inspectable fixtures. All times and scores are invented."""
import csv
import re
from reader import Frame


def load(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["tick", "a", "b"]:
        raise ValueError("expected tick,a,b")
    frames = []
    for i, row in enumerate(rows):
        if len(row) != 3 or row[0] != str(i):
            raise ValueError(f"invalid clock or width at tick {i}")
        if any(x and not re.fullmatch(r"0|[1-9][0-9]{0,2}", x) for x in row[1:]):
            raise ValueError(f"invalid score at tick {i}")
        frames.append(Frame(i, *(int(x) if x else None for x in row[1:])))
    if not frames:
        raise ValueError("no frames")
    return frames


def pulse(start, width=6):
    return [85 if start <= i < start + width else 15 for i in range(16)]


def cases():
    idle = [15] * 16
    a, b = pulse(2), pulse(5)
    lost = b.copy()
    lost[6] = None
    drift = b.copy()
    drift[6:10] = [63, 54, 51, 50]
    for name, x, y in [
        ("Quiet", idle, idle), ("A alone", a, idle), ("B alone", idle, b),
        ("Aligned", a, a), ("Three shared ticks", a, b),
        ("One tick late", a, pulse(6)), ("Missing sample", a, lost),
        ("Fading B", a, drift), ("Separate peaks", a, pulse(9)),
        ("Single spike", a, pulse(4, 1))
    ]:
        yield name, [Frame(i, *p) for i, p in enumerate(zip(x, y))]
