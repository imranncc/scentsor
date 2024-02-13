import unittest
from sampling import Clock, observe
from stimulus import Pulse, commands
from reader import replay, Policy


class SamplingTests(unittest.TestCase):
    def test_phase_aliasing(self):
        pair = (Pulse(1.25, 0.5),) * 2
        for phase, count in [(0, 0), (0.5, 1)]:
            frames = observe(pair, clock=Clock(phase=phase))
            self.assertEqual(sum(f.a == 85 for f in frames), count)

    def test_skew_creates_pair(self):
        pair = commands(6)
        for skew, count in [(0, 0), (0.5, 1)]:
            rows = replay(observe(pair, clock=Clock(phase=0.75, skew=skew)), Policy(dwell=1))
            self.assertEqual(sum(r.confirmed for r in rows), count)

    def test_invalid(self):
        for kwargs in [dict(step=0), dict(phase=1), dict(skew=-0.1), dict(count=True)]:
            with self.assertRaises(ValueError):
                Clock(**kwargs)
