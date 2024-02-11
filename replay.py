import argparse
import csv
import sys
from reader import Policy, replay
from traces import load


def main():
    parser = argparse.ArgumentParser(description="Audit a synthetic two-channel trace")
    parser.add_argument("path")
    for key, value in vars(Policy()).items():
        parser.add_argument("--" + key, type=int, default=value)
    args = parser.parse_args()
    try:
        with open(args.path, newline="", encoding="utf-8") as stream:
            rows = replay(load(stream), Policy(args.high, args.low, args.dwell))
    except (ValueError, csv.Error, OSError) as exc:
        parser.error(exc.strerror if isinstance(exc, OSError) else str(exc))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("tick a b raw state run confirmed".split())
    for r in rows:
        writer.writerow([r.frame.tick, r.frame.a, r.frame.b, r.raw, r.state, r.run, int(r.confirmed)])


if __name__ == "__main__":
    main()
