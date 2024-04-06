from unittest import TestCase
from .transfer import compromise,holdout,COMMANDS,rank


class TransferTests(TestCase):
    def test_relative_floor(self):
        value,pair=compromise()[0]
        ratios=[]
        for name in COMMANDS:
            board=rank(name)
            ratios.append(next(v for v,p in board if p==pair)/board[0][0])
        self.assertAlmostEqual(min(ratios),value)
        self.assertTrue(0<value<=1)

    def test_separate_input(self):
        rows=holdout()
        self.assertEqual(len(rows),4)
        self.assertTrue(all(row['margin']>=0 for row in rows))

        self.assertAlmostEqual(max(r['margin'] for r in rows),min(r['margin'] for r in rows),places=10)
