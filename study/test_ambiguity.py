import unittest
from .ambiguity import BITS, collisions, visible, partition


class PartitionTests(unittest.TestCase):
    def test_one_collision(self):
        self.assertEqual(collisions(partition(BITS, visible)), [('A', 'B')])

    def test_labels(self):
        self.assertEqual(collisions(partition(BITS, BITS.get)), [])
