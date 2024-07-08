"""Audit fictional sweeps without making rejected records analysis-ready."""
import csv
from io import StringIO
import re
from statistics import mean

from bench import read


def audit(stream):
    """Return a census only. Any structural ambiguity aborts the audit."""
    records = csv.reader(stream, strict=True)
    header = next(records, [])
    if header != ["batch", "level", "reference", "signal", "temp_c"]:
        raise ValueError("invalid header")
    groups = {}
    for record in records:
        if not record or not re.fullmatch("[A-Z]", record[0]):
            raise ValueError("cannot assign record to a sweep")
        groups.setdefault(record[0], []).append(record)
    if not groups:
        raise ValueError("empty census")
    failures = {}
    for key, group in sorted(groups.items()):
        buffer = StringIO()
        csv.writer(buffer).writerows([header, *group])
        buffer.seek(0)
        try:
            read(buffer)
        except ValueError as error:
            failures[key] = str(error)
    return dict(total=len(groups), complete=len(groups)-len(failures),
                rejected=failures)


def describe(values):
    from statistics import median, quantiles, stdev, variance

    values = list(values)
    if len(values) < 2:
        raise ValueError("need two independent units")
    lo, _, hi = quantiles(values, n=4, method="inclusive")
    return dict(n=len(values), mean=mean(values), median=median(values),
                variance=variance(values), sd=stdev(values), iqr=hi-lo)


def by_level(rows):
    """Compare raw offsets at the same standard across preparations."""
    return {level: describe(r.signal-r.reference for r in rows if r.level == level)
            for level in (1, 2, 3)}


def exceedance(rows, limit):
    """Compare observed exceedances with a fitted normal tail per level."""
    from math import isfinite
    from statistics import NormalDist

    if not isfinite(limit):
        raise ValueError("finite limit required")
    output = {}
    for level, stats in by_level(rows).items():
        offsets = [r.signal-r.reference for r in rows if r.level == level]
        distribution = NormalDist(stats["mean"], stats["sd"])
        output[level] = dict(
            empirical=mean(x > limit for x in offsets),
            normal=distribution.cdf(2*stats["mean"]-limit) if stats["sd"] else None,
            q95=distribution.inv_cdf(0.95) if stats["sd"] else None)
    return output


def dropout(rows):
    """Stress a complete-case analysis by losing one highest-level reading."""
    full = mean(r.signal-r.reference for r in rows)
    result = {}
    for key in sorted({r.batch for r in rows}):
        complete = [r.signal-r.reference for r in rows if r.batch != key]
        available = [r.signal-r.reference for r in rows
                     if r.batch != key or r.level != 3]
        if not complete:
            raise ValueError("no complete sweeps left")
        result[key] = dict(complete_shift=mean(complete)-full,
                           available_shift=mean(available)-full)
    return result
