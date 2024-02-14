import unittest
from .censor import interval


class IntervalTests(unittest.TestCase):
    def test_brute_force(self):
        for lo,hi in ((0,0),(3,8),(20,20),(0,100)):
            found=[set() for _ in range(101)]
            for x in range(101):
                for a in range(lo,hi+1):
                    found[min(100,x+a)].add(x)
            for y,group in enumerate(found):
                bounds=interval(y,(lo,hi))
                self.assertEqual(group,set() if bounds is None else set(range(bounds[0],bounds[1]+1)))

    def test_missing(self):
        self.assertEqual(interval(None,(8,10)),(0,100))
        self.assertEqual(interval(100,(20,20)),(80,100))
