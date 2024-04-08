"""Generate an inspectable synthetic evidence bundle from the two engines."""
from pathlib import Path
import csv
import json
from .protocol import MENU,COMMANDS
from .convergence import refinement
from .sensitivity import local,interaction
from .design import rank,responses
from .stress import results
from .parity import verify
from .offgrid import census
from .transfer import holdout,compromise
from .outages import failures

ROOT=Path(__file__).resolve().parent


def evidence():
    with (ROOT/'grid.csv').open(newline='') as f:
        errors=verify(f)
    return dict(errors=errors,refinement=list(refinement()),sensitivity=local(),
                interactions={name:interaction(name) for name in COMMANDS},
                rankings={name:rank(name) for name in COMMANDS},challenge=results(),
                offgrid=list(census()),balanced=compromise(),holdout=holdout(),
                outages=list(failures()))


def render():
    return json.dumps(evidence(),indent=2,allow_nan=False)+'\n'


if __name__=='__main__':
    print(render(),end='')
