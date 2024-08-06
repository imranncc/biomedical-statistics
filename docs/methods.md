# From a sweep to a report

## Input and units

The hand-written example uses no observations from people or instruments. Each row combines one known phantom standard with a simultaneous signal and temperature. Batch letters identify independent preparations. The offset generally grows in warmer batches. Small deviations break a perfect linear relation. There is no random generator or hidden input.

Use UTF-8 CSV with the exact header in the example. Each single uppercase ASCII batch letter must occur once at each level 1, 2 and 3. The corresponding reference values are exactly 20, 40 and 60 intensity units. Signal ranges from 0 to 100 in the same units and temperature from 10 to 40 degrees Celsius inclusive. These are fixture constraints. Importing malformed numbers, missing pairs or extra columns fails the entire read. The analysis requires three or more complete batches and identifiable models in every fold.

## Python interface

Pass a text stream to `bench.read`. It returns a list of immutable readings sorted by batch and level. Use that validated list for all downstream calls. The lower-level numerical functions trust their caller. They do not parse or repair data.

* `bias.summarize(rows)` averages signal minus reference within each batch. The median includes zeros. For the sign test, omit exact zero offsets. With n remaining independent fair signs and k the smaller sign count, double the binomial lower tail through k and cap at one. All ties give a null p-value in JSON. Near-zero values count by their computed sign. The test concerns direction conditional on a nonzero offset, irrespective of magnitude.
* `calibration.fit(rows, thermal=True)` solves least squares for reference using an intercept, centered signal and optionally centered temperature. For a reading, subtract the stored center from its predictors, multiply by the slope vector and add the intercept. The temperature slope has units of intensity per degree Celsius. Predictions remain unbounded. The implementation uses a thin singular value decomposition. Reject a smallest-to-largest singular value ratio at or below 1e-10 in the specified units.
* `validation.compare(rows)` returns absolute errors averaged within batch for the identity rule and each fixed model. Each batch gets equal weight in the final mean. Recompute centers and coefficients on each training partition. Never tune against the held-out batch.
* `report.analyze(rows)` assembles schema 1. The raw block holds the offset map, median, sign counts and two-sided probability. The validation block holds folds and means. The thermal block stores the full fit, including center in signal and temperature order, coefficients beginning with the intercept and one diagnostic per row.

## Inspect the fit

A positive residual means the fitted value undershoots the reference. This sign convention differs from the raw offset. Residual scale is the square root of squared residuals summed and divided by n minus p, with p including the intercept. Leverage is the squared row norm of the retained left singular vectors. It sums to p and measures unusual predictor position. It cannot establish influence on its own.

For a hand check, take all four combinations of x and t equal to ±1. Set the response to 40 + 2x − 3t + xt. The interaction is orthogonal to the fitted columns. Residuals are ±1, the residual scale is 2 and each leverage is 0.75. Using the training root mean square would give 1.

The diagnostics describe a fit to all rows. Within-batch dependence and overlapping training sets make naive independent-row uncertainty estimates misleading. No slope significance, independent replication or external validation is claimed.
