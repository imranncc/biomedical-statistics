"""Reproduce the synthetic sensitivity studies from fixed inputs."""
import json
from pathlib import Path

from bench import read
from bias import summarize
import diagnostics as diag
import experiments as exp
import inference as inf
import quality as q

EXAMPLES = Path(__file__).resolve().parent / "examples"


def study():
    with (EXAMPLES / "bench.csv").open() as stream:
        census = q.audit(stream)
        stream.seek(0)
        rows = read(stream)
    with (EXAMPLES / "independent.csv").open() as stream:
        single = diag.independent_rows(stream)
    offsets = summarize(rows)["offsets"]
    # Separate fictional randomized experiment with one offset per preparation.
    left = dict(J=0, K=1, L=1, M=2)
    right = dict(N=2, O=3, P=4, Q=5)
    return dict(
        schema=1,
        quality=dict(census=census, levels=q.by_level(rows),
                     above_four=q.exceedance(rows, 4), dropout=q.dropout(rows)),
        bias=dict(raw=summarize(rows), rank=inf.signed_rank(offsets.values()),
                  paired=inf.paired_mean(offsets.values()),
                  bootstrap=inf.bootstrap(offsets, 404)),
        randomized=dict(groups=[left, right], contrast=inf.independent(left, right),
                        allocation=inf.randomization(left, right)),
        regression=dict(signal=diag.decomposition(rows),
                        ordered=diag.residual_order(rows), deletion=diag.delete_batch(rows)),
        independent=dict(coefficients=diag.coefficient_table(single),
                         at_43_21=diag.forecast(single, 43, 21)),
        transfer=dict(resolution=exp.resolution(rows), selection=exp.nested(rows),
                      drift=exp.drift(301)))


if __name__ == "__main__":
    print(json.dumps(study(), allow_nan=False, indent=2))
