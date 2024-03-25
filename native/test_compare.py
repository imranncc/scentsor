import io
import unittest
from pathlib import Path
from .compare import compare


class NativeTests(unittest.TestCase):
    def setUp(self):
        self.data = Path('native/native.csv').read_text()

    def test_verified_export(self):
        errors = compare(io.StringIO(self.data))
        self.assertEqual(len(errors),4)
        self.assertLess(max(errors.values()),2e-7)

    def test_reject_bad_rows(self):
        lines = self.data.splitlines()
        for bad in (lines[:-1],lines+[lines[1]],lines[:1]+lines[2:4]+lines[1:2]+lines[4:]):
            with self.assertRaises(ValueError):
                compare(io.StringIO('\n'.join(bad)))

    def test_nonfinite_and_wrong_state(self):
        for value in ('NaN','Inf','0.1'):
            lines = self.data.splitlines()
            row = lines[1].split(',')
            row[8] = value
            lines[1] = ','.join(row)
            with self.assertRaises(ValueError):
                compare(io.StringIO('\n'.join(lines)))
