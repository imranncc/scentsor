"""Each symbol denotes the pair of switch positions for one tick."""
from collections import defaultdict
from itertools import combinations

BITS = {'-': (0, 0), 'A': (1, 0), 'B': (0, 1), '+': (1, 1)}


def partition(items, observe):
    groups = defaultdict(list)
    for item in items:
        groups[observe(item)].append(item)
    return dict(groups)


def visible(symbol):
    return sum(BITS[symbol])


def collisions(groups):
    return [pair for group in groups.values() for pair in combinations(group, 2)]
