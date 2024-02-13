import unittest
from pathlib import Path
from diagnostics import dataset, render


class DiagnosticTests(unittest.TestCase):
    def test_panels(self):
        data = dataset()
        self.assertEqual(len(data['profiles']), 78)
        self.assertEqual([x['extra'] for x in data['checks'][1]], [33, 40])
        self.assertEqual([x['in_window'] for x in data['checks'][1]], [119, 144])
        self.assertEqual(len(data['grid']), 27)
        self.assertEqual(len(data['outages']), 44)

    def test_local_snapshot(self):
        page = render()
        self.assertEqual(page + '\n', Path('examples/lab.html').read_text())
        for key in ('/*DATA*/', 'https://', 'fetch(', 'localStorage', 'http://'):
            self.assertNotIn(key, page)
