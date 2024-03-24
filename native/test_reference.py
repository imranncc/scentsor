import unittest
from pathlib import Path
from math import exp
from .reference import render, rows


class ReferenceTests(unittest.TestCase):
    def test_fixed_export(self):
        self.assertEqual(render(), Path('native/reference.csv').read_text())
        self.assertEqual(len(list(rows())), 64)

    def test_analytic_and_symmetry(self):
        by_key = {(r[0],r[1]):r[7:] for r in rows()}
        self.assertAlmostEqual(by_key['repeat',0][1], 1-2*exp(-1), places=12)
        for tick in range(8):
            self.assertAlmostEqual(by_key['pulse',tick][1],by_key['reverse',tick][1])
            self.assertEqual(by_key['relay',tick][2:],by_key['mirror',tick][2:][::-1])
            self.assertEqual(by_key['idle',tick],(0,0,0,0))
