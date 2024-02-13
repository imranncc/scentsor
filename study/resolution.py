"""How many distinctions survive a change of display resolution?"""
from .ambiguity import partition, collisions
from .display import readout
from .history import paths


def resolution():
    for lag in ((0,0), (1,1), (0.5,2)):
        for step in (1, 5, 10, 25, 50):
            groups = partition(paths(), lambda p: tuple(y//step for y in readout(p,lag)))
            yield lag, step, len(groups), max(map(len,groups.values())), len(collisions(groups))


if __name__ == "__main__":
    print("lag, bucket, classes, largest class, ambiguous pairs")
    for row in resolution():
        print(*row)
