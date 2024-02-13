import unittest
from .decoder import BITS, lamps, decode


class LampTests(unittest.TestCase):
    def test_erasure(self):
        for s in BITS:
            for parity in (False, True):
                code = lamps(s, parity)
                for i in range(len(code)):
                    found = decode(code[:i]+(None,)+code[i+1:])
                    self.assertIn(s, found)
                    self.assertEqual(len(found), 1 if parity else 2)

    def test_flips(self):
        for s in BITS:
            code = lamps(s)
            for i in range(3):
                self.assertFalse(decode(code[:i]+(1-code[i],)+code[i+1:]))
        self.assertEqual(decode((None, None)), set(BITS))
        self.assertEqual(decode((1, 1, 0)), {'+'})
