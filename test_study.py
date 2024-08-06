import json
import unittest

from study import study


class Study(unittest.TestCase):
    def test_distinct_experiments(self):
        result = json.loads(json.dumps(study(), allow_nan=False))
        self.assertEqual(result["quality"]["census"]["complete"], 6)
        self.assertEqual(result["randomized"]["allocation"]["allocations"], 70)
        self.assertEqual(result["independent"]["coefficients"]["df"], 6)
        self.assertEqual(result["bias"]["paired"]["df"], 5)
        self.assertEqual(result["bias"]["rank"]["p"], 2/64)
        self.assertEqual(len(result["transfer"]["selection"]["folds"]), 6)
