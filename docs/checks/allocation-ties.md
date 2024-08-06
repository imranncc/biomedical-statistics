# Do identical outcomes count as separate allocations?

Randomize the identities of the preparations. Two zero offsets and two offsets of two permit six equally weighted choices of two preparations. Four choices split the values evenly. Two put both zeros on one side. The two-sided probability at the largest difference is 2/6.

Enumerating unique value combinations would lose the fourfold weight of the mixed group. A separate boundary matters too. When all offsets match, every allocation ties the observed statistic and the probability must equal one.

## Archived negative control

Changing the tail comparison from inclusive to strict caused the check to fail. The archived fault tested the equality boundary. It did not simulate a different allocation design.

[Implementation](../../inference.py) · [Test](../../test_inference.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_inference.Allocations.test_keep_multiplicity
```
