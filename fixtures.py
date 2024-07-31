"""Exact synthetic plane for deletion and transfer controls."""
from bench import Reading


def sweeps():
    return [Reading(batch, j, 20*j, 20*j+d, 20+d)
            for batch, d in zip("ABC", (-3, 0, 3)) for j in (1, 2, 3)]
