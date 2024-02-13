"""Deterministic perturbations reuse the same noise for every policy."""
from random import Random
from reader import Frame


def disturb(frames, seed=0, radius=0, bias=(0, 0), missing=()):
    gaps = set(missing)
    if type(seed) is not int or type(radius) is not int or not 0 <= radius <= 100:
        raise ValueError("use integer seed and noise radius in [0,100]")
    if len(bias) != 2 or any(type(v) is not int for v in bias):
        raise ValueError("use two integer offsets")
    if not gaps <= {(r.tick, k) for r in frames for k in 'ab'}:
        raise ValueError("invalid gap coordinate")
    rng = Random(seed)
    result = []
    for frame in frames:
        scores = []
        for k, offset in zip('ab', bias):
            noise = rng.randint(-radius, radius)
            value = getattr(frame, k)
            if value is None or (frame.tick, k) in gaps:
                scores.append(None)
            else:
                scores.append(min(100, max(0, value + offset + noise)))
        result.append(Frame(frame.tick, *scores))
    return result
