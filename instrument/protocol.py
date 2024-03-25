"""Bounded dimensionless experiments with explicit end times."""
from dataclasses import dataclass
from itertools import product
from math import isfinite


def valid(value, low, high):
    return type(value) in (int,float) and isfinite(value) and low <= value <= high


@dataclass(frozen=True)
class Settings:
    a: float
    b: float
    feedback: float
    compression: float
    persistence: float = 0.5

    def __post_init__(self):
        if not all(valid(x,0.2,6) for x in (self.a,self.b,self.persistence)):
            raise ValueError('unsupported time constant')
        if not valid(self.feedback,0,2) or not valid(self.compression,0,4):
            raise ValueError('unsupported gain')


@dataclass(frozen=True)
class Segment:
    width: float
    command: float

    def __post_init__(self):
        if not valid(self.width,0.05,2) or not valid(self.command,-1,1):
            raise ValueError('unsupported duration or command')


WIDTHS = (0.25,0.5,0.75,1,0.5,1,0.25,0.75,1,0.5,1,0.5)
COMMANDS = {
    'step': (1,)*8 + (0,)*4,
    'reverse': (1,1,1,0,-1,-1,-1,0,1,1,0,0),
    'stair': (0,0.25,0.5,0.75,1,0.5,0,-0.5,-1,-0.5,0,0)
}
PAIRS = ((0.5,2),(2,0.5),(1,1),(1,3),(3,1))
MENU = tuple(Settings(a,b,f,k) for (a,b),f,k in product(PAIRS,(0,0.8),(0,2)))


def schedule(name):
    levels = COMMANDS[name]
    if len(levels) != len(WIDTHS):
        raise ValueError('clock mismatch')
    return tuple(Segment(d,u) for d,u in zip(WIDTHS,levels))
