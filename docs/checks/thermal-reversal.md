# Would the comparison detect a missing reversal?

Keep the fitted models and test noise paired across scenarios. Reverse the temperature contribution in the second scenario. If both scenarios inadvertently use the same direction, a convincing stable result can conceal a broken stress test.

The regression check uses seed 301 and 12 repetitions. It requires 12 thermal wins under stable drift, zero after reversal and a reversed mean error penalty above two units. It also repeats the call to check reproducibility. The longer demonstration uses 40 repetitions.

## Archived negative control

Using the stable direction in both scenarios failed the reversal check. The experiment establishes sensitivity to a constructed change. It gives no estimate of how often that change occurs.

[Implementation](../../experiments.py) · [Test](../../test_experiments.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_experiments.Transfer.test_reversal_flips_advantage
```
