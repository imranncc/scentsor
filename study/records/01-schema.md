# 01 · Reject hidden labels and broken observation clocks

Proposed for the fictional switch study.

Restrict exported rows to tick and score. Keeping truth beside a score would simplify debugging but risks leaking the answer to a decoder.

## Observable check

The parser preserves a missing score and rejects duplicate ticks, extra columns and 101.

[Verification](01-schema.txt)
