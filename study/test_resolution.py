import unittest
from .resolution import resolution


class ResolutionTests(unittest.TestCase):
    def test_reference(self):
        rows = list(resolution())
        self.assertEqual(len(rows),15)
        self.assertEqual(rows[0][2:], (81,16,(6**4-256)//2))
        self.assertGreater(rows[10][2], rows[5][2])

    def test_nested_buckets(self):
        data = {(lag,k):pairs for lag,k,_,_,pairs in resolution()}
        for (lag,k), pairs in data.items():
            for j in (5,10,25,50):
                if j%k == 0:
                    self.assertLessEqual(pairs,data[lag,j])
