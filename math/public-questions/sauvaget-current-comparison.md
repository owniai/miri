# Convergence of flat area currents · Sauvaget, Conjecture 1.2 `Q-MGDWMQ69`

[Home](../../README.md) · [Results](../../RESULTS.md) · [Completion key](../../RESULTS.md#public-questions)

**MSC 2020** · Primary: `32G15` · Secondary: `32U40`, `14H10`

**Question** For $t_i\ge0$ in turns, $\sum_i t_i<2g-2+n$, and $0\le d\le 3g-3+n$, does the limsup in Definition 1.1 give the current of $\frac{1}{d!}(\omega_t/(4\pi^2))^d$ against every smooth complementary test on the stable compactification?

**Source** [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — arXiv:2405.10869v1, (1), Definition 1.1 and Conjecture 1.2, pp. 1–3.

**Completion** Partial · Affirmative

**Answer and scope** Yes for positive angles, including integral turns, and for unmarked curves. At a cusp the original area is infinite on a dense open set of the full bundle. The continuous extension in the angles agrees with the large-order limit obtained by removing the cuts at equal logarithmic depth at each order. A uniform lower curvature bound suffices for weak convergence with varying cutoffs. With no prescribed curvature budget, the positive monotone class gives cutoff independence exactly when the $(D-d,D-d)$ component of the test is $dd^c$-closed.

Read (5) on the projective bundle specified by $p$. We use the relative Goldman form pulled back by holonomy, normalized by the small-angle Weil–Petersson form. We do not assume nondegeneracy. Wherever the uncut comparison holds, the limsup is a limit in coefficientwise $L^1$ after extension by zero to the stable compactification. The tests need not be closed.

**At zero angles** the allowed leading term $a(dz/z)^k$ contributes a logarithmically divergent area when $a\ne0$. There is no uncut curvature comparison on this open set. The predicted current is the unique continuous extension of the positive-angle answer. It has the following realizations:

- Keep ordinary area but impose log orders $1\le m_i=o(k)$ at cusps. The coefficientwise $L^1$ conclusion holds on this smaller bundle with its own curvature exponent.
- Keep the full bundle and the original exponent. Multiply the area density at each cusp by $r_j^2/(r_j^2+e^{-2R_{j,k}})$ with fixed smooth defining norms as in the boundary theorem. The same $L^1$ conclusion holds as $k\to\infty$ and $\min_jR_{j,k}\to\infty$, with no restriction on relative rates. The hypotheses including (C1) cover more general factors.
- At each sufficiently large fixed $k$, use the rational factors above or $r_j^{1/R_j}$ with fixed defining norms and constant depths. Take the curvature powers, push forward and extend by zero **before** sending all depths to infinity at the same rate $R_j=R$. This limit on the compactification exists and is independent of the defining norms. Its large-$k$ limit gives the same answer. If the depths tend independently to infinity, every cluster current agrees over smooth curves with the one obtained by raising the zero log orders to one. The boundary difference from that current is $O(1/k)$ in total variation, sharp already in degree one. This is not a rate for the joint limit. In degree two different fixed ratios of depths can give different currents at the same $k$.

Keep the ceiling orders with at least one cusp. Write $\eta$ for the $(D-d,D-d)$ component of a smooth test, and prescribe finite numbers $\kappa_k\ge1$. For a cutoff area $I_k$, consider $dd^c\log I_k\ge-C\kappa_k p^*\Lambda$ under the continuity, exhaustion and growth hypotheses in the flat area comparison, with $C$ independent of $k$. If $dd^c\eta\ne0$, convergence to the predicted value for **every** such sequence holds exactly for $\kappa_k=o(k)$ in degree one, and for bounded $\kappa_k$ in each higher degree. This guarantee on smooth tests is stronger than uniqueness among finite limits: the latter requires only $\liminf_k\kappa_k/k=0$ in degree one or $\liminf_k\kappa_k<\infty$ in higher degrees. The counterexamples can be chosen positive and monotone, with smooth convergence away from the cusp sections. With no common growth restriction, two such exhaustions on the four-pointed sphere with turns $(0,0,0,3/2)$ have the same limiting signed total $-1/4$ but differ by $1/2$ on a fixed smooth test.

<!-- contents -->
## Results

- [Flat area curvature converges to Weil–Petersson powers](../results/flat-area-comparison/README.md) `R-VHGAOMWN` · Additional MSC: `14C17` · [Proof](../results/flat-area-comparison/proofs/main.md) · [Proof route](../results/flat-area-comparison/PROOF-ORDER.md)
<!-- /contents -->
