import json
from pathlib import Path
import unittest
from .report import report, export


class StudyReportTests(unittest.TestCase):
    def test_rebuild(self):
        data=report()
        self.assertEqual(json.dumps(data,indent=2)+'\n',Path('examples/observations.json').read_text())
        self.assertEqual(export(data['policies']),Path('examples/observations.csv').read_text())

    def test_invariants(self):
        data=json.loads(Path('examples/observations.json').read_text())
        self.assertEqual(len(data['policies']),21)
        for row in data['policies']:
            self.assertEqual(sum(row[k] for k in ('correct','wrong','ambiguous','inconsistent')),256)
        self.assertIn(dict(before='wrong',after='ambiguous',number=240),data['transitions']['reversed'])
