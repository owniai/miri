# Proof `R-KKAXVUQB`

<!-- navigation -->
[Statement](../README.md) `R-KKAXVUQB` · [Q-S2YXBNR4](../../../public-questions/negative-inverse-temperatures.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-DT0OGD6S](../../heat-flow-and-empirical-matching/proofs/main.md) — Matching error at fixed positive time and the one-sided heat inequality.
- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Independent mean convergence for each smoothed law.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Holomorphic specialization and identification of the dual limit.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Uniform continuity on entropy sublevels.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Joint graph upper bound and exponential growth control at a slightly larger tilt.
- [R-QVFO2EEC.b](../../negative-temperature-intervals/proofs/main.md#part-b) — Normalizing pressure for the fixed negative inverse temperature.
<!-- /inputs -->

**Argument** At fixed $t>0$, heat matching gives $|H_t/N-M_N(P_t^*\widehat\mu)|\le L_te_N\to0$. The means on the right converge uniformly to $E(P_t^*\widehat\mu)$ by equicontinuity, compactness and the product limit for smoothed measures. Apply the strict joint closed bound to $|h_k-E(P_t^*\widehat\mu)|\ge\eta/2$, subtracting the limiting normalizing pressure. On each cost sublevel the entropy is bounded by the strict slope inequality. Heat contraction keeps it bounded, and continuity of $E$ on this compact set gives uniform convergence $E(P_t^*\rho)\to E(\rho)$. The cost infimum over the closed event therefore tends to infinity.

Write $a=-\beta$ and take $a<b<\delta(L)$. The pressure bounds at both tilts give $\mathbb E_{Q_k}e^{N(b-a)h_k}\le e^{CN}$ for large degrees, hence uniform integrability of the positive parts. The one-sided bound $-o(1)\le H_t/N\le h_k+Ct$ gives convergence of the mean error. For $Z_t=\int e^{aH_t}dm^N$, Jensen and the same upper bound give $a\mathbb E_{Q_k}(H_t-H)/N\le N^{-1}\log(Z_t/Z_0)\le aCt$.

**Notes** The degree tends to infinity first. An empirical large deviation principle alone would not control the energy coordinate on the closed event.
