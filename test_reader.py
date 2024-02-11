import unittest
from itertools import product
from reader import Frame, Policy, replay


class ReaderTests(unittest.TestCase):
    def test_truth_table(self):
        for a, b, state in [(0, 0, "quiet"), (70, 0, "A"), (0, 70, "B"), (70, 70, "both")]:
            r = replay([Frame(0, a, b)], Policy(dwell=1))[0]
            self.assertEqual((r.raw, r.state, r.confirmed), (state, state, state == "both"))

    def test_edges_and_latency(self):
        rows = replay(Frame(i, a, 90) for i, a in enumerate([69, 70, 51, 60, 50, 69]))
        self.assertEqual([r.run for r in rows], [0, 1, 2, 3, 0, 0])
        self.assertEqual([r.frame.tick for r in rows if r.confirmed], [3])
        self.assertEqual(rows[3].raw, "B")

    def test_missing_resets_both(self):
        for gap in [(None, 90), (90, None), (None, None)]:
            pairs = [(80, 80)] * 2 + [gap, (60, 60), (80, 80)]
            rows = replay(Frame(i, *p) for i, p in enumerate(pairs))
            self.assertEqual([r.state for r in rows[2:]], ["gap", "quiet", "both"])
            self.assertEqual(rows[-1].run, 1)

    def test_clock(self):
        for ticks in [[], [1], [0, 0], [0, 2], [0, 1, 0]]:
            with self.assertRaises(ValueError):
                replay(Frame(i, 0, 0) for i in ticks)

    def test_domain(self):
        for x in [-1, 101, True, 1.5, float("nan")]:
            with self.assertRaises(ValueError):
                Frame(0, x, 0)
        for opts in [(60, 60, 3), (101, 10, 3), (80, -1, 1), (70, 50, 0), (70, 50, True)]:
            with self.assertRaises(ValueError):
                Policy(*opts)

    def test_binary_window_oracle(self):
        # Independent rolling AND over every four-frame binary input pair.
        for pairs in product(list(product([0, 100], repeat=2)), repeat=4):
            rows = replay(Frame(i, *p) for i, p in enumerate(pairs))
            self.assertEqual([r.confirmed for r in rows],
                             [False, False] + [min(map(min, pairs[j:j+3])) == 100 for j in (0, 1)])
