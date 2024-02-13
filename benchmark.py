"""Compare a decision tick with a separate three-unit command requirement."""
from dataclasses import dataclass
from faults import disturb
from reader import Policy, replay
from sampling import Clock, observe
from stimulus import commands, overlap


@dataclass(frozen=True)
class Trial:
    delay: float
    lag: float
    phase: float
    seed: int
    frames: tuple


def trials():
    for delay in range(-7, 8):
        for lag in (0, 1, 2):
            for phase in (0, 0.5):
                clean = observe(commands(delay), (0, lag), Clock(phase=phase))
                for seed in range(4):
                    rows = disturb(clean, seed, 12)
                    yield Trial(delay, lag, phase, seed, tuple(rows))


def score(trial, policy=Policy()):
    a, b = commands(trial.delay)
    required = overlap(a, b) >= 3
    first = next((r.frame.tick for r in replay(trial.frames, policy) if r.confirmed), None)
    if first is None:
        return 'miss' if required else 'quiet'
    if not required:
        return 'extra'
    # Commands end at an exclusive bound. This measures first-call timeliness.
    return 'in_window' if max(a.start, b.start) <= first + trial.phase < min(a.end, b.end) else 'outside'


def counts(batch, policy=Policy()):
    totals = dict.fromkeys(['in_window', 'outside', 'miss', 'extra', 'quiet'], 0)
    for trial in batch:
        totals[score(trial, policy)] += 1
    return totals


if __name__ == "__main__":
    rows = list(trials())
    for lag in (0, 1, 2):
        print(lag, counts(t for t in rows if t.lag == lag))
