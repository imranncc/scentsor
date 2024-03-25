# 36 · Bound integration drift through step refinement

Proposed for the feedback display study.

Refine inside each command interval. An evenly spaced grid that straddles a switch could confuse input timing error with solver error.

## Observable check

Across four reversal settings, 64 subdivisions keep maximum error below 1e-7 against 512. The final refinement ratio is between 13 and 20.

[Verification](36-convergence.txt)
