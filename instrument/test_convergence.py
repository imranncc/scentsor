from unittest import TestCase
from .convergence import refinement


class RefinementTests(TestCase):
    def test_order(self):
        values={(i,n):e for i,n,e in refinement()}
        self.assertEqual(len(values),16)
        for i in [0,3,11,19]:
            self.assertTrue(13<values[i,32]/values[i,64]<20)
            self.assertLess(values[i,64],1e-7)
