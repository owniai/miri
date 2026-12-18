# Proof `R-EN2J6OPZ`

<!-- navigation -->
[Statement](../README.md) `R-EN2J6OPZ` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — Strictness at large degrees in the uniformly stable branch.
- [R-0743C3J7](../../divisorial-basis-limit/proofs/main.md) — Identification of the limit of basis thresholds with the valuative threshold.
- [R-N7AEA5S7](../../optimal-valuations/proofs/main.md) — Matching of optimal divisors and usable cocharacters, including the ordinary weight shift.
- [R-81GNHYBD](../../common-threshold-formula/proofs/main.md) — Boundary-table integrability criterion and the product upper bound.
<!-- /inputs -->

**Argument** If $\delta>1$, threshold convergence gives both strict inequalities and there are no optimal directions. Otherwise the finite-divisor and shared-table formulas apply. A usable integral cocharacter gives a nontrivial divisorial valuation and conversely every optimal divisor gives such a special degeneration. The ordinary section weights sum to $kN(S_k-A)$, including large reflexive degrees by base change. Thus the last three tests agree. The product upper bound gives necessity for Gibbs stability.

For a torus choose a smooth fan refining the monomial orbit graph and inverse projective matrix map over the affine chart. An invariant top form has a simple pole on each toric boundary component, hence $A_E=0$ and the two minima coincide.

For Gorenstein $Y$ the Euler total weight on each integral direction is polynomial for all integral arguments. For each residue class modulo a sufficiently large very ample degree $p$ resolve the corresponding coherent sheaf on the projective embedding by sums of equivariantly twisted line bundles, using a graded free resolution with homogeneous weight generators. Euler ranks on projective space are binomial polynomials and Euler weights equal rank times the twist degree times the mean coordinate weight, by symmetry of monomials and Serre duality for negative twists. Additivity gives the assertion on residue classes. Repeat with $p+1$. The two sets of residue polynomials agree by infinite intersections. Vanishing and equivariant Serre duality give roots $0,-1$. High-degree section weights thus either vanish identically or grow at least quadratically in magnitude.

On the finite collection of rational cones of usable directions, it suffices to test finitely many rays. A cone containing a line precludes strictness. Otherwise strictly negative weights on all rays are at most $-c k^2$ on unit usable directions at large successful degrees, with fixed $c>0$. The root at zero uses vanishing and constants, and that at $-1$ uses the natural canonical lift. Each boundary direction is usable after compact conjugacy. Hence $A_E-w_E(k)/k>0$ for every entry, proving $\gamma_k>1$.

**Notes** For a noncommutative group on a non-Gorenstein limit the determinant sign alone need not dominate the Haar exponent in this argument. Strictness is tested separately at each sufficiently large level.

**References**

- [Blum–Liu–Zhou, Theorem 1.1(1), concluding assertion and Proposition 2.5](https://arxiv.org/abs/1907.05399v3) — A computing divisor gives a special degeneration preserving the threshold. The central valuation and the Futaki formula recover the converse for a semistable limit.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Equivalence of K-polystability and existence of a weak Kähler–Einstein metric.
