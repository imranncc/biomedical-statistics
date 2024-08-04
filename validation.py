"""Compare fixed alternatives on unseen preparations."""
from statistics import mean

from calibration import fit


def compare(rows):
    batches = sorted({r.batch for r in rows})
    if len(batches) < 3:
        raise ValueError("need at least three batches")
    folds = {}
    for batch in batches:
        train = [r for r in rows if r.batch != batch]
        test = [r for r in rows if r.batch == batch]
        predict = {"raw": lambda r: r.signal,
                   "signal": fit(train, False).predict,
                   "thermal": fit(train).predict}
        folds[batch] = {
            name: mean(abs(fn(r) - r.reference) for r in test)
            for name, fn in predict.items()
        }
    return dict(folds=folds, mae={key: mean(f[key] for f in folds.values())
                                  for key in ("raw", "signal", "thermal")})
