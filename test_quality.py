from io import StringIO
import unittest

from test_bench import DATA
from bench import read
import quality as q


class Census(unittest.TestCase):
    def test_count_whole_sweeps(self):
        bad = DATA.replace("A,1,20,22,19\n", "").replace("B,1,20,25", "B,1,20,nan")
        census = q.audit(StringIO(bad))
        self.assertEqual((census["total"], census["complete"]), (6, 4))
        self.assertEqual(set(census["rejected"]), {"A", "B"})
        with self.assertRaises(ValueError):
            read(StringIO(bad))

    def test_unknown_batch(self):
        with self.assertRaisesRegex(ValueError, "assign"):
            q.audit(StringIO(DATA.replace("A,1", ",1")))


class Profiles(unittest.TestCase):
    def test_inclusive_quartiles(self):
        stats = q.describe([0, 2, 4, 6])
        self.assertEqual(stats["iqr"], 3)
        self.assertAlmostEqual(stats["variance"], 20/3)
        with self.assertRaises(ValueError):
            q.describe([1])

    def test_no_pooling(self):
        levels = q.by_level(read(StringIO(DATA)))
        self.assertEqual(levels[1]["n"], 6)
        self.assertEqual(levels[3]["mean"], 4)


class Tails(unittest.TestCase):
    def test_strict_threshold(self):
        rows = read(StringIO(DATA))
        result = q.exceedance(rows, 4)[3]
        self.assertEqual(result["empirical"], 2/6)
        self.assertAlmostEqual(result["normal"], 0.5)
        self.assertGreater(result["q95"], 4)

    def test_no_spread(self):
        flat = [r._replace(signal=r.reference) for r in read(StringIO(DATA))]
        self.assertIsNone(q.exceedance(flat, 0)[1]["normal"])
        with self.assertRaises(ValueError):
            q.exceedance(flat, float("nan"))


class Dropout(unittest.TestCase):
    def test_different_denominators(self):
        rows = read(StringIO(DATA))
        result = q.dropout(rows)
        self.assertAlmostEqual(result["B"]["complete_shift"], 44/15-62/18)
        self.assertAlmostEqual(result["B"]["available_shift"], 55/17-62/18)
        self.assertGreater(result["C"]["complete_shift"], 0)
        self.assertEqual(len(rows), 18)

    def test_no_remainder(self):
        with self.assertRaises(ValueError):
            q.dropout(read(StringIO(DATA))[:3])
