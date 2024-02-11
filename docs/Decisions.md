# Design decisions

## D1 · Keep raw and held readings together

Proposed for the replay interface. A single cutoff makes each call easy to explain but loses continuity near a boundary. A second cutoff tolerates small dips at the cost of remembering an earlier observation. Report both views so a reader can see where the history matters. The relay fixture exposes a held event with no raw pair. Prefer raw evidence if the question requires simultaneous high scores. Revisit if the input stops representing synchronized ticks.

## D2 · Clear both channels on a gap

Proposed for incomplete frames. Carrying one latch forward preserves more apparent overlap but lets stale evidence qualify a new event. Clearing both can discard real continuity. For a demonstration with no timing guarantees, require fresh evidence. The missing-sample test checks the middle band immediately after a gap. Revisit only with a specified clock and freshness contract.

## D3 · Ship a static report

Proposed for offline review. A server could accept arbitrary uploads but would introduce storage and disclosure concerns. A static report keeps the ten examples inspectable without a service. New examples require regeneration. The snapshot test compares the whole document with a fresh render. Keep custom traces local and regenerate from the fictional fixtures only.
