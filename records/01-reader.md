# 01 · Track consecutive overlap on a shared clock

Proposed for the synthetic replay.

Use hysteresis to tolerate dips. A raw cutoff releases faster but flickers near the boundary. Keep raw state visible because memory can prolong a pair.

## Check

At 70 enter, at 51 hold, at 50 release. All 256 binary traces agree with the rolling window.

[Focused verification](01-reader.txt)
