# How much weight should a tied observation carry?

Assign each tie its average rank and keep the individual sign choices. For magnitudes 1, 1, 2, 4, 4 the ranks are 1.5, 1.5, 3, 4.5, 4.5. Doubling them gives integer weights for counting sums without rounding.

The test supplies those five ranks independently. It enumerates all 32 sign patterns and compares the exact two-sided tail for each one with the dynamic program. This catches errors hidden by an example where every sign agrees.

## Archived negative control

Giving each tie the first position in its group broke the exhaustive comparison. The check addresses ranking and tail arithmetic. Symmetry of the underlying differences remains a design assumption.

[Implementation](../../inference.py) · [Test](../../test_inference.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_inference.Rank.test_match_exhaustive_signs
```
