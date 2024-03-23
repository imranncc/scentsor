import unittest
from traces import load
from reader import Frame
from .bridge import evidence


class BridgeTests(unittest.TestCase):
    def test_relay(self):
        with open('examples/relay.csv') as f:
            result=evidence(load(f)[:4])
        self.assertEqual((result['raw'],result['held'],result['raw_joint']),('ABBB',[3],0))
        self.assertEqual(len(result['compatible']),16)

    def test_gap(self):
        with self.assertRaises(ValueError):
            evidence([Frame(i,90,None) for i in range(4)])
