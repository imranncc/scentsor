# 09 · Expose missed pulses and false pairs from sampling skew

Proposed for the synthetic replay.

Keep phase and skew separate. A global phase can miss a short pulse while different sample times can falsely pair adjacent commands. The frame index alone hides this distinction.

## Check

A half-unit pulse is missed at phase zero and observed at phase 0.5. Skew 0.5 creates one pair across touching commands at phase 0.75.

[Focused verification](09-sampling.txt)
