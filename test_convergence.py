import unittest
from math import exp
from convergence import error


class ConvergenceTests(unittest.TestCase):
    def test_coarse_overshoot(self):
        self.assertAlmostEqual(error(1), 70 * exp(-1), places=10)
        with self.assertRaises(ValueError):
            error(0)

    def test_first_order(self):
        errors = [error(n) for n in (16, 32, 64, 128)]
        for prev, now in zip(errors, errors[1:]):
            self.assertTrue(1.9 < prev / now < 2.1)
        self.assertLess(errors[-1], 0.11)
