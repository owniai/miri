# Proof `R-5Z8VVGOD`

<!-- navigation -->
[Statement](../README.md) `R-5Z8VVGOD` · [Q-EGOC1SBM](../../../public-questions/empirical-rate-on-the-zero-moment-fibre.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-5OIZ8QSN](../../two-pointed-sphere-rates/proofs/main.md) — Use the two-shift reserve and conditional density estimates.
<!-- /inputs -->

**Argument** With exponentially high probability the sum of absolute deviations within both groups from their medians is at most $LN$ for fixed large $L$, and both outward medians exceed $N^2$. Indeed the first failure is covered by the moment tail in the reserved weight estimate, up to rounding. For the second, the middle coordinate bound and ordering imply at least one rounded shift of size at most $N^2+2$ in the tube. In the reserved weight estimate this replaces one factor $e^{N\chi_N}$ by a polynomial factor, giving a strict loss in the upper bound.

On this good set use outward medians $s_\pm=\pm m_\pm$ and relative positions in each group as coordinates, omitting the zero deviation. On each ordering the absolute Jacobian is one. All $s_\pm>N^2$ are admissible since centering fixes the middle coordinate at $O(Ne^{LN-N^2})$. By the cylinder density and the radial identity the conditional density of the shifts is proportional, uniformly in the other free variables, to
$(1+o(1))\exp[-a \ell\eta_N(s_-+s_+)]$.
Indeed only $aN\eta_N S$ varies appreciably. The Jacobian is $(2+o(1))N$ and all cross $J$ terms and changes in $B,W$ cost $o(1)$ even before division by $N$. Since $a \ell\eta_N N^2\to0$, normalization gives the assertion.

**Notes** The argument does not apply at the constant inverse temperature $t_N=2$.
