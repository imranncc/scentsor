from unittest import TestCase
from io import StringIO
from pathlib import Path
from .parity import verify


class GridTests(TestCase):
    text=Path(__file__).with_name('grid.csv').read_text()

    def test_full_grid(self):
        self.assertLess(max(verify(StringIO(self.text)).values()),2e-7)

    def test_faults(self):
        for col,value in [(2,'3'),(7,'8'),(9,'1'),(10,'nan'),(12,'0.99')]:
            lines=self.text.splitlines()
            row=lines[1].split(',')
            row[col]=value
            lines[1]=','.join(row)
            with self.assertRaises(ValueError):
                verify(StringIO('\n'.join(lines)))
