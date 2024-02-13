import unittest
from reader import Frame
from sampling import Clock
from cadence import cadence, elapsed_hits


class CadenceTests(unittest.TestCase):
    def test_count_vs_span(self):
        self.assertEqual(list(cadence()), [(0.25, 2.5, 5), (0.5, 3, 5), (1, 4, 5), (2, 6, 6)])

    def test_gap_resets_span(self):
        trace = [Frame(i, 90, None if i == 2 else 90) for i in range(7)]
        self.assertEqual(list(elapsed_hits(trace, Clock(count=7), 3)), [6])
        with self.assertRaises(ValueError):
            list(elapsed_hits(trace, Clock(count=7, skew=0.1), 3))
