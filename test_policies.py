import unittest
from policies import compare, dominates
from reader import Policy
from benchmark import trials, counts


class PolicyTests(unittest.TestCase):
    def test_ties_and_tradeoffs(self):
        def row(miss, outside, extra):
            return dict(miss=miss, outside=outside, extra=extra)
        a = row(1, 2, 0)
        self.assertFalse(dominates(a, row(3, 0, 0)))
        self.assertFalse(dominates(a, row(0, 0, 1)))
        self.assertTrue(dominates(a, row(2, 2, 0)))

    def test_reuse_generator(self):
        grid = compare(trials())
        self.assertEqual(len(grid), 27)
        self.assertTrue(all(sum(row.values()) == 360 for _, row, _ in grid))
        self.assertEqual(next(row for p, row, _ in grid if p == Policy()), counts(trials()))
        self.assertTrue(any(keep for _, _, keep in grid))
        self.assertTrue(any(not keep for _, _, keep in grid))
