# Biomedical statistics · Optical calibration

Does temperature help correct an optical reader when the next sample comes from a fresh preparation? Six fictional optical phantoms each produce three readings against known standards. The reader reports in arbitrary intensity units. Every preparation reads high on average.

The raw signal already does well on the coolest batch, C. A correction learned from the other five batches more than doubles its error. Adding temperature changes that result. Look at the six held-out batches before trusting an average.

## Run the example

Use Python 3.10, 3.11 or 3.12 in a clean environment from this directory.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B report.py examples/bench.csv
python -B -m unittest discover -v
```

The command writes JSON to standard output. Compare `validation.folds.C` with `validation.mae`. Expected mean absolute errors are in intensity units.

| Held out | Raw | Signal only | Signal and temperature |
|---|---:|---:|---:|
| A | 3.000 | 0.516 | 0.293 |
| B | 6.000 | 2.985 | 0.862 |
| C | 1.000 | 2.854 | 0.672 |
| D | 5.000 | 1.794 | 0.932 |
| E | 3.333 | 1.069 | 0.237 |
| F | 2.333 | 1.286 | 0.395 |
| **Mean** | **3.444** | **1.751** | **0.565** |

## Follow a reading

The CSV reader checks complete sweeps. The bias summary gives each batch one vote. The comparison withholds one batch at a time and fits two models on the remainder. A separate full-data fit explains residuals and leverage. It contributes no predictions to the table.

Try removing the last row from a disposable copy. The command should reject the incomplete sweep before printing any estimates. To check the sign calculation by hand, count six positive offsets. Two of the 64 equally likely sign patterns under the symmetric null are unanimous.

These numbers describe hand-built data. Temperature tracks preparation effects by design. Six overlapping training sets cannot establish causation, clinical accuracy or a safe operating range.

[Methods and interfaces](docs/methods.md) · [Design decisions](docs/decisions.md) · [Troubleshooting](runbooks/reproduce.md)

This demonstration extends Imran Chowdhury’s work on statistical comparisons and regression with a new synthetic experiment.

## Three experiments to challenge the result

Run `python -B study.py` to reproduce the [experiment notebook in Markdown](docs/experiments.md). It prints a separate JSON document with fixed seeds and no file writes. All examples are invented.

| Question | Evidence to inspect | Result on these inputs |
|---|---|---|
| Does a coarser sensor preserve the advantage? | Temperature ticks of 1, 2 and 5 °C | Error rises from 0.565 to 0.690 to 0.794. |
| Should the correction bend? | Shape selection inside each training split | Five folds select a quadratic. The overall gain is only 0.003 units. |
| Does calibration survive reversed drift? | Forty paired simulations per scenario | Temperature wins 40 times under stable drift and zero after reversal. |

For a statistical review, start with [sample units and comparisons](docs/comparisons.md). For the numerical details, follow the [regression checks](docs/regression.md). The [API map](docs/api.md) lists input contracts, failure conditions and output units.
