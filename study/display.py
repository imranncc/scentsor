"""Two fictional lamp drivers approach a target through separate smoothers."""
from math import expm1, floor
from stimulus import number
from .ambiguity import BITS


def fraction(dt, tau):
    if not number(dt) or dt <= 0 or not number(tau) or tau < 0:
        raise ValueError("use positive time and nonnegative smoothing")
    return 1 if tau == 0 else -expm1(-dt / tau)


def channels(path, lag=(1, 1), dt=1):
    a, b = lag
    rates = fraction(dt, a), fraction(dt, b)
    state = (0., 0.)
    for symbol in path:
        state = tuple(x + f*(u-x) for x, f, u in zip(state, rates, BITS[symbol]))
        yield state


def readout(path, lag=(1, 1), dt=1):
    return tuple(floor(50*(a+b)+0.5) for a,b in channels(path, lag, dt))
