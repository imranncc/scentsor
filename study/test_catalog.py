import unittest
from .catalog import library, candidates
from .censor import interval


class CatalogTests(unittest.TestCase):
    def test_recovery(self):
        index=library([(0.5,2)])
        for p,t in index:
            bounds=[interval(min(100,x+8),(5,9)) for x in t]
            self.assertIn(p,candidates(index,bounds))

    def test_contradiction(self):
        index=library([(0,0),(1,1)])
        self.assertFalse(candidates(index,[None]*4))
        self.assertEqual(len(candidates(index,[(0,100)]*4)),256)
        with self.assertRaises(ValueError):
            candidates(index,[(0,100)])
