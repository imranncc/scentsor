"""Compare timing policies using clean pulses with a known intersection."""
from reader import Frame, Policy, replay


def sweep():
    for dwell in range(1, 7):
        for delay in range(-7, 8):
            frames = [Frame(i, 90 if 7 <= i < 13 else 10,
                            90 if 7 + delay <= i < 13 + delay else 10) for i in range(20)]
            ticks = [r.frame.tick for r in replay(frames, Policy(dwell=dwell)) if r.confirmed]
            yield dwell, delay, len(ticks), ticks[0] if ticks else None


if __name__ == "__main__":
    import csv
    import sys
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["dwell", "delay", "confirmed_ticks", "first_tick"])
    out.writerows(sweep())
