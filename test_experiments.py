from io import StringIO
import unittest

from bench import read
from test_bench import DATA
from fixtures import sweeps
import experiments as exp


class Resolution(unittest.TestCase):
    def test_tie_and_identity(self):
        rows = read(StringIO(DATA))
        self.assertEqual(exp.quantize(rows, 1), rows)
        self.assertEqual(exp.quantize(rows, 2)[2].temp_c, 22)
        self.assertEqual(rows[2].temp_c, 21)

    def test_rank_loss_visible(self):
        rows = [r._replace(temp_c=20+(r.temp_c-20)/3) for r in sweeps()]
        result = exp.resolution(rows)
        self.assertIn("mae", result[1])
        self.assertIn("unavailable", result[5])


class Shape(unittest.TestCase):
    def test_recover_known_curve(self):
        rows = [r._replace(reference=r.signal**2/100+r.temp_c) for r in sweeps()]
        self.assertLess(exp.shape_error(rows[:6], rows[6:], "quadratic"), 1e-9)
        self.assertGreater(exp.shape_error(rows[:6], rows[6:], "linear"), 1)

    def test_zero_in_test_only(self):
        rows = sweeps()
        with self.assertRaisesRegex(ValueError, "positive"):
            exp.predict_shape(rows, [rows[0]._replace(signal=0)], "log")
        with self.assertRaisesRegex(ValueError, "unidentified"):
            exp.predict_shape(rows[:3], rows[3:], "quadratic")

    def test_log_scale(self):
        from math import log

        rows = [r._replace(reference=3*log(r.signal)-r.temp_c) for r in sweeps()]
        self.assertLess(exp.shape_error(rows[:6], rows[6:], "log"), 1e-10)


class Nested(unittest.TestCase):
    def test_outer_response_is_invisible(self):
        rows = read(StringIO(DATA))
        changed = [r._replace(reference=0) if r.batch == "D" else r for r in rows]
        original = exp.nested(rows)["folds"]["D"]
        altered = exp.nested(changed)["folds"]["D"]
        self.assertEqual(original["inner"], altered["inner"])
        self.assertEqual(original["choice"], altered["choice"])
        self.assertGreater(altered["error"], original["error"]+20)

    def test_no_thin_folds(self):
        with self.assertRaisesRegex(ValueError, "four"):
            exp.nested(sweeps())

    def test_numerical_tie_prefers_linear(self):
        choice, scores = exp.select_shape(sweeps())
        self.assertLess(scores["quadratic"], 1e-9)
        self.assertEqual(choice, "linear")


class Transfer(unittest.TestCase):
    def test_reversal_flips_advantage(self):
        result = exp.drift(301, 12)
        self.assertEqual(result, exp.drift(301, 12))
        self.assertEqual(result["scenarios"]["stable"]["thermal_wins"], 12)
        self.assertEqual(result["scenarios"]["reversed"]["thermal_wins"], 0)
        self.assertGreater(result["scenarios"]["reversed"]["mean_delta"], 2)

    def test_work_bound(self):
        with self.assertRaises(ValueError):
            exp.drift(42, 501)
