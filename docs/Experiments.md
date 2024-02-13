# A timing experiment in four views

Open [the timing lab](../examples/lab.html) from a local copy. JavaScript updates the charts from embedded fictional observations. The [static viewer](../examples/review.html) remains available without scripting.

## A command, a display and a decision

The original team presentation compared four input combinations and raised response time and limits of interpretation. The independent question here is whether the time a command is present can be inferred from a slowly changing display. The simulation contains no biological components or fitted parameters.

1. An ideal rectangular command occupies a half-open interval. A starts at 8, B at 8 plus delay. Both last six invented time units. Only the intersection defines ideal overlap.
2. An instantaneous display jumps from 15 to 85. A smoothed display moves toward the current target with time constant τ. During a constant target interval of length h the exact level is target plus the initial difference times exp(−h/τ). After the command ends it decays from the level it actually reached. A zero time constant uses the instantaneous rule.
3. Samples are rounded half up, then the optional fault layer adds integer offsets and uniform integer noise, clips to 0–100 and masks missing entries. The reader discards a pair if either side is missing. Bounds consider all possible hidden latch states separately. They never fill in a live score.
4. A confirmed tick is the third consecutive pair of active readings under the default policy. A duration of three units is a different requirement. At unit cadence three readings span two units. Even the elapsed-time check cannot prove continuity between observations.

## Reproduce the comparisons

Run each command from the root with Python 3.14.2 for exact snapshot comparisons. Only the standard library is required.

| Command | Question |
| --- | --- |
| `python3 -B convergence.py` | Does a separate numerical approximation converge on the exact display response? |
| `python3 -B cadence.py` | How long does the same sample count take at four cadences? |
| `python3 -B outages.py` | Which missing intervals erase a definite confirmation? |
| `python3 -B benchmark.py` | What changes when only B slows down? |
| `python3 -B policies.py` | Which settings trade missed windows for extra calls? |
| `python3 -B challenge.py` | Does the apparent improvement survive changed inputs? |
| `python3 -B diagnostics.py > preview.html` | Can the entire lab be rebuilt without a network connection? |

## Scoring and sensitivity

The synthetic reference asks whether ideal overlap reaches three time units. A timely call is the first confirmation inside a qualifying interval. A call outside a qualifying interval is counted separately from a complete miss. A call on any shorter interval is extra. A withheld call on that shorter interval is quiet. The policy grid minimizes two counts, extra calls and misses plus outside calls. It gives equal weight to every row. A frontier marker indicates that no other setting improves one count without making the other worse.

The first panel crosses 15 integer delays from −7 to 7 with three B time constants (0, 1, 2), two phases (0, 0.5) and four noise seeds (0–3, radius 12). All 27 policies see the same 360 traces. The comparison selects high 60, low 55, dwell 3 from this panel. Its outcome is conditional on that selection.

The separate challenge uses 22 quarter-offset delays from −5.25 to 5.25 in half-unit steps, B time constants 0.5, 1.5 and 2.5, phases 0.25 and 0.75 and seeds 41–44. Noise radius is 16. A gains two score units and B loses three. Odd seeds mask B at tick 11. These changes deliberately combine effects. The gap is tied to seed, so this panel cannot isolate its causal effect. Use the outage sweep for a controlled gap comparison.

The alternative gains 23 timely calls from misses and eight from outside calls, while losing six timely calls. Eleven formerly quiet traces now produce an extra call and four extras become quiet. Keep the original policy as the comparison point. Neither panel provides a real-world error rate or an optimal threshold.

## Limits

Each trace has one pulse per channel and a finite 28-sample horizon in the comparison panels. Timing is idealized, drift is absent and disturbances repeat across scenarios. The fixed seeds support paired comparisons, not independent observations from a population. The Euler check covers aligned command edges and a unit time constant. The missing-data bounds assume any absent score from 0 to 100 is possible. No template, script or archive file from the team is required.
