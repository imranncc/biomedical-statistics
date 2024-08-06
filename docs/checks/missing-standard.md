# Which observations leave the denominator?

Keep both deletion estimates visible. A lost high reading changes the weight of its entire preparation if the other two readings remain. Removing the entire preparation keeps the remaining groups balanced but discards two usable measurements.

The fictional sweeps start at 62/18. Losing B’s largest standard leaves 55/17 across available readings. Dropping all of B leaves 44/15. The check subtracts the original mean from each fraction. Both shifts are negative, so a check of direction alone would miss a denominator error.

## Archived negative control

The altered calculation used the available-reading mean for both shifts. The denominator check failed. Neither deletion rule establishes that missing readings are representative.

[Implementation](../../quality.py) · [Test](../../test_quality.py) · [All checks](README.md)

```sh
python -B -m unittest -v test_quality.Dropout.test_different_denominators
```
