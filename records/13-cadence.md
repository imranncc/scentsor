# 13 · Compare sample count with elapsed waiting time

Proposed for the synthetic replay.

Use the span from first to current observation when the requirement is elapsed time. Counting samples is simpler but depends on cadence. Reject skew because the pair lacks one shared observation time.

## Check

At steps 0.25, 0.5, 1 and 2 the third reading occurs at 2.5, 3, 4 and 6. Three elapsed units give 5, 5, 5 and 6.

[Focused verification](13-cadence.txt)
