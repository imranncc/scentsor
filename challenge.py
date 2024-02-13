"""Fixed transfer check for one challenger selected on the original panel."""
from collections import Counter
from benchmark import Trial, score
from faults import disturb
from reader import Policy
from sampling import observe, Clock
from stimulus import commands

BASE = Policy()
ALTERNATE = Policy(60, 55, 3)


def challenge():
    for quarter in range(-21, 22, 2):
        delay = quarter / 4
        for lag in (0.5, 1.5, 2.5):
            for phase in (0.25, 0.75):
                raw = observe(commands(delay), (0, lag), Clock(phase=phase))
                for seed in range(41, 45):
                    missing = [(11, 'b')] if seed % 2 else []
                    trace = disturb(raw, seed, 16, bias=(2, -3), missing=missing)
                    yield Trial(delay, lag, phase, seed, tuple(trace))


def transitions(panel):
    return Counter((score(t, BASE), score(t, ALTERNATE)) for t in panel)


if __name__ == "__main__":
    from benchmark import counts
    for policy in (BASE, ALTERNATE):
        print(policy, counts(challenge(), policy))
    for change, n in sorted(transitions(challenge()).items()):
        print(*change, n)
