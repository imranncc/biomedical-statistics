# Local API map

Use Python 3.14 with the pinned dependencies. Run commands from the source root. Treat the input as trusted synthetic measurements. Only the command interfaces serialize JSON. Integer level and tick keys become strings in JSON.

| Entry | Input | Output |
|---|---|---|
| bench.read | Text stream of complete sweeps | Sorted immutable readings |
| quality.audit | Separate stream under the same header | Counts and reasons indexed by rejected batch, with record numbers local to each batch |
| quality.by_level, exceedance, dropout | Validated sweeps, at least two preparations, plus a finite threshold for exceedance | Sample statistics, strict upper tails or change from the full mean |
| bias.summarize | Complete sweeps | Batch offsets, median and sign test |
| inference.signed_rank, paired_mean | One finite difference per batch, up to 26 | Exact two-sided probability or model-based interval |
| inference.independent, randomization | Two disjoint dictionaries, 2–26 finite offsets per group | Welch contrast and superiority, or exact allocation counts up to 20,000 allocations |
| inference.bootstrap | Mapping of batch to offset, integer seed and 100–10,000 draws | Inclusive percentile limits and count of distinct floating-point means |
| calibration.fit | Validated rows and optional thermal flag | Centered model and diagnostics |
| diagnostics.decomposition, residual_order, delete_batch | Complete sweeps | Signal-only sums, sorted thermal residuals or deletion effects |
| diagnostics.independent_rows | Separate single-reading stream, at least four unique keys | Independent design rows |
| diagnostics.coefficient_table, forecast | Independent design, plus query signal and °C for forecast | Pointwise coefficient or response intervals |
| validation.compare, experiments.resolution | At least three sweeps | Fold errors for fixed models or each tick size |
| experiments.nested | At least four complete sweeps | Inner scores, selected shapes, outer errors and their mean |
| experiments.drift | Integer seed and 1–500 repetitions | Paired differences and win counts |

Numeric helpers assume modest finite values in fixture units. Batch identity and independence are design commitments. Distinct keys alone cannot prove independence. The confidence argument defaults to 0.95 and must lie strictly between zero and one. Use a fresh stream for each reader. Invalid designs raise ValueError. Malformed CSV may raise csv.Error.

`python -B report.py examples/bench.csv` accepts a sweep file and emits the core schema described in [methods](methods.md). `python -B study.py` accepts no input files from the caller. It reads the two fixed examples relative to the script, constructs a separate allocation example and runs simulations in memory. Its schema 1 has quality, bias, randomized, regression, independent and transfer blocks. An exception stops the study before JSON serialization.
