# A signed feedback display

The internal gauge x follows the command u with negative feedback from pointer y. Screen z receives a compressed version of the pointer. All levels start at zero. Time is normalized.

    dx/dt = (u − x − f y) / a
    dy/dt = (x − y) / b
    dz/dt = (y / sqrt(1 + (k y)²) − z) / c

The three native state variables are nonconstant parameters with rate rules. No reactions, species or external projects are used. A signed reversal is allowed. At a held command the first two levels settle to u/(1+f). The static screen target is odd in y and its magnitude cannot exceed the magnitude of y. At f = k = 0 the first two levels recover the earlier serial gauge model. The screen now has its own persistence.

## Why the screen cannot establish order

Substitute x = y + b dy/dt into the first equation. The resulting pointer equation is

    ab y″ + (a+b) y′ + (1+f) y = u.

Both coefficients involving the lag pair are unchanged when a and b exchange positions. Initial y and its slope are zero. Identical commands therefore give identical pointers and, with the same initial screen and settings, identical screens. The internal gauge can differ because its reconstruction depends on b. Nonzero initial states or additional inputs could break that equivalence. This is a property of the invented model.

## Numerical experiment

The menu combines (0.5,2), (2,0.5), (1,1), (1,3) and (3,1) with f in {0,0.8} and k in {0,2}. Persistence c is 0.5. The three commands each have 12 unequal intervals over eight time units. Input definitions are separately encoded in protocol.py and runGrid.m. The CSV records end times and zero-based interval indices. Lines in the viewer join samples only.

Python integrates by fourth-order Runge–Kutta with 64 subdivisions per interval. The refinement study compares 8, 16, 32 and 64 subdivisions against 512 on four reversal trajectories. Native ode15s uses relative tolerance 1e−9 and absolute tolerance 1e−11. It restarts at command edges and carries all levels. This requires no explicit dependence on the absolute clock. The comparison checks row order, commands, settings and times before enforcing absolute errors below 2e−7. The second native solver checks a separate three-interval input. These tests can expose coding differences. They cannot prove a real instrument follows these equations.

## How a schedule earns its score

Each of the 20 settings predicts a vector of five readings. Compare every pair of settings by the largest absolute difference in corresponding entries. Losing the most informative single reading leaves the second largest difference. The design score is the smallest remaining distance among 190 pairs. SimBiology results are scored by explicit deletion of each slot in MATLAB. Python uses sorted differences. Their best margins agree to better than 2e−7.

A simultaneous screen and gauge sample counts as two readings. The separate clock-loss check removes all samples at a shared time. Its equality with the selected single-loss margins is empirical. The balanced design maximizes the minimum ratio to each of the three command-specific optima, with ties rounded to ten decimals and broken by index order. It is a post-analysis comparison. The fourth command changes the interval order and the input. No tuning used that fourth result.

## Noise and inference

A predicted value v fits observation w if w − v lies within a common offset plus independent error. For each measurement intersect [w − v − ε, w − v + ε] with the current offset interval. Start at [−B,B]. A nonempty intersection, allowing 1e−12 arithmetic slack, means the same offset can explain every present reading. Missing entries impose no restriction. The decoder enumerates all 20 settings. Truth labels are used only for scoring.

The 45 rows cross three commands, three schedules and five modes. Four deterministic seeds assign uniform noise in ±0.004 by physical slot. Each seed repeats across settings and schedules. One mode erases each of five slots in turn. Shared bias adds ±0.012 with either a matching bound or an assumed zero bound. Drift instead adds 0.003 times the endpoint index with the shared-offset decoder enabled. A seed is coupled to the sign of the offset. The 6,480 evaluations are paired stress cases, not independent draws from a population. Truth excluded overlaps other categories and must not be added to their totals.

Off-grid tests shift only a and use noiseless generated traces with the same ±0.004 decoder tolerance. They measure detection of a missing setting, not recovery of its exact value. Local sensitivities use central differences divided by twice the fractional perturbation. They describe one configuration. The separate interaction contrast is both changes minus each single change plus the unchanged output.
