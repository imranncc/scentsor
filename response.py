"""Exact response of a fictional display with a single smoothing time."""
from math import exp, expm1
from stimulus import number


def level(pulse, t, tau):
    if not all(number(v) and v >= 0 for v in (t, tau)):
        raise ValueError("time and smoothing must be finite and nonnegative")
    if tau == 0:
        return 85 if pulse.active(t) else 15
    if t <= pulse.start:
        return 15
    elapsed = min(t - pulse.start, pulse.width)
    # expm1 preserves short pulses when the display is slow.
    rise = -expm1(-elapsed / tau)
    return 15 + 70 * rise * exp(-max(0, t - pulse.end) / tau)
