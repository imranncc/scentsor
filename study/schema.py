"""Only observations may cross the decoder boundary."""
from dataclasses import dataclass
import csv


@dataclass(frozen=True)
class Observation:
    tick: int
    value: object

    def __post_init__(self):
        if type(self.tick) is not int or self.tick < 0:
            raise ValueError("invalid tick")
        if self.value is not None and (type(self.value) is not int or not 0 <= self.value <= 100):
            raise ValueError("invalid display score")


def observations(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, []) != ["tick", "score"]:
        raise ValueError("expected only tick and score")
    result = []
    for i, row in enumerate(rows):
        if len(row) != 2 or row[0] != str(i):
            raise ValueError("clock or width mismatch")
        token = row[1]
        if token and (not token.isascii() or not token.isdecimal() or len(token)>3):
            raise ValueError("invalid score")
        result.append(Observation(i, int(token) if token else None))
    if not result:
        raise ValueError("empty stream")
    return tuple(result)
