"""Report abstentions separately from errors."""
from collections import Counter


def verdict(path, found):
    if not found:
        return 'inconsistent'
    if len(found)>1:
        return 'ambiguous'
    return 'correct' if path in found else 'wrong'


def summarize(rows):
    counts=Counter(verdict(p,found) for p,found in rows)
    n=sum(counts.values())
    if not n:
        raise ValueError("empty evaluation")
    calls=counts['correct']+counts['wrong']
    return dict(total=n,correct=counts['correct'],wrong=counts['wrong'],
                ambiguous=counts['ambiguous'],inconsistent=counts['inconsistent'],
                coverage=calls/n,precision=counts['correct']/calls if calls else None)
