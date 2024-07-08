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
