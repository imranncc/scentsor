import unittest
from faults import disturb
from reader import Frame


class FaultTests(unittest.TestCase):
    def setUp(self):
        self.frames = [Frame(i, 50, 50) for i in range(10)]

    def test_pairing(self):
        a = disturb(self.frames, 11, 8)
        b = disturb(self.frames, 11, 8, missing=[(3, 'a')])
        self.assertEqual(a[:3]+a[4:], b[:3]+b[4:])
        self.assertEqual(a[3].b, b[3].b)
        self.assertIsNone(b[3].a)
        self.assertNotEqual(a, disturb(self.frames, 12, 8))

    def test_clamp_and_preserve(self):
        self.assertEqual(disturb([Frame(0, 50, 50)], bias=(-80, 80)), [Frame(0, 0, 100)])
        self.assertEqual(disturb([Frame(0, None, None)], radius=10), [Frame(0, None, None)])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            disturb(self.frames, missing=[(10, 'a')])
