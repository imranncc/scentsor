"""Show what can be recovered after a two-channel replay is collapsed."""
from reader import replay
from .ambiguity import BITS
from .history import explanations


def evidence(frames):
    rows=replay(frames)
    if len(rows)!=4 or any(r.raw=='gap' for r in rows):
        raise ValueError("use four complete frames")
    symbols={'quiet':'-','A':'A','B':'B','both':'+'}
    raw=''.join(symbols[r.raw] for r in rows)
    trace=tuple(sum(BITS[c]) for c in raw)
    return dict(raw=raw, counts=trace, compatible=list(explanations(trace)),
                held=[r.frame.tick for r in rows if r.confirmed],
                raw_joint=raw.count('+'))


if __name__=='__main__':
    from traces import load
    with open('examples/relay.csv') as f:
        print(evidence(load(f)[:4]))
