# 15 · Compare threshold policies without weighting the two costs

Proposed for the synthetic replay.

Keep all nondominated alternatives instead of assigning an arbitrary price to a miss. Count an outside call as a lost timely window and keep ties visible.

## Check

All 27 policies receive 360 identical scenarios. A tied cost vector cannot dominate another. The default agrees with a direct replay.

[Focused verification](15-policies.txt)
