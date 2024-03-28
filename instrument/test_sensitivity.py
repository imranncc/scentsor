from unittest import TestCase
from .sensitivity import gradient, interaction


class EffectTests(TestCase):
    def test_direction(self):
        self.assertTrue(all(r[:2]==(0,0) for r in gradient('compression')))
        self.assertLess(gradient('feedback')[2][1],0)
        self.assertGreater(max(map(abs,interaction('step'))),0.02)

    def test_refine(self):
        for field in ('a','b','feedback','compression','persistence'):
            for x,y in zip(gradient(field),gradient(field,0.005)):
                self.assertLess(max(abs(a-b) for a,b in zip(x,y)),0.0002)
