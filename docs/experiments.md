# Stress the correction

Run `python -B study.py` in the environment described in the README. Inspect the three children of `transfer`. Intensities and absolute errors share the same arbitrary units.

## 1 · Change only the sensor resolution

Keep membership, signal and standards fixed. Round temperature to the nearest multiple of the tick size in degrees Celsius, with halfway readings going up. Refit every training fold. For example, 21 becomes 22 at a two-degree tick. A failed design returns an unavailable reason for the entire setting.

| Tick | Raw | Signal | Signal and temperature |
|---|---:|---:|---:|
| 1 | 3.444 | 1.751 | 0.565 |
| 2 | 3.444 | 1.751 | 0.690 |
| 5 | 3.444 | 1.751 | 0.794 |

The first two columns are controls. Moving either one would indicate an unintended change to the inputs or splits.

## 2 · Select the shape on training data

Hold out one of six preparations. Within the other five, hold out one at a time and compare three shapes using mean absolute error. Each includes an intercept and temperature. The signal terms are linear, linear plus centered square, or natural logarithm. Only positive signals support the logarithm. A singular candidate stops the comparison. Break ties within 1e−10 units in the declared order.

Refit the chosen shape on all five inner preparations. Score it once on the sixth. B selects linear and the other outer folds select quadratic. The nested estimate is 0.56263 against 0.56523 for the fixed linear correction. A gain near 0.003 on six batches gives little reason to accept extra curvature without new data.

To challenge the split, change the responses for D in memory. Its outer error must change while its inner scores remain identical. The regression suite performs this intervention.

## 3 · Reverse the temperature effect

Use seed 301 and 40 repetitions. Each repetition trains on six preparations spanning 17–23 °C. Signal equals the standard plus three, plus temperature minus 20, plus a shared uniform batch offset within ±0.5 and independent uniform reading noise within ±0.2. The new batch is at 23 °C. Test noise is uniform within ±0.5 per reading and identical across the two scenarios. Reverse only the sign of the test temperature contribution.

| Scenario | Thermal MAE minus signal MAE | Thermal wins |
|---|---:|---:|
| Stable | −2.694 | 40/40 |
| Reversed | +3.033 | 0/40 |

Temperature sits inside the training range in both cases. A range check cannot detect this change in relationship. The stress test was designed to expose dependence on that relationship. Its win counts say nothing about drift prevalence in a real population.
