# Proof `R-WHXIU7QZ`

<!-- navigation -->
[Statement](../README.md) `R-WHXIU7QZ` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-RSA1B2TN](../../conditional-marginal-recovery/proofs/main.md) — Both uniform estimates, including pathwise localization and product recovery.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Continuity of dual energy on entropy sublevels.
- [R-WKMISS1Z](../../entropy-normalized-convex-sets/proofs/main.md) — Unrestricted limiting triples, faces and integrability thresholds.
- [R-P5K5D0FT](../../energy-graph-deviations/proofs/main.md) — Strict graph bounds and the variational argument for near optimizers.
<!-- /inputs -->

**Argument** Entropy comparison with a smooth reference $m$ gives $D_m\le(1+1/p)D_\nu+C$ by testing $\log(d\nu/dm)$, hence linear growth and continuity on sublevels. The common conditional marginal gives the forward estimate with almost sure $W_1$ error $o(1)$. The independent product $\sigma^N$ gives recovery by the strong law and the uniform root mean square bounds. Replacing $H_i/N_i$ by $H_i/N$ costs $o(1)(1+d_Q)$ in mean by those estimates and $N_i/N\to1$. Apply the convex set theorem and the joint graph principle.

For the local assertion take a smaller closed neighborhood inside the given one. For any law on a sufficiently small empirical neighborhood of $B$, the forward marginal $\rho$ stays inside this smaller neighborhood almost surely. Increase $b$ to a nonnegative number strictly below one if necessary. Then $\mathbb E_Q c\cdot\mathbf h_k\le (b+o(1))d_Q+O(1)$, proving the mass bound by entropy duality.

For the upper bound on the rate, take shrinking events and choose nearly optimal laws with bounded entropy per point as in the graph principle. The corresponding graph laws are tight: the entropy of $\rho$ is bounded in expectation, and the energy is continuous on entropy sublevels. Limits concentrate on $\mathcal F$ over $B$ by the vanishing errors. The function $D_\nu-c\cdot\mathbf E$ on the smaller neighborhood, extended by infinity at infinite entropy, has compact sublevels by the strict bound. Its lower semicontinuity and the forward inequality give the asserted upper rate. For the lower bound take product recovery at any finite-cost graph point and condition on a small open ball as in the graph principle.

**Notes** The local upper bound takes the upper limit in degree before shrinking neighborhoods. A conditional law over an exact moving constraint requires a separate recovery proof.
