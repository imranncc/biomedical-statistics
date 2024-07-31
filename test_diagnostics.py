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


class ResidualOrder(unittest.TestCase):
    def test_identity_survives_sort(self):
        from test_calibration import grid

        rows = grid()
        result = diag.residual_order(rows)
        self.assertEqual({r["level"] for r in result[:2]}, {1, 2})
        self.assertAlmostEqual(result[0]["theoretical"], -result[-1]["theoretical"])
        self.assertAlmostEqual(result[0]["theoretical"], -1.15034938)
        self.assertAlmostEqual(result[0]["residual"], -1)


def independent_grid():
    from test_calibration import grid

    return [row._replace(batch=key) for row, key in zip(grid(), "ABCD")]


class Coefficients(unittest.TestCase):
    def test_orthogonal_interval(self):
        import numpy as np

        table = diag.coefficient_table(independent_grid(), .5)
        np.testing.assert_allclose(table["covariance"], np.eye(3), atol=1e-12)
        np.testing.assert_allclose(table["upper"], [41, 3, -2])
        self.assertEqual(table["df"], 1)

    def test_repeated_batches(self):
        from io import StringIO
        from test_bench import DATA

        with self.assertRaisesRegex(ValueError, "repeated"):
            diag.independent_rows(StringIO(DATA))
        with self.assertRaisesRegex(ValueError, "one reading"):
            diag.coefficient_table(line()+line())

    def test_independent_example(self):
        with open("examples/independent.csv") as stream:
            rows = diag.independent_rows(stream)
        self.assertEqual(diag.coefficient_table(rows)["df"], 6)

    def test_covariance_matches_design_identity(self):
        import numpy as np

        with open("examples/independent.csv") as stream:
            rows = diag.independent_rows(stream)
        table = diag.coefficient_table(rows)
        x = np.array([[1, r.signal-table["center"][0], r.temp_c-table["center"][1]]
                      for r in rows])
        np.testing.assert_allclose(x.T @ x @ table["covariance"],
                                   np.eye(3)*fit(rows).residual_scale**2, atol=1e-10)


class Forecast(unittest.TestCase):
    def test_new_observation_pays_noise(self):
        result = diag.forecast(independent_grid(), 40, 20, .5)
        self.assertAlmostEqual(result["estimate"], 40)
        self.assertAlmostEqual(result["mean"][1], 41)
        self.assertAlmostEqual(result["future"][1], 40+5**0.5)
        self.assertFalse(result["outside_margins"])

    def test_farther_is_wider(self):
        result = diag.forecast(independent_grid(), 44, 20, .5)
        self.assertTrue(result["outside_margins"])
        self.assertGreater(result["mean"][1]-result["mean"][0], 8)
        with self.assertRaises(ValueError):
            diag.forecast(independent_grid(), float("nan"), 20)


class Deletion(unittest.TestCase):
    def test_zero_residual_even_at_high_leverage(self):
        from fixtures import sweeps

        rows = sweeps()
        self.assertLess(max(x["max_change"] for x in diag.delete_batch(rows).values()), 1e-10)
        perturbed = [r._replace(signal=r.signal+6) if r.batch == "B" else r for r in rows]
        self.assertAlmostEqual(diag.delete_batch(perturbed)["B"]["max_change"],
                               max(abs(fit(perturbed).predict(r)-fit(rows).predict(r))
                                   for r in perturbed))
        self.assertGreater(diag.delete_batch(perturbed)["B"]["max_change"], 1)

    def test_no_silent_rank_loss(self):
        from fixtures import sweeps

        rows = [r._replace(temp_c=20) if r.batch != "A" else r for r in sweeps()]
        with self.assertRaisesRegex(ValueError, "variation"):
            diag.delete_batch(rows)
