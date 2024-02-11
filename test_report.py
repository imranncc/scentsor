import unittest
from pathlib import Path
from report import render


class ReportTests(unittest.TestCase):
    def test_snapshot(self):
        page = render()
        self.assertEqual(Path("examples/review.html").read_text(), page + "\n")
        self.assertEqual(page.count("<svg "), 10)
        self.assertEqual(page.count("background:rgba"), 90)
        self.assertEqual(page.count("<details open>"), 2)
        self.assertIn("One tick late <small>No confirmation", page)
        self.assertNotIn("http", page)
        self.assertNotIn("<script", page)
