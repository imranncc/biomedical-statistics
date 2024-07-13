import unittest

import inference as inf


class Rank(unittest.TestCase):
    def test_tied_midrank_distribution(self):
        # Absolute ranks 1.5, 1.5, 3. Six of eight sign patterns are as extreme.
        self.assertEqual(inf.signed_rank([0, 1, -1, 3]),
                         dict(n=3, positive=4.5, p=0.75))
        self.assertEqual(inf.signed_rank([-1, 1, -3])["p"], 0.75)

    def test_zero_and_max_size(self):
        self.assertIsNone(inf.signed_rank([0])["p"])
        self.assertEqual(inf.signed_rank([2]*26)["p"], 2/2**26)
        with self.assertRaises(ValueError):
            inf.signed_rank([float("nan")])

    def test_match_exhaustive_signs(self):
        from itertools import product

        # Absolute values 1, 1, 2, 4, 4 have fixed midranks below.
        signs = list(product((-1, 1), repeat=5))
        scores = [abs(sum(a*b for a, b in zip(pattern, (1.5, 1.5, 3, 4.5, 4.5))))
                  for pattern in signs]
        for pattern, observed in zip(signs, scores):
            values = [a*b for a, b in zip(pattern, (1, 1, 2, 4, 4))]
            expected = sum(v >= observed for v in scores)/32
            self.assertEqual(inf.signed_rank(values)["p"], expected)


class MeanDifference(unittest.TestCase):
    def test_one_degree_of_freedom(self):
        result = inf.paired_mean([-1, 1], 0.5)
        self.assertAlmostEqual(result["interval"][1], 1)
        self.assertEqual(result["df"], 1)
        self.assertIsNone(inf.paired_mean([4, 4])["interval"])

    def test_wider_and_invalid(self):
        high = lambda c: inf.paired_mean([1, 2, 4], c)["interval"][1]
        self.assertGreater(high(.99), high(.95))
        with self.assertRaises(ValueError):
            high(1)


class Groups(unittest.TestCase):
    def test_unequal_spreads_and_half_ties(self):
        x, y = dict(A=0, B=4), dict(C=0, D=0, E=0)
        outcome = inf.independent(x, y)
        self.assertEqual(outcome["df"], 1)
        self.assertEqual(outcome["se"], 2)
        self.assertEqual(outcome["superiority"], 0.75)
        self.assertEqual(inf.independent(y, x)["superiority"], 0.25)

    def test_block_reuse(self):
        with self.assertRaisesRegex(ValueError, "shared"):
            inf.independent(dict(A=0, B=4), dict(B=1, C=2))


class Allocations(unittest.TestCase):
    def test_keep_multiplicity(self):
        self.assertEqual(inf.randomization(dict(A=0, B=0), dict(C=2, D=2)),
                         dict(allocations=6, extreme=2, p=1/3))
        self.assertEqual(inf.randomization(dict(A=0, B=0), dict(C=0, D=0))["p"], 1)

    def test_bound_work(self):
        with self.assertRaisesRegex(ValueError, "budget"):
            inf.randomization(dict.fromkeys(range(10), 1), dict.fromkeys(range(10, 20), 2))


class Resampling(unittest.TestCase):
    def test_repeated_draws_preserve_multiplicity(self):
        result = inf.bootstrap(dict(A=0, B=4), 72, 200)
        self.assertEqual(result["distinct"], 3)
        self.assertEqual(result["interval"], [0, 4])
        self.assertEqual(result, inf.bootstrap(dict(B=4, A=0), 72, 200))

    def test_reject_thin_run(self):
        with self.assertRaises(ValueError):
            inf.bootstrap(dict(A=1, B=2), 2, 4)
