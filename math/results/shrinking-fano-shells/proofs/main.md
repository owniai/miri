# Proof `R-CIEJGL4J`

<!-- navigation -->
[Statement](../README.md) `R-CIEJGL4J` · [Q-03KND6W0](../../../public-questions/microcanonical-right-shells.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-TOZ6TBCJ](../../fano-right-shells/proofs/main.md) — Use the klt power bounds and the exact-energy optimizer identified for the fixed Fano right shell.
- [R-FIWMCX1V](../../shrinking-energy-windows/proofs/main.md) — Apply the mass formula and conditional rate for positive-energy shrinking intervals.
<!-- /inputs -->

**Argument** The log resolution power bounds from the fixed Fano argument apply to the same volume. The unique minimizer $\mu_e$ of $D_\nu$ on $\{E\ge e\}$ has energy $e$, so it is also the unique minimizer on $\{E=e\}$. Apply the shrinking-window principle with $A=\{e\}$: $d_A=D_\nu(\mu_e)$, giving the same volume exponent as for a fixed right shell. The good conditional rate vanishes only at the lift of $\mu_e$ and hence has a positive gap outside the inverse image of any weak neighborhood of $\mu_e$ under pushforward. The shell is unchanged on pullback, since the sections and their Hilbert norms agree exactly.

**Notes** The shell principle uses the actual determinant energy inside each shrinking window. A deterministic Gram error can exceed the width. The shrinking-energy theorem requires a positive limiting energy.

**References**

- [Question] [Berman, Beijing J. Pure Appl. Math. 3 (2026), 217–285](https://doi.org/10.4310/BPAM.260420235225) — Conjecture 1.6, §1.3, p. 224, (1.14), on fixed right shells.
