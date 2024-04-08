from unittest import TestCase
from .design import signatures,slots,separation
from .outages import clock_margin


class SharedOutageTests(TestCase):
    def test_distinct(self):
        for name in ('step','reverse','stair'):
            self.assertEqual(clock_margin(name,(0,1)), separation(signatures(name,slots((0,1))),1))

    def test_paired(self):
        for sites in ((2,6),(2,11),(0,2)):
            self.assertLessEqual(clock_margin('reverse',sites),separation(signatures('reverse',slots(sites)),1))

    def test_joint_failure_can_hide_both_distinctions(self):
        from .outages import remove_interval
        plan=((1,1),(1,3),(2,3))
        signals=[(0,0,0),(1,1,0)]
        self.assertEqual(separation(signals,1),1)
        self.assertEqual(remove_interval(plan,signals),0)
