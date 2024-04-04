from unittest import TestCase
from .stress import DESIGNS,rank,panel,observe


class StressTests(TestCase):
    def test_frozen(self):
        self.assertEqual(rank(losses=0)[0][1],DESIGNS['intact'])
        self.assertEqual(rank(losses=1)[0][1],DESIGNS['erasure'])
        r=rank()
        self.assertEqual(sum(abs(v-r[0][0])<1e-12 for v,_ in r),44)

    def test_noise_pairing(self):
        a,_=observe('step','erasure',3,'bias',2,None)
        b,_=observe('step','late',3,'unmodelled',2,None)
        self.assertEqual(a[:3],b[:3])
        self.assertEqual(panel('reverse','erasure','loss')['excluded'],0)
        self.assertEqual(panel('reverse','erasure','bias')['excluded'],0)

    def test_priority_reversal(self):
        early=panel('reverse','erasure','loss')
        late=panel('reverse','late','loss')
        self.assertGreater(early['correct'],late['correct'])
        self.assertLess(panel('stair','erasure','loss')['correct'],panel('stair','late','loss')['correct'])
