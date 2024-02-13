# 11 · Bound decisions over every possible missing score

Proposed for the synthetic replay.

Keep distinct reachable latch and streak states instead of filling a gap with zero. State merging limits growth but the uncertainty range can remain wide. This analysis stays separate from the live reader.

## Check

Every prefix agrees with 1,296 completed traces. A possible earlier call can survive even when no call is possible now.

[Focused verification](11-bounds.txt)
