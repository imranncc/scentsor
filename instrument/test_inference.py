from unittest import TestCase
from .inference import fits,feasible


class InferenceTests(TestCase):
    def test_shared(self):
        self.assertFalse(fits((0,0),(.02,-.02),.005,.03))
        self.assertTrue(fits((0,0),(.02,.03),.005,.03))
        self.assertFalse(fits((0,0),(.02,.03),.005,0))

    def test_missing(self):
        self.assertEqual(feasible([(0,1),(0,0)],(0,None),0),(0,1))
        with self.assertRaises(ValueError):
            fits((0,), (float('nan'),),.1,0)
