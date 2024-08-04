import unittest
from unittest.mock import patch

from fixtures import sweeps
from calibration import fit
from validation import compare


class Validation(unittest.TestCase):
    def test_unseen_batch(self):
        with patch("validation.fit", wraps=fit) as estimator:
            scores = compare(sweeps())
        self.assertEqual([sorted({r.batch for r in call.args[0]})
                          for call in estimator.call_args_list],
                         [list(k) for k in ("BC", "BC", "AC", "AC", "AB", "AB")])
        self.assertAlmostEqual(scores["mae"]["thermal"], 0)
        self.assertEqual(scores["mae"]["raw"], 2)
        self.assertGreater(scores["folds"]["A"]["signal"], 4)

    def test_held_out_target_cannot_change_fit(self):
        rows = sweeps()
        changed = [r._replace(reference=r.reference+10) if r.batch == "A" else r
                   for r in rows]
        self.assertAlmostEqual(compare(changed)["folds"]["A"]["thermal"], 10)

    def test_stop_on_bad_fold(self):
        rows = sweeps()
        with self.assertRaisesRegex(ValueError, "three"):
            compare(rows[:6])
        rows = [r._replace(temp_c=20) if r.batch != "A" else r for r in rows]
        fit(rows)
        with self.assertRaisesRegex(ValueError, "variation"):
            compare(rows)
