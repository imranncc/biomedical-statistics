"""Give each independent preparation one vote."""
from math import comb
from statistics import mean, median


def summarize(rows):
    errors = {}
    for row in rows:
        errors.setdefault(row.batch, []).append(row.signal - row.reference)
    offsets = {key: mean(values) for key, values in errors.items()}
    positive = sum(x > 0 for x in offsets.values())
    negative = sum(x < 0 for x in offsets.values())
    n = positive + negative
    tail = sum(comb(n, k) for k in range(min(positive, negative) + 1))
    return dict(offsets=offsets, median_bias=median(offsets.values()),
                positive=positive, negative=negative, ties=len(offsets) - n,
                sign_p=min(1, 2 * tail / 2**n) if n else None)
