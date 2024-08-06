# Reproduce a discrepancy

1. Start with the untouched fictional CSV in a clean environment. Record the Python and NumPy versions. Run the README commands. Expect exit zero and six folds. Compare unrounded errors to the test constants before rounding for display.
2. For exit 2, inspect stderr locally. Check header order, units, duplicate keys and missing levels. Record numbers count the header as the first record. Recover the original fixture or regenerate a complete fictional sweep. Never silently fill missing observations.
3. If the fit lacks variation, inspect each training partition separately. A complete design can still lose rank after removing a batch. Restore independent variation or stop. Dropping only the failed fold biases the comparison.
4. If errors differ, check the split membership first, then the training centers, residual sign and degrees of freedom. Run the calibration and validation tests separately. Preserve only synthetic reproductions. Discard the disposable environment to roll back.

The command reads one file and writes no persistent model. Shell redirection can truncate an existing file before analysis starts. Use a fresh destination and keep output only after success.

## Diagnose a study mismatch

Run `python -B -m unittest test_quality test_inference` for sample counts, ties and denominators. Run `python -B -m unittest test_diagnostics` for scale and covariance. Use `python -B -m unittest test_experiments test_study` for fold choice, drift and serialization.

Check seed 404 for the bootstrap and 301 for drift. Compare values before rounding. If a resolution has no estimate, inspect its unavailable reason and retain the failed setting. Never substitute a different input silently. If an interval is missing, check zero spread and the difference between a repeated sweep and a single independent reading. Stop if any private data is present. Only share a regenerated fictional example.
