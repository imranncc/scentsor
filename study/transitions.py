"""Pair decoder outcomes by the exact same observed scene."""
from collections import Counter
from .panels import panel, CHALLENGE
from .evaluate import infer
from .scoring import verdict


def transitions(scene,left,right):
    pairs=Counter()
    for p,raw,r in panel(scene):
        pairs[(verdict(p,infer(raw,r,left)),verdict(p,infer(raw,r,right)))] += 1
    return pairs


if __name__=='__main__':
    for s in CHALLENGE:
        print(s.name,dict(transitions(s,'bounded','unknown order')))
