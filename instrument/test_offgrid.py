from unittest import TestCase
from .offgrid import displaced,census


class OffGridTests(TestCase):
    def test_zero_shift(self):
        for i in range(20):
            self.assertIn(i,displaced('step','erasure',i,0))

    def test_detection_limit(self):
        rows=list(census())
        self.assertTrue(all(r['unique']+r['reject']+r['ambiguous']==20 for r in rows))
        self.assertGreater(rows[0]['unique'],0)
        self.assertGreater(rows[3]['reject'],rows[0]['reject'])
