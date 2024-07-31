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


def residual_order(rows):
    """Pair sorted thermal residuals with normal reference quantiles."""
    from statistics import NormalDist

    model = fit(rows)
    order = sorted(zip(model.residuals, rows), key=lambda pair: (pair[0], pair[1]))
    normal = NormalDist()
    return [dict(batch=row.batch, level=row.level, residual=float(error),
                 theoretical=normal.inv_cdf((i+0.5)/len(rows)))
            for i, (error, row) in enumerate(order)]


def independent_rows(stream):
    """One standard per independent preparation, unlike a complete sweep."""
    import csv
    from bench import Reading, parse_reading

    records = csv.reader(stream, strict=True)
    header = next(records, [])
    if header != list(Reading._fields):
        raise ValueError("wrong independent header")
    out = {}
    for line, record in enumerate(records, 2):
        if len(record) != 5 or record[1] not in ("1", "2", "3"):
            raise ValueError("invalid independent record")
        key = record[0]
        if key in out:
            raise ValueError("repeated independent key")
        # Validate with the same per-reading contract as the sweep reader.
        out[key] = parse_reading(record, line)
    if len(out) < 4:
        raise ValueError("need four preparations")
    return sorted(out.values())


def coefficient_table(rows, confidence=0.95):
    """Model-based intervals for independent, homoscedastic Gaussian errors."""
    from scipy.stats import t

    if len({r.batch for r in rows}) != len(rows):
        raise ValueError("one reading per preparation required")
    if not 0 < confidence < 1:
        raise ValueError("invalid confidence")
    model = fit(rows)
    if model.residual_scale <= 1e-12:
        raise ValueError("negligible residual variation")
    x = np.array([(r.signal, r.temp_c) for r in rows])-model.center
    design = np.column_stack((np.ones(len(rows)), x))
    # R^-1 maps an orthogonal error basis to coefficient space.
    inverse = np.linalg.solve(np.linalg.qr(design)[1], np.eye(3))
    covariance = inverse @ inverse.T * model.residual_scale**2
    se = np.sqrt(np.diag(covariance))
    df = len(rows)-3
    radius = float(t.isf((1-confidence)/2, df))*se
    return dict(df=df, center=model.center.tolist(), estimates=model.coefficients.tolist(),
                covariance=covariance.tolist(), se=se.tolist(),
                lower=(model.coefficients-radius).tolist(),
                upper=(model.coefficients+radius).tolist())


def forecast(rows, signal, temp_c, confidence=0.95):
    """Return model-based intervals for a mean and one future response."""
    from scipy.stats import t

    if not (0 <= signal <= 100 and 10 <= temp_c <= 40):
        raise ValueError("outside bench range")
    table = coefficient_table(rows, confidence)
    query = np.array([signal, temp_c])
    vector = np.r_[1, query-table["center"]]
    prediction = float(vector @ table["estimates"])
    variance = float(vector @ table["covariance"] @ vector)
    scale = fit(rows).residual_scale
    cutoff = float(t.isf((1-confidence)/2, table["df"]))

    def limits(v):
        return [prediction - cutoff*sqrt(v), prediction + cutoff*sqrt(v)]

    training = np.array([(r.signal, r.temp_c) for r in rows])
    outside = bool(((query < training.min(axis=0)) | (query > training.max(axis=0))).any())
    return dict(estimate=prediction, mean=limits(variance),
                future=limits(variance+scale**2), outside_margins=outside)


def delete_batch(rows):
    """Compare full and reduced fits on the same fixed prediction grid."""
    baseline = fit(rows)
    effects = {}
    for key in sorted({r.batch for r in rows}):
        reduced = fit([r for r in rows if r.batch != key])
        differences = [reduced.predict(r)-baseline.predict(r) for r in rows]
        worst = max(range(len(rows)), key=lambda i: abs(differences[i]))
        effects[key] = dict(max_change=abs(differences[worst]),
                            at=[rows[worst].batch, rows[worst].level],
                            slope_change=float(reduced.coefficients[2]-baseline.coefficients[2]))
    return effects
