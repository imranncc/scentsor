# Hidden switches

[Open the local explorer](../examples/observability.html) · [Read the results table](../examples/observations.csv) · [Inspect the assumptions](Model.md)

**Two histories can produce the same display.** Switch A stays on for four ticks in one experiment. In another, A and B alternate. At equal response speeds the display reads 32, 43, 48 and 49 in both. Changing which switch moved is invisible to the sum.

1. Open the explorer locally and select **A faster**. Only one of the 256 histories now fits the first trace at full resolution.
2. Choose **Try a reversal**. The decoder returns one precise but wrong history because it assumes the faster switch is A.
3. Choose **unknown order**. Two explanations survive. Expand the list to see them. Select **gap** to remove a reading, then export the fictional scores.
4. In the last panel, compare the two-gauge display with the same display observed internally. The second gauge alone cannot tell which smoother comes first.

## Reproduce the study

Run these commands from the repository root. The checked environment used Python 3.14.2 and only its standard library. Chrome 159 was used for separate offline browser checks.

```sh
python3 -B -m study.history
python3 -B -m study.resolution
python3 -B -m study.solver
python3 -B -m study.identify
python3 -B -m study.evaluate
python3 -B -m study.transitions
python3 -B -m study.bridge
python3 -B -m unittest discover -s study -t . -v
python3 -B -m unittest
```

The [relay example](../examples/relay.csv) connects this study to [the existing timing demonstration](../README.md). The reader confirms at tick 3 even though the first four raw pairs never cross high together. If only the number of active switches survives, 16 histories fit that four-tick record. A timing rule and source identification answer different questions.

## What changed under challenge

Each row evaluates the same 256 possible four-tick histories. Bounded allows a three-point error in the background reference. Unknown order also admits a channel swap.

| Scene | Decoder | Correct unique | Wrong unique | Ambiguous | Inconsistent |
| --- | --- | ---: | ---: | ---: | ---: |
| Offset | Bounded | 256 | 0 | 0 | 0 |
| Offset | Unknown order | 16 | 0 | 240 | 0 |
| Missing third reading | Bounded | 17 | 0 | 239 | 0 |
| Reversed | Bounded | 16 | 240 | 0 | 0 |
| Reversed | Unknown order | 16 | 0 | 240 | 0 |
| Off grid | Bounded | 2 | 10 | 0 | 244 |

On reversal, all 240 wrong unique calls become ambiguities. The same caution sacrifices 240 correct unique calls on the offset scene. Off-grid behavior shows why a catalog needs an explicit rejection state. This finite census supplies no population accuracy estimate.

## Credit and limits

The original Scentsor concept was a team project. My documented presentation responsibility was to discuss results and limitations. This is an independent study of what a display can reveal about hidden inputs. The switch dynamics, scenarios, numerical checks and viewer use fictional quantities. They do not reproduce the team's simulation, experimental data or device behavior. No physical or clinical performance is claimed.

See [the execution guide](Runbook.md) and [per-change decisions and checks](records/).
