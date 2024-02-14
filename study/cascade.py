"""A command first moves an internal gauge, then a visible needle."""
from math import exp, expm1
from .display import fraction


def advance(state, target, dt, lag):
    x,y = state
    a,b = lag
    if min(a,b) <= 0:
        raise ValueError("both time constants must be positive")
    fx,fy = fraction(dt,a),fraction(dt,b)
    # Exact coupling. The limit avoids cancellation as a approaches b.
    delta = dt*(a-b)/(a*b)
    if delta == 0:
        coupling = exp(-dt/b)*dt/b
    elif abs(delta) < 0.01:
        coupling = exp(-dt/b)*dt/b*expm1(delta)/delta
    else:
        coupling = a*(exp(-dt/a)-exp(-dt/b))/(a-b)
    return x + (target-x)*fx, y + (target-y)*fy + (x-target)*coupling


def simulate(commands, lag=(1,2), dt=1):
    state = (0.,0.)
    for target in commands:
        state = advance(state,target,dt,lag)
        yield state
