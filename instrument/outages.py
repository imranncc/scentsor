"""Losing a clock interval may erase two simultaneous measurements."""
from .design import signatures,slots,separation,rank
from .protocol import COMMANDS


def clock_margin(name,pair):
    plan=slots(pair)
    matrix=signatures(name,plan)
    return remove_interval(plan,matrix)


def remove_interval(plan,matrix):
    worst=float('inf')
    for tick in {i for i,_ in plan}:
        reduced=[tuple(x for x,(i,_) in zip(row,plan) if i!=tick) for row in matrix]
        worst=min(worst,separation(reduced))
    return worst


def failures():
    for name in COMMANDS:
        scores=rank(name)
        robust=[(clock_margin(name,pair),pair) for score,pair in scores]
        best,pair=min(robust,key=lambda x:(-round(x[0],10),x[1]))
        yield dict(name=name,single=scores[0][0],chosen=scores[0][1],
                   common=robust[0][0],revised=best,pair=pair)


if __name__=='__main__':
    for row in failures():
        print(row)
