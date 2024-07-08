"""Read complete optical phantom sweeps in a stable order."""
import csv
import re
from typing import NamedTuple


class Reading(NamedTuple):
    batch: str
    level: int
    reference: float
    signal: float
    temp_c: float


def parse_reading(fields, line):
    if len(fields) != 5 or not re.fullmatch("[A-Z]", fields[0]):
        raise ValueError(f"invalid record {line}")
    batch, level, *numbers = fields
    try:
        reference, signal, temp = map(float, numbers)
    except ValueError:
        raise ValueError(f"invalid number at record {line}") from None
    if level not in ("1", "2", "3") or reference != 20 * int(level):
        raise ValueError(f"wrong standard at record {line}")
    if not (0 <= signal <= 100 and 10 <= temp <= 40):
        raise ValueError(f"outside bench range at record {line}")
    return Reading(batch, int(level), reference, signal, temp)


def read(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != list(Reading._fields):
        raise ValueError("expected " + ",".join(Reading._fields))
    seen = set()
    result = []
    for line, fields in enumerate(rows, 2):
        reading = parse_reading(fields, line)
        batch, level = reading.batch, reading.level
        if (batch, level) in seen:
            raise ValueError(f"duplicate at record {line}")
        seen.add((batch, level))
        result.append(reading)
    if not result or len(result) != 3 * len({r.batch for r in result}):
        raise ValueError("expected complete sweeps")
    return sorted(result)
