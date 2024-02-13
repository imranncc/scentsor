import io
import unittest
from .schema import observations


class ObservationTests(unittest.TestCase):
    def test_blank(self):
        rows = observations(io.StringIO("tick,score\n0,0\n1,\n2,100"))
        self.assertEqual([r.value for r in rows], [0, None, 100])

    def test_leaks(self):
        for text in ["tick,score,truth\n0,50,A", "tick,score\n0,20\n0,30",
                     "tick,score\n0,101", "tick,score\n0,5,A", "tick,score"]:
            with self.assertRaises(ValueError):
                observations(io.StringIO(text))
