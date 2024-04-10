from unittest import TestCase
from tempfile import TemporaryDirectory
from pathlib import Path
from .reproduce import write_bundle,compare_bundle


class ReproductionTests(TestCase):
    def test_preserve(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileExistsError):
                write_bundle(tmp)

    def test_drift(self):
        with TemporaryDirectory() as tmp:
            folder=Path(tmp)/'report'
            write_bundle(folder)
            self.assertEqual(compare_bundle(folder),[])
            (folder/'results.json').write_text('{}')
            self.assertEqual(compare_bundle(folder),['results.json'])
