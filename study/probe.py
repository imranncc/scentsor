"""Choose the fewest labelled observations needed to split a candidate set."""
from itertools import combinations
from .ambiguity import BITS


def distinguish(group):
    group=sorted(set(group))
    if not group:
        raise ValueError("no compatible history")
    n=len(group[0])
    if not 1<=n<=4 or any(len(p)!=n for p in group):
        raise ValueError("use one through four ticks of equal length")
    slots=[(i,j) for i in range(n) for j in (0,1)]
    for size in range(len(slots)+1):
        if 2**size < len(group):
            continue
        for subset in combinations(slots,size):
            seen={tuple(BITS[p[i]][j] for i,j in subset) for p in group}
            if len(seen)==len(group):
                return subset
