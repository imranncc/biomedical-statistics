# Why can a diagonal test miss the wrong matrix product?

For a full-rank design X = QR, let B be the inverse of R. The coefficient covariance is s²BBᵀ. Reversing the factors also gives a symmetric matrix and can agree on an orthogonal grid. A symmetry check alone is too weak.

Use the nine fictional independent readings to form the centered design separately. Multiplying the returned covariance on the left by XᵀX should give s²I. The test checks the full matrix with an absolute tolerance of 1e−10 and NumPy’s default relative tolerance.

## Archived negative control

Reversing the factors to BᵀB failed the design identity. This checks the computation conditional on the model. It cannot establish that a set of measurements is independent.

[Implementation](../../diagnostics.py) · [Test](../../test_diagnostics.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_diagnostics.Coefficients.test_covariance_matches_design_identity
```
