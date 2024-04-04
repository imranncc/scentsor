"""Deterministic challenge panel. Paired noise follows the physical sample slot."""
from collections import Counter
from functools import lru_cache
from random import Random
from .protocol import COMMANDS
from .design import signatures,slots,rank
from .inference import feasible

# Freeze the first tied reverse-command designs before checking step and stair.
DESIGNS={'intact':(0,1),'erasure':(0,2),'late':(10,11)}
EPS=0.004
OFFSET=0.012
MODES=('clean','loss','bias','unmodelled','drift')


@lru_cache(maxsize=12)
def table(name,design):
    return signatures(name,slots(DESIGNS[design]))


def perturbations(plan,seed,mode):
    if mode not in MODES:
        raise ValueError('unknown challenge')
    rng=Random(seed)
    noise={(i,j):rng.uniform(-EPS,EPS) for i in range(12) for j in (1,3)}
    offset=OFFSET*(-1 if seed%2 else 1) if mode in ('bias','unmodelled') else 0
    return tuple(noise[i,j]+offset+(0.003*i if mode=='drift' else 0) for i,j in plan)


def observe(name,design,idx,mode,seed,drop):
    row=table(name,design)[idx]
    errors=perturbations(slots(DESIGNS[design]),seed,mode)
    readings=tuple(None if j==drop else x+errors[j] for j,x in enumerate(row))
    bound=OFFSET if mode in ('bias','drift') else 0
    return readings,feasible(table(name,design),readings,EPS,bound)


def outcome(index,found):
    if not found:
        return 'reject'
    if len(found)>1:
        return 'ambiguous'
    return 'correct' if index in found else 'wrong'


def panel(name,design,mode):
    totals=Counter()
    omitted=0
    for idx in range(20):
        for seed in range(4):
            for drop in (range(5) if mode=='loss' else (None,)):
                _,found=observe(name,design,idx,mode,seed,drop)
                totals[outcome(idx,found)]+=1
                omitted+=idx not in found
    return dict(command=name,design=design,mode=mode,total=sum(totals.values()),
                correct=totals['correct'],wrong=totals['wrong'],
                ambiguous=totals['ambiguous'],reject=totals['reject'],excluded=omitted)


def results():
    return [panel(n,d,m) for n in COMMANDS for d in DESIGNS for m in MODES]


if __name__=='__main__':
    import csv
    import sys
    data=results()
    writer=csv.DictWriter(sys.stdout,fieldnames=data[0].keys(),lineterminator='\n')
    writer.writeheader()
    writer.writerows(data)
