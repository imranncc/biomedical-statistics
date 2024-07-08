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
