# 06 · Define overlap independently of the sampled scores

Proposed for the synthetic replay.

Use half-open intervals so the same boundary cannot belong to both adjacent commands. An inclusive endpoint would count a shared instant with zero duration.

## Check

Commands at delay six touch without overlap. All 65 signed offsets match the six-unit intersection.

[Focused verification](06-stimulus.txt)
