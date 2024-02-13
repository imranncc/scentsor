# Scentsor | Two signals on one clock

Two traces peak at 85. In one replay, both channels stay active together for three ticks. Shift the second trace one tick later and the overlap shrinks to two. A peak summary would treat these runs alike.

**[Open the offline viewer](examples/review.html)** in a browser from a local copy. Compare the two open traces, expand **Missing sample**, then inspect tick 6. The table shows why the counter starts again. The final grid compares six waiting periods at fifteen offsets.

## What happens when the display responds slowly?

[Open the interactive timing lab](examples/lab.html) locally. Change B's lag from 0 to 1 with a delay of 3. Inspect the first call, move a gap across the shared interval and compare the two threshold policies. The challenge panel gains 25 timely calls at the cost of seven extra calls. Both outcomes matter.

[Experiment design and commands](docs/Experiments.md) · [Review notes](docs/Reading-results.md) · [Per-change records](records/)

## Run a counterexample

Use Python 3.9 or newer from this directory. Only the standard library is required.

```sh
python3 -B audit.py
python3 -B replay.py examples/relay.csv
```

The first event starts at tick 1 and qualifies at tick 3. Its raw pair count is **zero**. A crossed 70 earlier and stayed above 50 while B rose. The second event qualifies at tick 7 with four raw pairs by tick 8. Holding a signal through a dip improves continuity, but it also changes what an overlap means.

## Explore the trade-off

```sh
python3 -B replay.py examples/edge.csv --dwell 2
python3 -B sweep.py
python3 -B -m unittest -v
```

[The reader](reader.py) validates the clock and applies the two thresholds. [The event audit](audit.py) compares each held interval with uninterrupted raw evidence. [The sweep](sweep.py) changes timing on clean pulses. [The viewer builder](report.py) renders the same rules into static HTML. See the [input contract](docs/Contract.md), [decisions](docs/Decisions.md), [verification record](docs/Verification.txt) and [replay guide](runbooks/Replay.md).

## Scope and credit

The original Scentsor concept was a team effort. My documented presentation responsibility was to discuss results and limitations. This separate software demonstration explores one limitation of interpreting two changing signals. The reader, fixtures, timing policies and plots are new work for this example. They do not reproduce the team's model or its results.

All values are fictional scores and ticks. There is no device, biological simulation, physical validation or clinical interpretation. Use synthetic examples only.
