# 30 · Verify a saved native run without a MATLAB installation

Proposed for the synthetic display study.

Keep the native CSV separate from the reference. This supports inspection without a toolbox but cannot establish a fresh solver run on another system.

## Observable check

The saved export agrees with Python. Truncation, extra rows, reorder, nonfinite measurements and a wrong state all fail.

[Verification](30-export.txt)
