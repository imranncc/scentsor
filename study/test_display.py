import unittest
from stimulus import Pulse
from response import level
from .display import channels, readout
from .history import paths


class DisplayTests(unittest.TestCase):
    def test_previous_solution(self):
        for i, (a,b) in enumerate(channels('AA---'), 1):
            self.assertAlmostEqual(15 + 70*a, level(Pulse(0, 2), i, 1), places=11)
            self.assertEqual(b, 0)

    def test_symmetry(self):
        for path in paths():
            self.assertEqual(readout(path), readout(path.translate(str.maketrans('AB','BA'))))
        self.assertEqual(readout('ABAB'), readout('AAAA'))
        self.assertNotEqual(readout('ABAB', (0,2)), readout('AAAA', (0,2)))
        self.assertEqual(readout('-AB+', (0,0)), (0,50,50,100))
