"""Cache forward traces once. Decoder accepts only intervals."""
from .history import paths
from .display import readout


def library(settings,n=4):
    return tuple((p,readout(p,pair)) for pair in settings for p in paths(n))


def candidates(index, bands):
    if not index or len(bands)!=len(index[0][1]):
        raise ValueError("catalog width mismatch")
    if any(b is None for b in bands):
        return set()
    return {p for p,trace in index if all(lo<=x<=hi for x,(lo,hi) in zip(trace,bands))}
