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
