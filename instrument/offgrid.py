"""Check whether the finite menu can signal a missing setting."""
from dataclasses import replace
from .protocol import MENU,schedule,COMMANDS
from .design import slots
from .dynamics import integrate
from .stress import table,DESIGNS,EPS
from .inference import feasible


def displaced(name,design,idx,fraction):
    p=MENU[idx]
    trial=replace(p,a=p.a*(1+fraction))
    trace=list(integrate(trial,schedule(name)))
    observed=tuple(trace[i][j] for i,j in slots(DESIGNS[design]))
    return feasible(table(name,design),observed,EPS)


def census():
    for name in COMMANDS:
        for fraction in (0.001,0.01,0.05,0.2):
            sets=[displaced(name,'erasure',i,fraction) for i in range(len(MENU))]
            yield dict(command=name,shift=fraction,unique=sum(len(g)==1 for g in sets),
                       reject=sum(not g for g in sets),ambiguous=sum(len(g)>1 for g in sets))


if __name__=='__main__':
    for row in census():
        print(row)
