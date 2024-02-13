import unittest
from .history import count_trace, explanations, paths, partition


class HistoryTests(unittest.TestCase):
    def test_every_witness(self):
        groups = partition(paths(), count_trace)
        self.assertEqual(len(groups), 81)
        self.assertEqual(sum(len(g)>1 for g in groups.values()), 65)
        for key, group in groups.items():
            self.assertEqual(list(explanations(key)), group)
            self.assertEqual(len(group), 2**key.count(1))

    def test_endpoint(self):
        groups = partition(paths(), lambda p: count_trace(p)[-1])
        self.assertEqual(sorted(map(len, groups.values())), [64, 64, 128])
        with self.assertRaises(ValueError):
            explanations([3])
