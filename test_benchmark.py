import unittest
from benchmark import trials, counts, score, Trial
from reader import Frame, Policy


class BenchmarkTests(unittest.TestCase):
    def test_clean_reference(self):
        batch = [x for x in trials() if x.lag == 0]
        self.assertEqual(counts(batch), dict(in_window=56, quiet=64, miss=0, extra=0, outside=0))
        self.assertEqual(counts(batch, Policy(dwell=1))['extra'], 32)

    def test_end_excluded(self):
        def trace(i):
            return Trial(0, 0, 0, 0, tuple(Frame(j, 90 if j >= i else 0, 90) for j in range(20)))
        self.assertEqual(score(trace(11)), "in_window")
        self.assertEqual(score(trace(12)), "outside")
        self.assertEqual(score(trace(18)), "miss")

    def test_denominators(self):
        results = counts(trials())
        self.assertEqual(sum(results.values()), 360)
        self.assertEqual(results['extra'] + results['quiet'], 192)
