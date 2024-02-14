import unittest
from .settling import stability


class StabilityTests(unittest.TestCase):
    def test_excursion(self):
        self.assertEqual(stability([0,50,50,60,49,50],50,1,2),(1,3,4))
        self.assertEqual(stability([0,50,50,60,49],50,1,2),(1,3,None))

    def test_gap(self):
        self.assertEqual(stability([50,None,50],50,0,2),(0,1,None))
        self.assertEqual(stability([50,50],50,0,2),(0,None,0))
