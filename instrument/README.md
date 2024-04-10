# Recovering hidden display settings

[Open the offline lab](../examples/instrument.html) · [Model equations](Design.md) · [Verification guide](Replay.md) · [Decision records](records/)

Two lag settings can give the same screen reading throughout a run. Changing which component responds first shifts the internal gauge by up to 0.641 normalized units in the reversal example, even as the screens agree to less than 0.000000001. A different question follows. If you can afford two internal readings, when should you take them?

## Run the experiment

From the repository root, use Python 3.14.2 for exact reproduction. No third-party Python libraries are needed.

```sh
python3 -B -m instrument.reproduce
python3 -B -m instrument.design
python3 -B -m instrument.transfer
python3 -B -m unittest discover -s instrument -t .
```

The first command compares **both saved native studies** against Python. It rebuilds the results table, JSON and viewer from the saved grid in a temporary location and checks their bytes. Add `--out trial-output` to retain them in a new folder. Open the checked page under examples/ for working links to the other studies.

To regenerate the native grid, start MATLAB with SimBiology installed and change to instrument/. Use a new folder on every run.

```matlab
out = tempname;
rows = verifyInstrument(out);
disp(out)
```

The command generates a new FeedbackDisplay project, reloads it, checks two solvers and runs 60 trajectories. The saved model has a default eight-unit step input. The scripts define the other schedules. Use `python3 -B -m instrument.reproduce --grid /path/to/grid.csv` to check the new export. That option changes the parity input only. The published report always uses the separately verified grid.csv in this directory.

## What the results mean

We observe the screen after intervals 2, 6 and 11, numbering from zero. We add two internal gauge readings. Among 66 possible pairs, 44 share the best worst-case separation under a single erased reading on the reversal command. The earliest pair in index order is (0,2). Its worst-case margin is 0.005061. The error bound is ±0.004, so two error bands can overlap. Even the best margin here cannot guarantee a unique answer.

| Command | Early (0,1) | Loss-aware (0,2) | Late (10,11) |
| --- | ---: | ---: | ---: |
| Step | 400 | 400 | 400 |
| Reversal | 390 | 396 | 386 |
| Staircase | 314 | 320 | 384 |

Cells count unique correct answers among 400 paired attempts per command and design. The other attempts here were ambiguous. Reversal was used to choose the early designs. The later schedule wins on staircase. A separate fourth input produced the same worst-case margin for all four compared schedules. Keep these schedules as comparisons. There is no demonstrated universal winner.

The [challenge table](challenge.csv) also includes a shared reference offset and drift. A decoder that ignores the offset rejects every biased reversal record. Allowing one common offset recovers 78 of 80 uniquely, leaving two ambiguous. Off-grid shifts of 1% still returned a unique catalog entry on all tested commands even though none of the exact generating settings was available. A unique candidate is conditional on the library.

## Scope and attribution

The original Scentsor concept was a team effort. My documented presentation responsibility concerned results and limitations. The independent software here explores a display engineering question. It uses signed commands, an internal gauge, a pointer and a compressed screen. No original model, research data, patient records, biological implementation, physical calibration or clinical performance is represented.
