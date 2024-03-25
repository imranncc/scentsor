from unittest import TestCase
from study.cascade import advance
from .protocol import MENU, Segment, schedule
from .dynamics import integrate


class DynamicsTests(TestCase):
    def test_prior_limit(self):
        cmd = schedule('reverse')
        s = (0,0)
        for step,(_,x,y,_) in zip(cmd,integrate(MENU[0],cmd)):
            s=advance(s,step.command,step.width,(0.5,2))
            self.assertLess(max(abs(x-s[0]),abs(y-s[1])),1e-7)

    def test_sign_symmetry(self):
        cmd = schedule('stair')
        neg = [Segment(s.width,-s.command) for s in cmd]
        for a,b in zip(integrate(MENU[3],cmd),integrate(MENU[3],neg)):
            self.assertEqual(a[1:],tuple(-v for v in b[1:]))

    def test_independent_channels(self):
        a,b = [list(integrate(p,schedule('step'))) for p in MENU[2:4]]
        self.assertEqual([v[:3] for v in a],[v[:3] for v in b])
        self.assertLess(b[4][3],a[4][3])
