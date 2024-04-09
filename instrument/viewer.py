"""Build the offline lab from the saved SimBiology output and Python checks."""
import csv
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def page(payload=None):
    if payload is None:
        payload=json.loads((HERE/'results.json').read_text())
    with (HERE/'grid.csv').open(newline='') as f:
        data=list(csv.DictReader(f))
    payload['runs']={}
    for r in data:
        trial=payload['runs'].setdefault(r['experiment'],{})
        entry=trial.setdefault(r['setting'],dict(params=[float(r[k]) for k in
                              ('a','b','feedback','compression','persistence')],points=[]))
        entry['points'].append([float(r[k]) for k in ('time','command','gauge','pointer','screen')])
    return (HERE/'view.html').read_text().replace('/*GRID*/',json.dumps(payload,separators=(',',':'),allow_nan=False))


if __name__=='__main__':
    print(page())
