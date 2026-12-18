# Proof `R-VBLC4HZM`

<!-- navigation -->
[Statement](../README.md) `R-VBLC4HZM` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Let $Q_k$ denote the ordinary conditional law on configurations. The volume formula gives $N^{-1}D_{\nu^{\otimes N}}(Q_k)=-N^{-1}\log\nu^{\otimes N}\{H_k\in I_k\}\to d_A$. Suppose the law of the empirical measure converges along a subsequence to $\pi$. By the rate bound, this limit is supported on the minimizer set. Comparing sampling with and without replacement gives weak convergence of the $l$-point marginals to the stated mixture.

To obtain convergence in total variation, take a finite partition of the space of probabilities into $\pi$-continuity cells of diameter at most $\delta$. Fix a cell $C$ of positive limiting mass and condition further on the empirical measure lying in this cell. The entropy per particle of the conditional law relative to $\nu^N$ still tends to $d_A$, since the extra log probability is bounded. Symmetry and superadditivity over $\lfloor N/l\rfloor$ blocks bound the limsup of the $l$-point entropy by $ld_A$. The weak marginal limit $P_C$ is the mixture for $\pi(\cdot\mid C)$. Apply Pinsker’s inequality to the conditional marginal and to $P_C$, in each case taking their midpoint as the reference measure. Lower semicontinuity of the entropy of the midpoint then bounds the limsup of the squared total variation distance between the two measures by a universal constant times $ld_A-D_{\nu^l}(P_C)$.

Average over the cells and let $\delta$ tend to zero. For $\pi$-almost every $\rho$ the corresponding $P_C$ tends weakly to $\rho^{\otimes l}$, so its entropy tends to $ld_A$ by lower semicontinuity and convexity. Cells of limiting mass zero contribute nothing. This proves total variation convergence.

**Notes** Beyond the uniqueness range, convergence of the mixing law itself is not asserted.
