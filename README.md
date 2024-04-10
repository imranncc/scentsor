# Scentsor | What can a display tell you?

Two displays can agree at every recorded instant while the mechanisms behind them move differently. This project uses fictional switches, gauges and screens to investigate what you can recover from limited readings.

**[Open the feedback display lab](examples/instrument.html)** from a local copy. Swap the lag order, compare the internal gauge and choose when to sample it. The loss-aware schedule recovered 396 of 400 reversal cases, then only 320 of 400 on another command.

| Question | Start here |
| --- | --- |
| Can a hidden setting be recovered from a noisy screen? | [SimBiology feedback experiment](instrument/README.md) |
| Does a native simulation agree with an analytic model? | [Four-state MATLAB and Python comparison](native/README.md) |
| Which different inputs look the same? | [Hidden switch explorer](examples/observability.html) and [study guide](study/README.md) |
| When should two signals count as simultaneous? | [Timing lab](examples/lab.html) and the replay below |

Run `python3 -B -m instrument.reproduce` from the root to check both saved native exports and rebuild the feedback report without MATLAB. Python 3.14.2 was used for the recorded checks. Fresh native runs require MATLAB with SimBiology. The studies use newly invented signal models and synthetic data only.

## Two signals on one clock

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
