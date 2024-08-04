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
