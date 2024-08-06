import json
import subprocess
import sys
import unittest


class Report(unittest.TestCase):
    def invoke(self, path):
        return subprocess.run([sys.executable, "-B", "report.py", path],
                              capture_output=True, text=True)

    def test_example(self):
        run = self.invoke("examples/bench.csv")
        self.assertEqual(run.returncode, 0, run.stderr)
        data = json.loads(run.stdout)
        self.assertEqual(data["raw"]["sign_p"], 2/64)
        validation = data["validation"]
        for name, expected in (("raw", 3.44444444), ("signal", 1.75074698),
                               ("thermal", 0.56522654)):
            self.assertAlmostEqual(validation["mae"][name], expected, places=7)
        self.assertAlmostEqual(validation["folds"]["C"]["signal"], 2.85432633)
        self.assertEqual(len(data["thermal"]["diagnostics"]), 18)
        self.assertAlmostEqual(sum(d["leverage"] for d in
                                   data["thermal"]["diagnostics"]), 3)

    def test_no_partial_report(self):
        run = self.invoke("requirements.txt")
        self.assertEqual(run.returncode, 2)
        self.assertIn("expected batch", run.stderr)
        self.assertEqual(run.stdout, "")
