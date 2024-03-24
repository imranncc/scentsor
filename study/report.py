"""Reproduce the tables used by the offline review."""
import csv
import io
import json
from .evaluate import evaluate, REFERENCE, CHALLENGE
from .resolution import resolution
from .solver import residual
from .identify import fits
from .transitions import transitions
from .bridge import evidence
from traces import load


def report():
    with open('examples/relay.csv',encoding='utf-8') as f:
        relay=evidence(load(f)[:4])
    return dict(fictional=True,
                policies=evaluate(REFERENCE+CHALLENGE),
                resolution=list(resolution()),
                max_error=[dict(lag=lag,substeps=n,error=round(residual(n,lag),8))
                           for lag in ((1,1),(1,2),(2,1)) for n in (4,8,16,32,64)],
                visible=fits((1,2)),internal=fits((1,2),True),relay=relay,
                transitions={s.name:[dict(before=a,after=b,number=n)
                             for (a,b),n in sorted(transitions(s,'bounded','unknown order').items())]
                             for s in CHALLENGE})


def export(rows):
    buf=io.StringIO()
    writer=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


if __name__=='__main__':
    print(json.dumps(report(),indent=2,allow_nan=False))
