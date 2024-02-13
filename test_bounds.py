import unittest
from itertools import product
from bounds import bounds
from reader import Frame, replay


class BoundsTests(unittest.TestCase):
    def test_against_completions(self):
        frames = [Frame(i, a, b) for i, (a, b) in enumerate(
            [(80, None), (None, 60), (60, 80), (None, None), (90, 90), (90, 90), (90, 90)])]
        paths = []
        for vals in product((0, 50, 51, 69, 70, 100), repeat=4):
            it = iter(vals)
            seq = [Frame(r.tick, *(v if v is not None else next(it) for v in (r.a, r.b))) for r in frames]
            paths.append([r.confirmed for r in replay(seq)])
        for i, row in enumerate(bounds(frames)):
            now = [p[i] for p in paths]
            ever = [any(p[:i+1]) for p in paths]
            self.assertEqual(tuple(vars(row).values()), (any(now), all(now), any(ever), all(ever)))

    def test_gap_is_not_absence(self):
        frames = [Frame(i, 80, b) for i, b in enumerate([80, None, 80, 0])]
        self.assertFalse(any(r.confirmed for r in replay(frames)))
        self.assertTrue(bounds(frames)[-1].ever_possible)
        self.assertFalse(bounds(frames)[-1].ever_certain)

    def test_past_event_survives_gap(self):
        window = bounds([Frame(i, a, a) for i, a in enumerate([85, 85, 85, None])])
        self.assertTrue(window[-1].ever_certain)
        self.assertFalse(window[-1].certain)
