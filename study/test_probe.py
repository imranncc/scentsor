import unittest
from .history import paths,explanations
from .probe import distinguish


class ProbeTests(unittest.TestCase):
    def test_count_witnesses(self):
        for trace in ((0,0,0,0),(1,1,1,1),(1,0,1,2)):
            probes=distinguish(explanations(trace))
            self.assertEqual(len(probes),trace.count(1))
            self.assertEqual({i for i,_ in probes},{i for i,x in enumerate(trace) if x==1})

    def test_no_observations(self):
        subset = distinguish(paths())
        self.assertIsNotNone(subset)
        self.assertEqual(len(subset),8)
        with self.assertRaises(ValueError):
            distinguish([])
