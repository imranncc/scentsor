"""Enumerate short experiments. The inverse count is exact for any length."""
from itertools import product
from .ambiguity import BITS, visible, partition


def paths(n=4):
    if type(n) is not int or not 1 <= n <= 7:
        raise ValueError("enumerate between one and seven ticks")
    return map(''.join, product(BITS, repeat=n))


def count_trace(path):
    return tuple(map(visible, path))


def explanations(trace):
    choices = partition(BITS, visible)
    if not trace or any(type(v) is not int or v not in choices for v in trace):
        raise ValueError("expected counts from 0 to 2")
    return map(''.join, product(*(choices[v] for v in trace)))


if __name__ == "__main__":
    groups = partition(paths(), count_trace)
    print("endpoint classes", len(partition(paths(), lambda x: visible(x[-1]))))
    print("histories", len(groups), "ambiguous", sum(len(g)>1 for g in groups.values()))
    print("witnesses", *explanations((0, 1, 1, 2)))
