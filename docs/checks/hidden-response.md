# Can the held-out response change the selected model?

Choose the shape using only the training preparations. A test that compares only the winning name can miss leakage when the ranking stays the same.

In memory the test replaces every reference for D with zero. For the fold holding D out, all inner scores and the selected shape must remain identical. The evaluation error must increase by more than 20 units. That last assertion checks that the intervention actually reached scoring.

## Archived negative control

Passing the complete dataset to shape selection failed the intervention check. This is one targeted leakage check. It does not rule out every possible route for information to cross a split.

[Implementation](../../experiments.py) · [Test](../../test_experiments.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_experiments.Nested.test_outer_response_is_invisible
```
