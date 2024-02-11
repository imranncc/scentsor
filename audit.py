"""Identify confirmations supported only by the hysteresis band."""
from dataclasses import dataclass
from reader import Frame, Policy, replay


@dataclass(frozen=True)
class Event:
    start: int
    confirmed: int
    end: int
    raw_pairs: int
    longest_raw: int
    raw_confirmed: bool


def audit(frames, policy=Policy()):
    """Summarize maximal held overlaps using inclusive tick bounds."""
    events = []
    raw_run = longest = total = 0
    for r in replay(frames, policy):
        if r.run == 0:
            raw_run = longest = total = 0
            continue
        raw_run = raw_run + 1 if r.raw == 'both' else 0
        longest = max(raw_run, longest)
        total += r.raw == 'both'
        if r.confirmed:
            start = r.frame.tick - r.run + 1
            event = Event(start, start + policy.dwell - 1, r.frame.tick,
                          total, longest, longest >= policy.dwell)
            if r.run == policy.dwell:
                events.append(event)
            else:
                events[-1] = event
    return events


if __name__ == "__main__":
    import csv
    import sys
    from traces import load
    with open("examples/relay.csv", newline="", encoding="utf-8") as stream:
        events = audit(load(stream))
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(Event.__annotations__)
    for event in events:
        out.writerow(vars(event).values())
