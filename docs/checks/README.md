# Regression checks and the faults they caught

Each note explains a decision using a small fictional example. The linked tests passed in archived local runs. Each also failed when a specific fault was introduced in a disposable copy. The commands run the unchanged tests from the repository root after [setup](../../README.md).

- [Which observations leave the denominator?](missing-standard.md)
- [How much weight should a tied observation carry?](tied-ranks.md)
- [Do identical outcomes count as separate allocations?](allocation-ties.md)
- [Can an offset appear twice in one draw?](bootstrap-draws.md)
- [Why can a diagonal test miss the wrong matrix product?](covariance-order.md)
- [Why should two intervals share a center but differ in width?](future-noise.md)
- [Can the held-out response change the selected model?](hidden-response.md)
- [Would the comparison detect a missing reversal?](thermal-reversal.md)
