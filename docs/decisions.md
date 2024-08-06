# Design decisions

## ADR 01 · Keep preparations intact

Proposed for the synthetic study. Random row splits answer a question about new readings from familiar preparations. Holding out a whole preparation addresses transfer to a fresh batch. With three levels per preparation this sacrifices training rows and makes fold estimates sensitive to a single unusual batch. Show every fold. The validation tests inspect both training partitions and held-out errors. Revisit if the deployment question becomes repeated readings of a fixed standard.

## ADR 02 · Refuse unidentified corrections

Proposed for both regressions. A minimum-norm fit could produce predictions when temperature duplicates signal. The division of their effects would depend on predictor units. Require full rank with a conditioning guard and report no comparison if a fold fails. A thin decomposition also gives leverage without explicitly inverting a cross-product matrix. The cutoff depends on units. Reassess scaling before expanding the input range. The near-collinear grid and the training-only failure case protect this choice.

## ADR 03 · Separate direction from magnitude

Proposed for raw bias. A paired mean test uses magnitudes but needs stronger distributional assumptions at six batches. An exact sign test remains simple to audit and loses power for consistent large effects mixed with small reversals. Include the offsets and median so the cost is visible. Four positive batches give 0.125 even with twelve readings. Revisit if a justified noise model or a measurement resolution for ties becomes available.

## ADR 04 · Keep uncertainty models separate

Proposed for the two data contracts. Treating all 18 sweep readings as independent would make familiar textbook intervals easy to print but mask correlated errors. A cluster model would require stronger assumptions and more preparations to assess them. Use a second single-reading design for the interval example. Test duplicate rejection and future-response width. Revisit when independent replication supports explicit covariance modeling.

## ADR 05 · Charge selection to the training set

Proposed for comparing shapes. Selecting the smallest outer score would reuse the same evidence for both choice and evaluation. Nested splits spend extra fits and have fewer inner training batches. They keep the outer target unseen until scoring. An intervention on D protects the boundary. Revisit when a separate external validation population exists.
