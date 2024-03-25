# Hidden switches in SimBiology

A switch turns off after one tick. The internal gauge immediately falls, yet the visible needle keeps rising. With one reading per tick the highest observed level is 0.329753 at time 2. With 20 readings per tick it reaches 0.353168 at time 1.60.

This independently written SimBiology example implements the fictional displays in [the Python study](../study/README.md). The original Scentsor idea was a team project. My documented presentation responsibility involved interpreting results and discussing limitations. The gauge equations, switches, simulations and checks here are new software examples. They do not reproduce the team's model or provide physical, biological or clinical evidence.

## Run in MATLAB

Use a fresh MATLAB session with SimBiology available. The tested release is R2026b. From this directory run

```matlab
which sbiomodel
which sbiosimulate
model = buildDisplay();
[t,x,names] = sbiosimulate(model);
plot(t,x)
legend(names)
results = reviewDisplay();
```

The first plot shows the default one-tick step. The review runs the eight schedules, checks an isolated save and reload, compares all four channels with Python and tests peak timing and solver choice. It returns 64 rows. No existing project is needed.

To inspect a native project, save a newly built model into an empty working directory.

```matlab
out = tempname;
mkdir(out);
file = saveDisplay(out);
saved = sbioloadproject(file);
runDisplay(saved.displayModel,[1 0; 0 1; 0 0],[1 2],1)
writetable(results,fullfile(out,'run.csv'))
disp(out)
```

Only the named display model is saved. The generator refuses an existing file. The project stores the default model. The schedule and experiment code live in the scripts. Generated binary projects may carry local metadata. Keep them outside versioned source.

## Check with Python

Run from the repository root. Python uses only its standard library.

```sh
python3 -B -m native.compare
python3 -B -m unittest native.test_reference native.test_compare
python3 -B -m unittest
```

The first command checks the saved native export against freshly computed Python values. Pass the path to run.csv as its final argument to check a new MATLAB run. To review the reference fixture separately, run `python3 -B -m native.reference > preview.csv` and compare with [reference.csv](reference.csv). Avoid replacing a fixture merely to clear a mismatch.

## Read the results

- [Model and sampling conventions](Model.md)
- [Native solver output](native.csv)
- [Verification records](records/)

If MATLAB cannot resolve either function, the native suite is unavailable in that installation. A license test alone cannot confirm the toolbox files are installed. Python comparison verifies saved data only. On a mismatch check the input rows first, then timing, state order, solver settings and release. Retain the failing export separately. Never substitute the reference output for a native run.
