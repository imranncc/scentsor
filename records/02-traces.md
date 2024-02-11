# 02 · Replay fictional traces and reject malformed samples

Proposed for the synthetic replay.

Reject clock skips. Renumbering would hide a gap and might join separate events. A blank score preserves the tick and resets the reader.

## Check

The edge fixture qualifies at tick 3. Zero dwell exits 2 without producing any output.

[Focused verification](02-traces.txt)
