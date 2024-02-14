"""Simulate an additive light source and an imperfect reference."""
from .schema import Observation


def measure(scores, ambient, reference):
    if not len(scores)==len(ambient)==len(reference):
        raise ValueError("unpaired reference")
    pairs=[]
    for i,(s,a,b) in enumerate(zip(scores,ambient,reference)):
        for value in (s,a,b):
            if type(value) is not int or not 0 <= value <= 100:
                raise ValueError("expected integer levels in [0,100]")
        raw=min(100,s+a)
        pairs.append((Observation(i,raw),Observation(i,max(0,raw-b)),s+a>100))
    return pairs
