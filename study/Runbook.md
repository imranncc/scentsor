# Verify an observation study

From the root, run the focused study tests first. A snapshot failure requires comparing the model, tables and rendered page. Generate temporary outputs in a separate working copy.

```sh
python3 -B -m study.report > preview.json
python3 -B -m study.evaluate > preview.csv
python3 -B -m study.explorer > preview.html
```

Compare with examples/observations.json, examples/observations.csv and examples/observability.html. The explorer reads the checked JSON table. Review and update that table first if the underlying model changes. Keep the explorer in examples/ for the relative documentation link. Never overwrite fixtures solely to clear a failing check.

Open the explorer offline. Compare ABAB with AAAA, use keyboard selection to choose A faster and verify a unique fit. Select Try a reversal and then unknown order. Check that the wrong answer becomes ambiguous. Select gap and export. The CSV must contain four ticks and a blank third score, with no hidden state. The reference and scene are separate inputs when interpreting a downloaded file.

For a contradiction, check channel assignment, score resolution, the ambient range and whether the catalog supports the lag pair. Keep the contradiction visible until evidence supports changing an assumption. Do not widen tolerances just to obtain an answer. Restore the previous matching source and examples together if regeneration cannot be explained.
