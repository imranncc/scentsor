import unittest
from .identify import fits


class FitTests(unittest.TestCase):
    def test_order(self):
        self.assertEqual(fits((1,2)), [(1,2),(2,1)])
        self.assertEqual(fits((1,2),True),[(1,2)])

    def test_looser_evidence(self):
        start = fits((1,2),limit=0.1,horizon=1)
        self.assertGreater(len(start),2)
        self.assertTrue(set(fits((1,2),limit=0.1)) <= set(start))
