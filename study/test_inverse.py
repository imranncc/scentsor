import unittest
from .inverse import compatible, Observation
from .display import readout


class InverseTests(unittest.TestCase):
    def test_ambiguity(self):
        rows = [Observation(i,v) for i,v in enumerate(readout('ABAB'))]
        self.assertEqual(len(compatible(rows)),16)
        self.assertIn('AAAA',compatible(rows))
        self.assertEqual(compatible([Observation(0,100)]), [])

    def test_tolerance(self):
        self.assertEqual(compatible([Observation(0,49)], (0,0), 1), ['A','B'])
        self.assertEqual(len(compatible([Observation(0,None)])), 4)
