import unittest

from bench import Reading
from bias import summarize


def study(*offsets):
    return summarize(Reading(chr(65+i), j, 20*j, 20*j+d, 21)
                     for i, d in enumerate(offsets) for j in (1, 2, 3))


class Bias(unittest.TestCase):
    def test_one_vote_per_sweep(self):
        result = study(1, 2, 3, 4)
        self.assertEqual(result["sign_p"], 2/16)
        self.assertEqual(result["median_bias"], 2.5)

    def test_ties_and_two_tails(self):
        self.assertEqual(study(0, -1, 2, 3, 4)["sign_p"], 10/16)
        self.assertEqual(study(-1, 1)["sign_p"], 1)
        self.assertIsNone(study(0, 0)["sign_p"])

    def test_opposing_errors_cancel_within_sweep(self):
        self.assertEqual(summarize([Reading("A", j, j*20, j*20+j-2, 20)
                                    for j in (1, 2, 3)])["ties"], 1)
