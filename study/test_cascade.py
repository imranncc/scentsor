from math import exp
import unittest
from .cascade import advance, simulate


class CascadeTests(unittest.TestCase):
    def test_coincident_poles(self):
        for b in (1,1+1e-10,1-1e-10):
            x,y = advance((0,0),1,1,(1,b))
            self.assertAlmostEqual(x,1-exp(-1))
            self.assertAlmostEqual(y,1-2*exp(-1))

    def test_step_composition(self):
        for lag in [(1,2),(2,1),(1,1)]:
            actual = list(simulate([1,1,0,0],lag,0.5))[-1]
            for x,y in zip(actual,list(simulate([1,0],lag))[-1]):
                self.assertAlmostEqual(x,y,places=12)
