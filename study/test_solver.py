import unittest
from .solver import residual


class SolverTests(unittest.TestCase):
    def test_convergence(self):
        for lag in ((1,1),(1,2),(2,1)):
            self.assertLess(residual(64,lag),0.0001)
            self.assertTrue(3.8 < residual(32,lag)/residual(64,lag) < 4.3)

    def test_resolution(self):
        with self.assertRaises(ValueError):
            residual(0,(1,2))
