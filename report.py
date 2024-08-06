"""Print one complete JSON report or fail without partial output."""
import argparse
import csv
import json

import numpy as np

from bench import read
from bias import summarize
from calibration import fit
from validation import compare


def analyze(rows):
    scores = compare(rows)
    model = fit(rows)
    diagnostics = [
        dict(batch=r.batch, level=r.level, residual=float(e), leverage=float(h))
        for r, e, h in zip(rows, model.residuals, model.leverage)
    ]
    return dict(schema=1, raw=summarize(rows), validation=scores,
                thermal=dict(center=model.center.tolist(),
                             coefficients=model.coefficients.tolist(),
                             residual_scale=model.residual_scale,
                             diagnostics=diagnostics))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args = parser.parse_args()
    try:
        with open(args.csv, encoding="utf-8", newline="") as stream:
            result = analyze(read(stream))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, csv.Error, np.linalg.LinAlgError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
