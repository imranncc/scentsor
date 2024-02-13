"""Compile synthetic evidence into a self-contained local instrument panel."""
import json
from pathlib import Path
from benchmark import trials, counts
from cadence import cadence
from challenge import challenge, BASE, ALTERNATE
from convergence import error
from faults import disturb
from outages import outages
from policies import compare
from reader import Policy, replay
from sampling import Clock, observe
from stimulus import commands, overlap


def dataset():
    training, checks = list(trials()), list(challenge())
    profiles = []
    for delay in range(-6, 7):
        for lag in (0, 1, 2):
            for gap in (0, 1):
                pair = commands(delay)
                raw = observe(pair, (0, lag), Clock(phase=0.5))
                rows = disturb(raw, missing=[(11, 'b')] if gap else [])
                profiles.append(dict(delay=delay, lag=lag, gap=gap, span=overlap(*pair),
                                     a=[f.a for f in rows], b=[f.b for f in rows],
                                     runs=[[r.run for r in replay(rows, p)] for p in (BASE, ALTERNATE)]))
    return dict(profiles=profiles, outages=list(outages()), cadence=list(cadence()),
                convergence=[[n, error(n)] for n in (1, 2, 4, 8, 16, 32, 64, 128)],
                grid=[[p.high,p.low,p.dwell,*row.values(),keep] for p,row,keep in compare(training)],
                checks=[[counts(panel,p) for p in (BASE, ALTERNATE)] for panel in (training, checks)])


def render():
    page = Path(__file__).with_name("panel.html").read_text()
    return page.replace("/*DATA*/", json.dumps(dataset(), separators=(',', ':'), allow_nan=False))


if __name__ == "__main__":
    print(render())
