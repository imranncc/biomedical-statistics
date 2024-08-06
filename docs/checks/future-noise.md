# Why should two intervals share a center but differ in width?

Use one variance for the fitted mean and add the residual variance for an independent future observation. A centered query makes the extra contribution easy to isolate.

On the four-point grid the estimated response is 40. The mean variance is 1 and the residual variance is 4. At 50% confidence with one residual degree of freedom the multiplier is one. The mean upper endpoint must be 41 and the future upper endpoint must be 40 + √5.

## Archived negative control

Omitting the additional variance failed the future-reading check. The example isolates the noise term at the center of the design. It does not test performance under extrapolation.

[Implementation](../../diagnostics.py) · [Test](../../test_diagnostics.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_diagnostics.Forecast.test_new_observation_pays_noise
```
