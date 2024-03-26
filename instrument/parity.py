"""Reject misplaced or nonfinite results before checking numeric agreement."""
import csv
from dataclasses import astuple
from math import isfinite
from pathlib import Path
from .protocol import MENU, COMMANDS, schedule
from .dynamics import integrate

FIELDS = 'experiment setting a b feedback compression persistence segment command time gauge pointer screen'.split()


def verify(stream):
    rows = csv.reader(stream)
    if next(rows,None) != FIELDS:
        raise ValueError('schema mismatch')
    maxima = [0.]*3
    for name in COMMANDS:
        intervals=schedule(name)
        for idx,p in enumerate(MENU):
            for i,(t,*levels) in enumerate(integrate(p,intervals)):
                row=next(rows,[])
                key = (idx,*astuple(p),i,intervals[i].command,t)
                if len(row)!=13 or row[0]!=name or tuple(map(float,row[1:10]))!=key:
                    raise ValueError(f'input mismatch at {name}/{idx}/{i}')
                for j,(value,ref) in enumerate(zip(row[10:],levels)):
                    error=abs(float(value)-ref)
                    if not isfinite(error) or error>=2e-7:
                        raise ValueError(f'state mismatch at {name}/{idx}/{i}/{j}')
                    maxima[j]=max(maxima[j],error)
    if next(rows,None) is not None:
        raise ValueError('extra record')
    return dict(zip(FIELDS[-3:],maxima))


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path,nargs='?',default=Path(__file__).with_name('grid.csv'))
    with parser.parse_args().file.open(newline='') as f:
        print(verify(f))
