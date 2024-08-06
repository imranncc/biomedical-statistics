"""Stress tests for transfer across preparations."""
from statistics import mean

import numpy as np

from calibration import fit
from validation import compare


def quantize(rows, step):
    """Round temperature to the nearest sensor tick, breaking ties upward."""
    from decimal import Decimal, ROUND_HALF_UP

    if step not in (1, 2, 5):
        raise ValueError("use 1, 2 or 5 degrees")
    tick = Decimal(str(step))
    return [r._replace(temp_c=float((Decimal(str(r.temp_c))/tick)
                                   .to_integral_value(rounding=ROUND_HALF_UP)*tick))
            for r in rows]


def resolution(rows):
    result = {}
    for step in (1, 2, 5):
        try:
            result[step] = compare(quantize(rows, step))
        except ValueError as error:
            result[step] = dict(unavailable=str(error))
    return result



def predict_shape(train, test, shape):
    """Fit a fixed feature map once using only training centers."""
    if shape == "linear":
        model = fit(train)
        return [model.predict(row) for row in test]
    if shape not in ("quadratic", "log"):
        raise ValueError("unknown shape")
    center = mean(r.signal for r in train)

    def design(rows):
        x = np.array([r.signal for r in rows], dtype=float)
        temp = np.array([r.temp_c for r in rows])
        if shape == "log":
            if np.any(x <= 0):
                raise ValueError("log needs positive signal")
            return np.column_stack((np.ones(len(x)), np.log(x), temp))
        return np.column_stack((np.ones(len(x)), x-center, temp, (x-center)**2))

    x = design(train)
    beta, _, rank, _ = np.linalg.lstsq(x, [r.reference for r in train], rcond=1e-10)
    if len(train) <= x.shape[1] or rank < x.shape[1]:
        raise ValueError("unidentified shape")
    return (design(test) @ beta).tolist()


def shape_error(train, test, shape):
    predictions = predict_shape(train, test, shape)
    return mean(abs(value-row.reference) for row, value in zip(test, predictions))


def _splits(rows):
    for key in sorted({r.batch for r in rows}):
        yield (key, [r for r in rows if r.batch != key],
               [r for r in rows if r.batch == key])


def select_shape(rows):
    """Require every candidate to work on the same inner folds."""
    scores = {shape: mean(shape_error(train, test, shape)
                          for _, train, test in _splits(rows))
              for shape in ("linear", "quadratic", "log")}
    # Prefer the first declared shape for numerical ties.
    choice = next(k for k, score in scores.items() if score <= min(scores.values())+1e-10)
    return choice, scores


def nested(rows):
    if len({r.batch for r in rows}) < 4:
        raise ValueError("need four batches for nested comparison")
    folds = {}
    for key, train, test in _splits(rows):
        choice, scores = select_shape(train)
        folds[key] = dict(choice=choice, inner=scores, error=shape_error(train, test, choice))
    return dict(folds=folds, mae=mean(v["error"] for v in folds.values()))
