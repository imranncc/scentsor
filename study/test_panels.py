import unittest
from .panels import REFERENCE, CHALLENGE, panel


class PanelTests(unittest.TestCase):
    def test_paired_paths(self):
        for scene in REFERENCE+CHALLENGE:
            self.assertEqual(len(set(p for p,_,_ in panel(scene))),256)

    def test_gap(self):
        for (p,x,r),(q,y,s) in zip(panel(CHALLENGE[0]),panel(CHALLENGE[1])):
            self.assertEqual((p,r),(q,s))
            self.assertEqual(x[:2]+(None,)+x[3:],y)
