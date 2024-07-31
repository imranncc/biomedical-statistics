import unittest

from bench import Reading
from calibration import fit
import diagnostics as diag


def line():
    return [Reading(key, 1, y, x, 20) for key, x, y in
            zip("ABC", [1, 2, 3], [5, 4, 1])]


class Sums(unittest.TestCase):
    def test_negative_slope(self):
        out = diag.decomposition(line())
        self.assertAlmostEqual(out["covariance"], -2)
        self.assertLess(out["correlation"], 0)
        self.assertAlmostEqual(out["explained"], 8)
        self.assertAlmostEqual(out["residual"], 2/3)
        self.assertAlmostEqual(out["scale"], (2/3)**0.5)
        self.assertAlmostEqual(out["r2"], 12/13)
        self.assertAlmostEqual(out["explained"]+out["residual"], out["total"])

    def test_flat_target(self):
        out = diag.decomposition([r._replace(reference=3) for r in line()])
        self.assertIsNone(out["correlation"])
        self.assertIsNone(out["r2"])
