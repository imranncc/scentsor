import json
import csv
from unittest import TestCase
from .evidence import ROOT,render


class EvidenceTests(TestCase):
    def test_snapshot(self):
        actual=json.loads(render())
        saved=json.loads((ROOT/'results.json').read_text())
        # Keep the review useful across systems with minor math-library drift.
        def compare(a,b):
            if isinstance(a,float):
                self.assertAlmostEqual(a,b,places=10)
            elif isinstance(a,list):
                self.assertEqual(len(a),len(b))
                for x,y in zip(a,b):
                    compare(x,y)
            elif isinstance(a,dict):
                self.assertEqual(set(a),set(b))
                for k in a:
                    compare(a[k],b[k])
            else:
                self.assertEqual(a,b)
        compare(actual,saved)

    def test_totals(self):
        data=json.loads((ROOT/'results.json').read_text())['challenge']
        with (ROOT/'challenge.csv').open() as f:
            self.assertEqual(list(csv.DictReader(f)),[{k:str(v) for k,v in r.items()} for r in data])
        self.assertEqual(sum(row['total'] for row in data),6480)
        self.assertEqual(len(data),45)
        self.assertTrue(all(sum(row[k] for k in ('correct','wrong','ambiguous','reject'))==row['total'] for row in data))
