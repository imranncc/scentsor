"""Embed the public synthetic table and forward library in an offline page."""
from pathlib import Path
import json
from .history import paths
from .display import readout
from .panels import CHALLENGE,REFERENCE


def render():
    grid = [(0,0),(1,1),(0.5,2),(2,0.5),(1,3)]
    data = dict(traces={p:[readout(p,g) for g in grid] for p in paths()},
                scenes=[dict(name=s.name,lag=grid.index(s.lag),ambient=s.ambient,
                             reference=s.reference,missing=s.missing) for s in REFERENCE+CHALLENGE],
                results=json.loads(Path('examples/observations.json').read_text()))
    return Path('study/view.html').read_text().replace('/*PAYLOAD*/',json.dumps(data,separators=(',',':')))


if __name__=='__main__':
    print(render())
