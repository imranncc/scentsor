from unittest import TestCase
from .protocol import MENU,COMMANDS,schedule,Segment,Settings


class ProtocolTests(TestCase):
    def test_grid(self):
        self.assertEqual(len(set(MENU)),20)
        for name in COMMANDS:
            self.assertEqual(sum(s.width for s in schedule(name)),8)
        self.assertLess(min(s.command for s in schedule('reverse')),0)

    def test_invalid(self):
        for d in (0,float('nan'),True,3):
            with self.assertRaises(ValueError):
                Segment(d,0)
        with self.assertRaises(ValueError):
            Settings(1,1,-1,0)
