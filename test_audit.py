import unittest
from audit import Event, audit
from reader import Frame, Policy
from traces import load


class EvidenceTests(unittest.TestCase):
    def test_handoff_and_end_of_stream(self):
        with open("examples/relay.csv") as stream:
            events = audit(load(stream))
        self.assertEqual(events, [Event(1, 3, 3, 0, 0, False), Event(5, 7, 8, 4, 4, True)])

    def test_scattered_crossings(self):
        frames = [Frame(i, a, 90) for i, a in enumerate([85, 65, 85, 65, 85])]
        self.assertEqual(audit(frames), [Event(0, 2, 4, 3, 1, False)])

    def test_gap_splits_windows(self):
        frames = [Frame(i, a, 90) for i, a in enumerate([85, 85, None, 85, 85])]
        self.assertEqual(audit(frames), [])
        self.assertEqual(audit(frames, Policy(dwell=2)),
                         [Event(0, 1, 1, 2, 2, True), Event(3, 4, 4, 2, 2, True)])
