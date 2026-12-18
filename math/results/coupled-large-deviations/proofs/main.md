# Proof `R-M6T3UZLP`

<!-- navigation -->
[Statement](../README.md) `R-M6T3UZLP` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Product recovery at positive heat time and the individual lower bounds.
<!-- /inputs -->

**Argument** All subarrays have the full array’s empirical limit. This gives the $\Gamma$ lower bound. Sampling from $P_t^*\mu$ gives simultaneous $L^1$ convergence on the prescribed subarrays by the product recovery criterion. Selection and diagonalization as $t\downarrow0$ give recovery at any finite-cost point.

For the closed upper bound, fix a number below the cost infimum. By entropy duality and the $\Gamma$ lower bound, each point of the closed set has a neighborhood and a continuous test function $v$ such that $B_N+\beta_N^{-1}(\widehat\mu v-\log m(e^v))$ eventually exceeds this number throughout the neighborhood. Use $v=0$ for $\beta=\infty$. Exponentiating reduces the local estimate to integrating $\exp(N\widehat\mu v)/m(e^v)^N$ against $m^N$, with integral one. Take a finite subcover.

For the open lower bound use the same smoothed product sample. Its average log density converges to the smoothed entropy, and the latter converges to the target entropy when finite by heat contraction and lower semicontinuity. The joint typical set has product probability tending to one. Changing back to $m^N$ there costs the smoothed entropy per label up to arbitrarily small errors. Send $N\to\infty$ first and $t\downarrow0$ second.

**Notes** For fixed positive $\beta$ the equivalent speed-$N$ cost is $D+\beta B$. Probability normalization subtracts the infimum. The proof requires only finitely many systems.

**References**

- [Comparison] [Berman, Theorem 3.2, p. 20, arXiv:1610.08219v1](https://arxiv.org/abs/1610.08219v1) — The single symmetric case assumes uniform quasi-superharmonicity. Prescribing different subsets of labels need not preserve symmetry.
