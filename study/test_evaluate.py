import unittest
from .evaluate import evaluate, outcomes, REFERENCE, CHALLENGE


class EvaluationTests(unittest.TestCase):
    def test_clean(self):
        rows=evaluate(REFERENCE[:1])
        self.assertEqual(rows[0]['correct'],256)
        self.assertEqual(rows[2]['correct'],16)
        self.assertTrue(all(r['wrong']==0 for r in rows))

    def test_known_bounds(self):
        for scene in CHALLENGE[:3]:
            self.assertTrue(all(path in found for path,found in outcomes(scene,'unknown order')))
