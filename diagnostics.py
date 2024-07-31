"""Regression checks for a single measured predictor."""
from math import sqrt

import numpy as np

from calibration import fit


def decomposition(rows):
    """Reconstruct the signal-only line by centered cross-products."""
    model = fit(rows, False)
    x = np.array([r.signal for r in rows], dtype=float)
    y = np.array([r.reference for r in rows], dtype=float)
    dx, dy = x-x.mean(), y-y.mean()
    xx, xy, yy = float(dx@dx), float(dx@dy), float(dy@dy)
    slope = xy/xx
    explained = slope*xy
    residual = float(model.residuals @ model.residuals)
    return dict(covariance=xy/(len(x)-1), slope=slope,
                intercept=float(y.mean()-slope*x.mean()),
                correlation=xy/sqrt(xx*yy) if yy else None,
                total=yy, explained=explained, residual=residual,
                scale=sqrt(residual/(len(x)-2)),
                r2=explained/yy if yy else None)
