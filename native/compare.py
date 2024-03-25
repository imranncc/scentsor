"""Compare independent native exports with the original Python functions."""
import csv
from math import isfinite
from pathlib import Path
from .reference import rows, FIELDS


def compare(stream):
    table = csv.reader(stream, strict=True)
    if next(table, None) != FIELDS:
        raise ValueError("unexpected column names or order")
    maxima = [0.0]*4
    for expected in rows():
        actual = next(table, [])
        if len(actual) != len(expected) or actual[0] != expected[0]:
            raise ValueError("missing or unexpected scenario")
        if tuple(map(float, actual[1:7])) != expected[1:7]:
            raise ValueError("clock or input differs")
        for i, (token, ref) in enumerate(zip(actual[7:], expected[7:])):
            error = abs(float(token)-ref)
            if not isfinite(error) or error >= 2e-7:
                raise ValueError(f"{expected[:2]} {FIELDS[7+i]} outside tolerance")
            maxima[i] = max(maxima[i],error)
    if next(table, None) is not None:
        raise ValueError("trailing row")
    return dict(zip(FIELDS[7:],maxima))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv',nargs='?',type=Path,default=Path('native/native.csv'))
    with parser.parse_args().csv.open(encoding='utf-8',newline='') as f:
        print(compare(f))
