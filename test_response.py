import unittest
from math import log
from response import level
from stimulus import Pulse


class DisplayTests(unittest.TestCase):
    def test_half_life(self):
        p = Pulse(2, 1)
        self.assertAlmostEqual(level(p, 3, 1/log(2)), 50, places=11)
        self.assertAlmostEqual(level(p, 4, 1/log(2)), 32.5, places=11)

    def test_instant_and_slow(self):
        p = Pulse(2, 3)
        self.assertEqual([level(p, t, 0) for t in (1, 2, 5)], [15, 85, 15])
        self.assertEqual(level(p, 2, 1), 15)
        self.assertGreater(level(p, 5, 1), level(p, 5, 4))
        self.assertAlmostEqual(level(p, 5, 1), level(p, 5 + 1e-10, 1), places=7)

    def test_limit(self):
        self.assertEqual(level(Pulse(3, 0), 5, 1), 15)
        for v in (-1, float("nan")):
            with self.assertRaises(ValueError):
                level(Pulse(0, 1), 1, v)
