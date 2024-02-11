import unittest
from sweep import sweep


class SweepTests(unittest.TestCase):
    def test_intersection(self):
        rows = list(sweep())
        self.assertEqual(len(set((d, offset) for d, offset, *_ in rows)), 90)
        for dwell, delay, count, first in rows:
            start = max(7, 7 + delay)
            end = min(13, 13 + delay)
            expected = list(range(start + dwell - 1, end))
            self.assertEqual((count, first), (len(expected), expected[0] if expected else None))

    def test_policy_cost(self):
        self.assertEqual([sum(bool(n) for d, _, n, _ in sweep() if d == k)
                          for k in range(1, 7)], [11, 9, 7, 5, 3, 1])
