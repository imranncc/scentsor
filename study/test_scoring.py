import unittest
from .scoring import summarize


class ScoreTests(unittest.TestCase):
    def test_abstention(self):
        s=summarize([('A',set()),('A',{'A','B'})])
        self.assertEqual(s['coverage'],0)
        self.assertIsNone(s['precision'])

    def test_all_outcomes(self):
        s=summarize([('A',x) for x in [set(),{'A'},{'B'},{'A','B'}]])
        self.assertEqual((s['total'],s['coverage'],s['precision']),(4,0.5,0.5))
