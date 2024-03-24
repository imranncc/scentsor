from pathlib import Path
import unittest
from .explorer import render


class ExplorerTests(unittest.TestCase):
    def test_rebuild(self):
        self.assertEqual(render()+'\n', Path('examples/observability.html').read_text())

    def test_offline(self):
        page=render()
        for marker in ('https://','http://','localStorage','fetch(','/*PAYLOAD*/'):
            self.assertNotIn(marker,page)
