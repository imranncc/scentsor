import unittest
from .uncertainty import possible
from .display import readout
from .schema import Observation


class UncertaintyTests(unittest.TestCase):
    def test_reversal(self):
        rows = [Observation(i,v) for i,v in enumerate(readout('AB--',(0.5,2)))]
        self.assertEqual(set(possible(rows,[(0.5,2)])),{'AB--'})
        self.assertEqual(set(possible(rows,[(0.5,2),(2,0.5)])),{'AB--','BA--'})

    def test_multiple_settings_one_path(self):
        rows = [Observation(i,0) for i in range(4)]
        self.assertEqual(possible(rows,[(1,1),(2,2)]),{'----':{(1,1),(2,2)}})
