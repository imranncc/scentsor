"""Compare exact, bounded and orientation-uncertain decoders."""
from functools import lru_cache
from .catalog import library,candidates
from .panels import BASE,REFERENCE,CHALLENGE,panel
from .scoring import summarize
from .censor import interval

POLICIES={'exact':(0,(BASE,)), 'bounded':(3,(BASE,)),
          'unknown order':(3,(BASE,BASE[::-1]))}


@lru_cache(maxsize=3)
def catalog(name):
    return library(POLICIES[name][1])


def infer(raw,reference,name):
    if len(raw)!=4 or len(reference)!=4:
        raise ValueError("expected four samples")
    radius=POLICIES[name][0]
    bands=[interval(x,(max(0,b-radius),min(100,b+radius))) for x,b in zip(raw,reference)]
    return candidates(catalog(name),bands)


def outcomes(scene,name):
    for path,raw,r in panel(scene):
        yield path,infer(raw,r,name)


def evaluate(scenes):
    return [dict(scene=s.name,policy=p,**summarize(outcomes(s,p)))
            for s in scenes for p in POLICIES]


if __name__=='__main__':
    import csv
    import sys
    rows=evaluate(REFERENCE+CHALLENGE)
    out=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
