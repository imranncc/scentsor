# Review a change

Run from the root. Start with `python3 -B -m unittest -v`. If parsing fails, check the header and first discontinuity. Represent an absent score with an empty field. Never close a gap by renumbering samples.

Run `python3 -B report.py > preview.html` and open the preview locally. Compare the three-tick and two-tick cases. Expand the gap table and check that tick 6 shows a missing B score and a zero run. In the sweep, dwell three should have seven nonzero cells.

If the snapshot differs, compare the raw and held rows before accepting visual changes. Discard the preview if the source of a change is unclear. After reviewing an intentional update, replace examples/review.html with the reviewed preview and rerun the suite. Restore the last matching source and report together if the checks fail.
