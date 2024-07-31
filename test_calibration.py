import unittest

import numpy as np

from bench import Reading
from calibration import fit


def grid():
    return [Reading("A", i, 40 + 2*x - 3*t + x*t, 40+x, 20+t)
            for i, (x, t) in enumerate([(-1,-1), (-1,1), (1,-1), (1,1)])]


class Calibration(unittest.TestCase):
    def test_orthogonal_contrasts(self):
        model = fit(grid())
        np.testing.assert_allclose(model.coefficients, [40, 2, -3])
        np.testing.assert_allclose(model.residuals, [1, -1, -1, 1])
        np.testing.assert_allclose(model.leverage, [0.75]*4)
        self.assertAlmostEqual(model.residual_scale, 2)
        self.assertAlmostEqual(model.predict(grid()[0]), 41)

    def test_shift_invariance(self):
        shifted = [r._replace(temp_c=r.temp_c+9) for r in grid()]
        np.testing.assert_allclose(fit(shifted).coefficients, fit(grid()).coefficients)

    def test_rank_and_degrees_of_freedom(self):
        for delta in (0, 1e-12):
            rows = [r._replace(temp_c=r.signal+i*delta) for i, r in enumerate(grid())]
            with self.assertRaisesRegex(ValueError, "variation"):
                fit(rows)
            self.assertEqual(len(fit(rows, False).coefficients), 2)
        with self.assertRaisesRegex(ValueError, "degrees"):
            fit(grid()[:3])
