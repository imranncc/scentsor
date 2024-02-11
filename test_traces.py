import io
import subprocess
import sys
import unittest
from traces import cases, load
from reader import replay


class TraceTests(unittest.TestCase):
    def test_scenarios(self):
        first = {name: next((r.frame.tick for r in replay(frames) if r.confirmed), None)
                 for name, frames in cases()}
        self.assertEqual(len(first), 10)
        self.assertEqual({k:v for k,v in first.items() if v is not None},
                         {"Aligned": 4, "Three shared ticks": 7, "Fading B": 7})

    def test_bad_input(self):
        for row in ["", "0,1", "0,1,2,3", "0,NaN,2", "0, 1,2", "1,0,0", "0,101,2", "0,01,2"]:
            with self.assertRaises(ValueError):
                load(io.StringIO("tick,a,b\n" + row))

    def test_cli(self):
        cmd = [sys.executable, "-B", "replay.py", "examples/edge.csv"]
        lines = subprocess.check_output(cmd, text=True).splitlines()
        self.assertEqual(lines[4:], ["3,85,51,A,both,3,1", "4,85,50,A,A,0,0",
                                     "5,,85,gap,gap,0,0", "6,60,85,B,B,0,0"])
        bad = subprocess.run(cmd + ["--dwell", "0"], capture_output=True)
        self.assertEqual((bad.returncode, bad.stdout), (2, b""))
