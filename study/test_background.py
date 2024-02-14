import unittest
from .background import measure


class AmbientTests(unittest.TestCase):
    def test_ambiguous_total(self):
        self.assertEqual(measure([40],[10],[0]),measure([50],[0],[0]))
        pairs=measure([30]*3,[1,2,3],[1,2,3])
        self.assertEqual([x.value for _,x,_ in pairs],[30]*3)

    def test_wrong_reference(self):
        r,c,clip=measure([50],[5],[20])[0]
        self.assertGreater(abs(c.value-50),abs(r.value-50))
        self.assertFalse(clip)
        self.assertEqual(measure([90],[20],[20])[0][1].value,80)
