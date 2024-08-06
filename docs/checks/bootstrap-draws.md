# Can an offset appear twice in one draw?

Resample entire preparations with replacement. Two offsets, 0 and 4, expose the difference between resampling and simply shuffling the observations. The ordered pairs give means 0, 2, 2 and 4. A shuffle always gives 2.

With seed 72 and 200 draws the check requires three distinct means, endpoints 0 and 4, and identical output when the two keys arrive in reverse order. Sorting keys before drawing makes the seed reproducible across insertion orders.

## Archived negative control

Sampling without replacement failed the repeated-draw check. This example tests draw mechanics. Two preparations cannot establish interval coverage.

[Implementation](../../inference.py) · [Test](../../test_inference.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_inference.Resampling.test_repeated_draws_preserve_multiplicity
```
