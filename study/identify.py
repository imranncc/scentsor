"""Enumerate parameter aliases for a finite calibration menu."""
from itertools import product
from .cascade import simulate


def fits(reference, internal=False, limit=1e-10, horizon=8):
    pattern = (1,1,0,0,1,0,0,0)
    if not 1 <= horizon <= len(pattern) or limit < 0:
        raise ValueError("invalid horizon or tolerance")
    def readings(pair):
        return [value for state in simulate(pattern[:horizon],pair)
                for value in (state if internal else state[1:])]
    truth = readings(reference)
    return [pair for pair in product((0.5,1,2,4),repeat=2)
            if max(abs(x-y) for x,y in zip(truth,readings(pair))) <= limit]


if __name__ == '__main__':
    print("visible only", fits((1,2)))
    print("both gauges", fits((1,2),True))
