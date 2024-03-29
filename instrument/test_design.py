from unittest import TestCase
from .design import rank,slots,signatures,separation,SCREEN


class DesignTests(TestCase):
    def test_erasure_oracle(self):
        matrix=signatures('reverse',slots((0,6)))
        brute=min(separation([row[:i]+row[i+1:] for row in matrix]) for i in range(5))
        self.assertEqual(separation(matrix,1),brute)

    def test_all_pairs(self):
        ranked=rank()
        self.assertEqual(len(set(pair for _,pair in ranked)),66)
        self.assertGreater(ranked[0][0],ranked[-1][0])
        self.assertLess(separation(signatures('reverse',SCREEN)),1e-8)
