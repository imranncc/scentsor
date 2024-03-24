# Two observation problems

## Parallel lamps

The hidden alphabet is −, A, B and +, meaning neither, just A, just B or both. In files, − uses the ASCII hyphen. Commands take effect at the start of a tick and observations occur at its end. Tick 0 in a CSV is the first completed interval. Both normalized lamp levels start at zero. With held input u, level x and time constant a, the new level after time h is

    x_next = u + (x − u) exp(−h/a)

A zero time constant takes the input immediately. The displayed score is the sum of the two levels multiplied by 50 and rounded half up once. Only the panel experiments add ambient light afterward. Identical lag preserves symmetry because addition removes the channel labels. Unequal lag can expose a difference, conditional on calibration and resolution. The resolution sweep groups integer scores by floor division. Bucket 100 remains distinct when width is 50. Only nested bucket widths guarantee that collisions cannot decrease.

There are 256 ordered four-tick paths. A count-only observer has three possible readings per tick and therefore 81 histories. The 16 histories with no single-active tick are unique. An observation containing k single-active ticks allows exactly 2^k switch histories. Endpoint-only counts give classes of size 64, 128 and 64. These counts refer to ideal counts, separate from the rounded lagged display.

The optional parity lamp is a separate binary illustration. Losing one labelled reading is recoverable with known erasure position. A single bit flip contradicts parity, but does not identify the erroneous bit. Two flips can mimic a valid code. The probe search checks all subsets in increasing size for at most four ticks and assumes perfect extra readings.

## Two gauges in series

A separate experiment drives an internal gauge x toward u and a visible gauge y toward x. Their rates of change are (u − x)/a and (x − y)/b. Both start at zero. The visible update is

    y_next = u + (y − u) exp(−h/b) + (x − u) K
    K = a [exp(−h/a) − exp(−h/b)] / (a − b)

For equal time constants K becomes (h/b) exp(−h/b). The implementation uses expm1 near equality. The independent midpoint approximation integrates the two rate equations directly, with command edges aligned to integer times. The error table takes the largest absolute error across both gauges at tick boundaries. The tested lags are positive and moderate. No claim extends to stiff regimes, arbitrary parameter extremes or off-grid switching.

Swapping the order of two linear smoothers leaves their final output unchanged from zero initial conditions. The fit exercise enumerates 16 ordered pairs from 0.5, 1, 2 and 4. It checks eight ticks at absolute tolerance 1e−10. Only observing the internal gauge separates (1,2) from (2,1) in that comparison. The settling utility instead checks a finite suffix within a chosen band. It cannot certify future stability.

## Observation contract and scoring

Only tick and score appear in a downloaded CSV. A blank score denotes an erasure. The experiment supplies reference readings separately. The hidden path stays in the simulation and evaluation code. The browser includes the full invented library for inspection. It is not a secure blind trial.

The calibration menu assumes A lag 0.5 and B lag 2, or either ordering. An ideal score x is recorded as min(100, x + ambient). For known ambient bounds [L,H], an unsaturated observation v allows scores from max(0,v−H) to v−L. At saturation, the upper endpoint becomes 100. A blank permits all scores. An impossible interval rejects every path. The same ordering must explain every tick. Multiple settings explaining a single path still count as one path.

| Family | Ambient | Reference | Variation |
| --- | --- | --- | --- |
| Clean | 0 | 0 | Known order |
| Fixed | 8 | 8 | Constant offset |
| Drift | 2,5,8,11 | Same | Changing light |
| Offset | 4,8,12,16 | 7,10,10,13 | Mismatched reference |
| Gap | As offset | As offset | Hide tick 2 |
| Reversed | As offset | As offset | Lag pair (2,0.5) |
| Off grid | As offset | As offset | Lag pair (1,3) |

All families reuse the same 256 commands. The four challenges change observation conditions. No parameters were learned from these rows. Coverage is unique answers divided by cases. Precision among unique answers is undefined when none are returned. An ambiguous set may omit the truth under misspecification. Report contradictions and ambiguities separately. The exhaustive path search grows as 4^n and is deliberately bounded to short traces.
