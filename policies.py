"""Pareto comparison over a fixed panel. No automatic deployment choice."""
from itertools import product
from benchmark import trials, counts
from reader import Policy


def costs(row):
    return (row['miss'] + row['outside'], row['extra'])


def dominates(x, y):
    a, b = costs(x), costs(y)
    return a != b and all(u <= v for u, v in zip(a, b))


def compare(batch=None):
    panel = tuple(trials() if batch is None else batch)
    if not panel:
        raise ValueError("empty benchmark")
    grid = {Policy(*args): counts(panel, Policy(*args))
            for args in product((60, 70, 80), (35, 50, 55), (2, 3, 4))}
    return [(policy, row, not any(dominates(other, row) for other in grid.values()))
            for policy, row in grid.items()]


if __name__ == "__main__":
    import csv
    import sys
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("high low dwell in_window outside miss extra quiet frontier".split())
    for p, row, keep in compare():
        writer.writerow([p.high, p.low, p.dwell, *row.values(), keep])
