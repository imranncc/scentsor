"""Move a contiguous outage through a fixed six-tick coincidence."""
from bounds import bounds
from faults import disturb
from sampling import observe
from stimulus import commands
from reader import replay


def outages():
    clean = observe(commands())
    for width in (1, 2, 3, 4):
        for start in range(5, 16):
            trace = disturb(clean, missing=[(i, 'b') for i in range(start, start + width)])
            first = next((r.frame.tick for r in replay(trace) if r.confirmed), None)
            end = bounds(trace)[-1]
            yield width, start, first, end.ever_possible, end.ever_certain


if __name__ == "__main__":
    import csv
    import sys
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("width start first possible certain".split())
    out.writerows(outages())
