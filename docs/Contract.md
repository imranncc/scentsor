# Reading a trace

Each UTF-8 CSV starts with `tick,a,b`. Ticks are consecutive decimal integers from zero. A score is a decimal integer from 0 to 100. Use no signs, leading zeros or spaces. Leave a score blank for a missing reading and keep its tick. A missing row would hide elapsed time, so the reader rejects that file. Use small fixtures that fit in memory.

| Input | State transition | Output |
| --- | --- | --- |
| Either field blank | Clear both latches and the count | gap |
| Inactive channel reaches high | Set that latch | active |
| Active channel reaches low or below | Clear that latch | inactive |
| Score strictly between thresholds | Preserve that channel's latch | prior state |

The raw column compares each current score with high. State combines the two latches into quiet, A, B or both. Run counts consecutive both states. Confirmed is 1 on each tick from the dwell boundary through the last shared tick. A non-overlap resets the count immediately. With dwell three the first tick counts as one, so confirmation takes two further ticks.

The CLI validates a complete file before writing any rows. Invalid data or policy exits with status 2. Low must be smaller than high, both within the score range. Dwell is a positive integer. The replay is linear in trace length and keeps its rows in memory. It assumes simultaneous sampling, with no interpolation or resampling.

The event audit reports inclusive bounds and the first qualifying tick. Raw pairs count all joint threshold crossings by sample within the interval. Longest raw counts the longest consecutive block. Raw confirmed requires that block to reach dwell anywhere in the completed interval, possibly after the held decision. This retrospective field cannot justify an earlier live call.
