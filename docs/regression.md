# Can the fitted line be checked independently?

## Account for all variation

Center signal x and standard y. Divide their cross-product sum by the centered signal sum of squares to obtain the signal-only slope, 0.96538. Undo centering for the ordinary intercept, −1.94035. This differs from the fitted response at the signal mean. The correlation is 0.99474 even though a correction can hurt the coolest batch.

The centered target sum of squares is 4,800. Explained variation contributes 4,749.664 and squared residuals contribute 50.336. The descriptive residual scale is √(50.336/16) = 1.774. The divisor reflects the intercept and slope. Repeated observations share preparation effects, so the sweep results describe the fitted sample.

## Track unusual observations

The ordered diagnostic pairs every residual with a standard normal quantile at (i + 0.5)/n, starting at i = 0. The residuals stay in intensity units. Compare shape after allowing for scale. Preserve batch and standard identities when sorting. This is a graphical check in tabular form.

Leverage measures a location in predictor space. To measure sensitivity, delete each full preparation and evaluate the new fit at all original points. Removing D moves the prediction at D’s first level by about 0.686 units. A point can have high leverage and lie on the line exactly. Deletion measures model dependence and supplies no automatic exclusion rule.

## Independent calibration example

The second CSV contains nine invented preparations with one measurement each. A repeated batch key stops this analysis. The example treats the known standard as a response in an illustrative conditional linear model. Physical standards were chosen by construction. Gaussian response errors, independence, constant variance and a correct linear mean are modeling assumptions for this exercise. The intervals have no demonstrated physical coverage.

Fit with centered signal and temperature. For design X = QR, the estimated coefficient covariance is s² R⁻¹ R⁻ᵀ. The design check multiplies the covariance by XᵀX and expects s²I. The six residual degrees of freedom determine the Student cutoff. Intervals are pointwise.

At signal 43 and temperature 21 °C, the fitted response is 40.110. For the centered query vector v including an intercept, the mean variance is vᵀCov(β)v. A new independent observation adds s². The resulting 95% intervals are 39.518–40.702 for the mean and 38.237–41.983 for the future response. The marginal range flag detects individual predictors outside training bounds. It cannot test joint support or guarantee safe extrapolation.
