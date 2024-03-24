"""Generate exact end-of-interval references from the existing Python study."""
import csv
import io
from study.cascade import simulate
from study.display import channels
from study.ambiguity import BITS

CASES = (
    ('hold', 'AAAAAAAA', 1, 2, 1),
    ('pulse', 'AA-A----', 1, 2, 1),
    ('reverse', 'AA-A----', 2, 1, 1),
    ('repeat', 'AA-A----', 1, 1, 1),
    ('relay', 'ABAB+---', 0.5, 2, 1),
    ('mirror', 'BABA+---', 2, 0.5, 1),
    ('fast', '-A+BBA--', 0.5, 1, 0.25),
    ('idle', '--------', 1, 1, 1),
)
FIELDS = 'scenario tick dt lagA lagB switchA switchB gauge needle lampA lampB'.split()


def rows():
    for name, path, a, b, dt in CASES:
        bits = [BITS[c] for c in path]
        serial = simulate([u for u, _ in bits], (a, b), dt)
        parallel = channels(path, (a, b), dt)
        for tick, (switches, pair, lamps) in enumerate(zip(bits, serial, parallel)):
            yield (name, tick, dt, a, b, *switches, *pair, *lamps)


def render():
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator='\n')
    out.writerow(FIELDS)
    out.writerows(rows())
    return buf.getvalue()


if __name__ == '__main__':
    print(render(), end='')
