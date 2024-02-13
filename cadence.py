"""Distinguish three readings from three elapsed clock units."""
from reader import Policy, replay
from sampling import Clock, observe
from stimulus import Pulse


def elapsed_hits(frames, clock, required):
    from stimulus import number
    if not number(required) or required < 0 or clock.skew:
        raise ValueError("use a nonnegative duration and a shared clock")
    if len(frames) != clock.count:
        raise ValueError("frame count disagrees with clock")
    for row in replay(frames, Policy(dwell=1)):
        if row.run and (row.run - 1) * clock.step >= required:
            yield row.frame.tick


def cadence():
    for step in (0.25, 0.5, 1, 2):
        clock = Clock(step=step, count=int(12/step))
        frames = observe((Pulse(2, 6),) * 2, clock=clock)
        count_tick = next(r.frame.tick for r in replay(frames) if r.confirmed)
        time_tick = next(elapsed_hits(frames, clock, 3))
        yield step, count_tick * step, time_tick * step


if __name__ == "__main__":
    print("step,third_sample,three_elapsed_units")
    for row in cadence():
        print(*row, sep=",")
