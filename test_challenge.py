import unittest
from benchmark import trials, counts
from challenge import challenge, transitions, BASE, ALTERNATE


class ChallengeTests(unittest.TestCase):
    def test_separate_axes(self):
        old, new = list(trials()), list(challenge())
        self.assertEqual(len(new), 528)
        for key in ('delay', 'lag', 'phase', 'seed'):
            self.assertTrue({getattr(t, key) for t in old}.isdisjoint(getattr(t, key) for t in new))
        self.assertEqual(sum(t.frames[11].b is None for t in new), 264)

    def test_transition_margins(self):
        panel = list(challenge())
        pairs = transitions(panel)
        for col, p in enumerate((BASE, ALTERNATE)):
            for label, n in counts(panel, p).items():
                self.assertEqual(n, sum(v for k,v in pairs.items() if k[col] == label))
