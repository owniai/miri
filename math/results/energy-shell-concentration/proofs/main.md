# Proof `R-XH73ZCRI`

<!-- navigation -->
[Statement](../README.md) `R-XH73ZCRI` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-BEYNNCAQ](../../weighted-determinant-graph/proofs/main.md) — Use the actual-norm graph bounds, the finite-entropy energy range and the two endpoint approximations.
- [R-VBLC4HZM](../../conditional-shell-marginals/proofs/main.md) — Convert the shell mass and conditional empirical rate into total variation convergence of the fixed marginals.
<!-- /inputs -->

**Argument** For a fixed interval the graph upper bound on its closure applies. For the lower bound use the energy graph's endpoint approximations. At a finite upper endpoint mix toward the zero-energy equilibrium law; at a nonnegative lower endpoint use the sign of the centered density perturbation that increases energy. In either case the approximants enter $I$, with convergence of entropy and of the empirical target in the weak topology. The graph lower bound applies to the perturbed law.

Thus the bounds for the event $H_k\in I$ with an empirical constraint have cost $D_\nu$ on the finite-entropy part of $E^{-1}(A)$ and infinity elsewhere. The condition $I\cap(0,\infty)\ne\varnothing$ gives a finite infimum. Passing from $\nu^{\otimes N}$ to $dV^{\otimes N}$ adds $\log dV(X)$ per point. Compact graph sublevels ensure attainment and goodness. Normalizing by the total shell mass gives the stated rate. The volume formula and the conditional large deviation principle now give the total variation assertion by the conditional marginal argument.

**Notes** Beyond the uniqueness range, convergence of the mixing law itself is not asserted.

**References**

- [Comparison] [Berman, Theorems 1.1 and 1.7, pp. 221, 224](https://doi.org/10.4310/BPAM.260420235225) — Theorem 1.1 gives the low-energy volume asymptotics for fixed left shells. Theorem 1.7 treats fixed right shells on the projective line below the critical energy and assumes positive curvature for empirical concentration.
