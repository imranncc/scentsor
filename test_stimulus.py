import unittest
from stimulus import Pulse, commands, overlap


class PulseTests(unittest.TestCase):
    def test_half_open(self):
        a, b = commands(6)
        self.assertEqual([a.active(t) for t in (7, 8, 13.5, 14)], [False, True, True, False])
        self.assertEqual(overlap(a, b), 0)
        self.assertEqual(overlap(a, Pulse(9, 0)), 0)
        self.assertEqual(overlap(a, Pulse(9, 2)), 2)

    def test_delay_symmetry(self):
        for i in range(-32, 33):
            self.assertEqual(overlap(*commands(i/4)), max(0, 6 - abs(i/4)))

    def test_invalid_clock(self):
        for t in (-1, True, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                Pulse(0, t)
        with self.assertRaises(ValueError):
            commands(-9)
