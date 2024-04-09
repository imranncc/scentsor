from unittest import TestCase
from .viewer import HERE,page


class ViewerTests(TestCase):
    def test_offline(self):
        source=page()
        for keyword in ('/*GRID*/','https://','http://','fetch(','localStorage'):
            self.assertNotIn(keyword,source)

    def test_rebuild(self):
        self.assertEqual(page()+'\n',(HERE.parent/'examples/instrument.html').read_text())
