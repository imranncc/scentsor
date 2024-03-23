import unittest
from .transitions import transitions, CHALLENGE


class PairedTests(unittest.TestCase):
    def test_swap(self):
        t=transitions(CHALLENGE[2],'bounded','unknown order')
        self.assertEqual(sum(t.values()),256)
        self.assertGreater(t['wrong','ambiguous'],0)
        self.assertEqual(t['correct','wrong'],0)

    def test_reversal(self):
        s=CHALLENGE[0]
        a=transitions(s,'bounded','exact')
        b=transitions(s,'exact','bounded')
        self.assertEqual(a,{(y,x):v for (x,y),v in b.items()})
