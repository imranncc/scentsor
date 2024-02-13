import unittest
from outages import outages


class OutageTests(unittest.TestCase):
    def test_clean_subintervals(self):
        rows = list(outages())
        self.assertEqual(len(rows), 44)
        for width, start, first, possible, certain in rows:
            good = set(range(8, 14)) - set(range(start, start + width))
            ends = [i for i in range(10, 14) if {i-2, i-1, i} <= good]
            self.assertEqual((first, possible, certain), (min(ends, default=None), True, bool(ends)))

    def test_same_width_different_outcome(self):
        firsts = {(w, s): f for w, s, f, *_ in outages()}
        self.assertEqual([firsts[2, s] for s in (8, 10, 12)], [12, None, 10])
