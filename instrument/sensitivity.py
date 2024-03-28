"""Local finite differences and finite factorial effects answer different questions."""
from dataclasses import replace
from .protocol import MENU, COMMANDS, schedule
from .dynamics import integrate


def gradient(field, fraction=0.01):
    if not 0 < fraction < 0.5:
        raise ValueError('invalid perturbation')
    base=MENU[3]
    value=getattr(base,field)
    panels=[list(integrate(replace(base,**{field:value*(1+s*fraction)}),
                           schedule('reverse'))) for s in (-1,1)]
    return [tuple((y-x)/(2*fraction) for x,y in zip(lo[1:],hi[1:]))
            for lo,hi in zip(*panels)]


def local():
    return {field:[max(abs(x) for x in channel) for channel in zip(*gradient(field))]
            for field in ('a','b','feedback','compression','persistence')}


def interaction(name):
    traces=[[r[-1] for r in integrate(p,schedule(name))] for p in MENU[:4]]
    return [both-gain-limit+neither for neither,limit,gain,both in zip(*traces)]


if __name__=='__main__':
    print(local())
    for case in COMMANDS:
        print(case,max(map(abs,interaction(case))))
