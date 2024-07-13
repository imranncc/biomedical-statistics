# Which observations count?

## Count missing sweeps before estimating bias

Each fictional preparation supplies three standards. Losing B’s highest reading changes the denominator. The original mean offset is 62/18. Keeping every available reading gives 55/17. Excluding the incomplete sweep gives 44/15. The shifts are −0.209 and −0.511. Both remove information preferentially from a high-offset preparation.

Use `quality.audit` to count rejected groups. The normal reader still stops on the first invalid record. An audit cannot certify that missingness is random. The dropout experiment removes the highest level from each preparation in turn while leaving the original rows intact.

At the highest standard, two of six offsets exceed four units. The fitted Gaussian model puts half its mass above four because the sample mean equals four. The observed fraction uses a strict inequality. A fitted continuous tail cannot capture the mass at a rounded threshold. Inclusive quartiles interpolate at position (n−1)p using zero-based sorted positions. Variance divides by n−1.

## Ask one question at a time

The same six batch offsets support different summaries. They are deliberately constructed, so the following probabilities illustrate calculations only.

| Question | Assumptions | Example |
|---|---|---|
| Are nonzero signs balanced? | Independent fair signs under the null | Six positive offsets give 2/64. |
| Are larger absolute ranks concentrated on one side? | Independent symmetric differences around zero | Sum of positive ranks is 21. Both tails together give 2/64. |
| What mean is compatible with the data? | Independent normal batch offsets with common variance | Student interval at 95% is 1.546 to 5.343. |
| How sensitive is the mean to batch composition? | Empirical batches represent the population of interest | With seed 404, 2,000 resamples give percentile endpoints 2.167 and 4.778. |

The sign and rank calculations drop exact zeros. The signed-rank calculation averages tied absolute ranks and counts sign patterns by dynamic programming. It uses absolute distance from the null center. An all-zero vector has no informative signs. The mean calculation retains zeros. A zero standard error yields a null interval. Bootstrap samples preserve duplicates. Six preparations give poor information about rare tails.

## A different experiment with eight preparations

Imagine randomly allocating four of eight preparations to each of two cleaning procedures. The offsets in intensity units are [0, 1, 1, 2] and [2, 3, 4, 5]. Each key occurs once. These made-up values live in study.py. The descriptive probability that a left value beats a right value, with half credit for ties, is 0.03125.

The left-minus-right mean is −2.5. Welch’s approximate 95% interval runs from −4.455 to −0.545. Under the sharp null of no treatment effect, four of 70 possible allocations have an absolute difference at least as large as observed. The two-sided probability is 0.05714. These procedures use different assumptions and the randomization distribution is discrete. Choosing whichever result crosses a threshold would change the question after seeing the data. For the randomized design, report the allocation result alongside the effect size.
