"""Feasible parameter sets with optional shared offset and missing values."""
from math import isfinite


def fits(reference, observed, noise, bias):
    if not isfinite(noise) or not isfinite(bias) or min(noise,bias)<0:
        raise ValueError('bad uncertainty bounds')
    if len(reference)!=len(observed) or not reference:
        raise ValueError('observation width')
    low,high=-bias,bias
    for expected,actual in zip(reference,observed):
        if actual is None:
            continue
        if not isfinite(actual) or not isfinite(expected):
            raise ValueError('nonfinite score')
        delta=actual-expected
        low=max(low,delta-noise)
        high=min(high,delta+noise)
    return low <= high + 1e-12


def feasible(matrix, observed, noise, bias=0):
    return tuple(i for i,row in enumerate(matrix) if fits(row,observed,noise,bias))
