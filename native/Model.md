# How the native model works

The four state variables are nonconstant model parameters with explicit rate rules. There are no species, reactions, doses or private files. The model uses a normalized clock and dimensionless scores. All four states start at zero.

| State | Follows | Smoothing time |
| --- | --- | --- |
| gauge | switch A | lag A |
| needle | gauge | lag B |
| lamp A | switch A | lag A |
| lamp B | switch B | lag B |

Each state changes at the difference between its target and current value divided by its smoothing time. Gauge and lamp A deliberately share a response. The needle sees the gauge in series, while the parallel lamps see separate commands. Compare the independent closed form in [the Python equations](../study/Model.md). Native checks cover positive time constants. Instant switching remains a separate Python limit.

The driver copies the template, advances the solver over one constant-command interval, then carries all four terminal levels to the next interval. Each local integration restarts at time zero. This is valid for these autonomous equations with explicit held inputs. An absolute-time event or a clock-dependent rule would require another driver. Tick zero labels the first completed interval. Elapsed time is (tick + 1) times dt.

## Eight experiments

− is idle, + activates both switches. A and B select individual inputs. The CSV uses separate numeric switch columns.

| Scenario | Commands | Lag A, B | dt | Check |
| --- | --- | --- | --- | --- |
| hold | AAAAAAAA | 1, 2 | 1 | Approach to a steady command |
| pulse | AA−A−−−− | 1, 2 | 1 | Memory across the interruption |
| reverse | AA−A−−−− | 2, 1 | 1 | Same needle, different hidden gauge |
| repeat | AA−A−−−− | 1, 1 | 1 | Coincident smoothing times |
| relay | ABAB+−−− | 0.5, 2 | 1 | Alternating channels |
| mirror | BABA+−−− | 2, 0.5 | 1 | Exchanged lamp trajectories |
| fast | −A+BBA−− | 0.5, 1 | 0.25 | Short command intervals |
| idle | −−−−−−−− | 1, 1 | 1 | No residual state between runs |

The MATLAB panel defines commands directly. Python generates its own reference from the existing analytic study. Both comparators reject schema, row and input mismatches before comparing 256 state values. A result must have finite absolute error strictly below 2 × 10⁻⁷. The default integrator is ode15s with absolute tolerance 10⁻¹¹ and relative tolerance 10⁻⁹. The comparison limit allows accumulated integration error and CSV rounding while remaining well below the inserted 10⁻⁴ fault. These tolerances concern software agreement only.

The pulse peak check uses equal smoothing times of one. After switch-off the stationary point is at 1 + 1/(e − 1), approximately 1.582. The 20-sample grid resolves the nearest peak to within half a grid interval. This separate test distinguishes agreement at recorded boundaries from accuracy of a sampled maximum. The solver comparison also exercises ode45 at three lag pairs. Agreement on these inputs gives no guarantee for arbitrary time scales or new models.
