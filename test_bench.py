from io import StringIO
from pathlib import Path
import unittest

from bench import read

DATA = Path("examples/bench.csv").read_text()


class Contract(unittest.TestCase):
    def test_order(self):
        header, *body = DATA.splitlines()
        rows = read(StringIO(DATA))
        self.assertEqual(len(rows), 18)
        self.assertEqual(rows, read(StringIO("\n".join([header, *reversed(body)]))))

    def test_invalid_inputs(self):
        for old, new in [("temp_c", "temp_f"), ("22,19", "nan,19"),
                         ("22,19", "22,inf"), ("A,1", "A,2"),
                         ("B,1", "A,1"), ("A,1,20,22,19\n", ""),
                         ("A,1", "A,1,20"), ("22,19", "22,9")]:
            with self.subTest(new=new), self.assertRaises(ValueError):
                read(StringIO(DATA.replace(old, new, 1)))
