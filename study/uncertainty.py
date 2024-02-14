"""Separate input ambiguity from unknown channel assignment."""
from .inverse import compatible


def possible(rows, settings, tolerance=0):
    if not settings:
        raise ValueError("supply candidate settings")
    found = {}
    for pair in settings:
        for path in compatible(rows,pair,tolerance):
            found.setdefault(path,set()).add(pair)
    return found
