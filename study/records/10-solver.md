# 10 · Cross-check the two-gauge solution by midpoint integration

Proposed for the fictional switch study.

Keep the numerical integrator independent of the exact update. The check costs more steps but can expose errors in the coupling term.

## Observable check

The maximum error stays below 0.0001 at 64 substeps in three lag settings. The last error ratios fall between 3.8 and 4.3.

[Verification](10-solver.txt)
