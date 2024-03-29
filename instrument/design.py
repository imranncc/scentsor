"""Select two internal gauge visits alongside three fixed screen readings."""
from itertools import combinations
from functools import lru_cache
from .protocol import MENU,schedule
from .dynamics import integrate

# Endpoints are zero based. Each slot specifies (endpoint, state column).
SCREEN=((2,3),(6,3),(11,3))


def slots(pair):
    return SCREEN+tuple((i,1) for i in pair)


@lru_cache(maxsize=8)
def responses(name):
    return tuple(tuple(integrate(p,schedule(name))) for p in MENU)


def signatures(name, plan):
    return tuple(tuple(trace[i][j] for i,j in plan) for trace in responses(name))


def separation(matrix, losses=0):
    """Worst remaining infinity distance after erasing the largest differences."""
    if not 0 <= losses < len(matrix[0]):
        raise ValueError('loss budget exceeds available observations')
    return min(sorted((abs(x-y) for x,y in zip(a,b)),reverse=True)[losses]
               for a,b in combinations(matrix,2))


def rank(name='reverse', losses=1):
    return sorted(((separation(signatures(name,slots(pair)),losses),pair)
                   for pair in combinations(range(12),2)),key=lambda x:(-x[0],x[1]))


if __name__=='__main__':
    for k in (0,1):
        best,pair=rank(losses=k)[0]
        print(k,pair,best)
