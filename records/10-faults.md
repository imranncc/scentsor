# 10 · Keep perturbations paired across missing readings

Proposed for the synthetic replay.

Draw both noise values before masking. Skipping a draw at a missing value would change later samples and confound comparisons. Clamp after applying offsets.

## Check

Masking A at tick 3 preserves B and every later score. Extreme offsets clip to zero and 100.

[Focused verification](10-faults.txt)
