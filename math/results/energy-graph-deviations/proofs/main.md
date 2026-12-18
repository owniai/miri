# Proof `R-P5K5D0FT`

<!-- navigation -->
[Statement](../README.md) `R-P5K5D0FT` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WKMISS1Z](../../entropy-normalized-convex-sets/proofs/main.md) — Convergence of support functions, the description of limiting triples, and recovery at the minimal entropy.
<!-- /inputs -->

**Argument** When the support function exceeds one, the reciprocal finite-level thresholds eventually exceed one, so the full tilt is not integrable. If the graph cost were bounded below, a slope of one would be admissible in the support formula, a contradiction.

For $s_B(c)<b<1$ the support formula gives compact cost sublevels. Also $\mathbb E_Q c\cdot\mathbf h_k\le b d_Q+C_b$ uniformly for large $k$, since any violation with diverging additive error would give a limiting point on the face with $c\cdot z\ge b$. On any event the normalized log mass is the supremum of $\mathbb E_Q c\cdot\mathbf h_k-d_Q$ over finite-entropy laws carried there, by truncation. Hence the mass is at most $e^{NC_b}$, and near-maximizers have bounded entropy per point if the normalized log mass stays bounded below. For a closed event in $\mathcal Y$, any graph law obtained in the limiting triple formula is supported on the event, and $c\cdot t-d\le-\int\mathcal J_{B,c}\,d(\mathcal G_*\Pi)-(1-s_B(c))(d-D_\Pi)$.

For the lower bound, fix a graph point in the open event. Use the recovery law in the limiting triple formula with $\Pi=\delta_\sigma$ and $d=D(\sigma)$ at that point. Condition on a small ball about the point contained in the event, so that the tilt varies arbitrarily little. This increases the entropy per point by at most $o(1)$ by the chain rule and $d_Q\ge-o(1)$. Explicitly, conditioning on a set of probability $p\to1$ gives $p d_{Q\mid A}\le d_Q+H(p)/N+(1-p)N^{-1}\log\|\lambda_k\|$, where $H(p)$ is binary entropy. This proves the lower bound after shrinking the ball. The closed estimate also bounds the total mass with the same limiting exponent, so normalization subtracts the minimum cost.

**Notes** The measures are unnormalized. This proof gives no endpoint conclusion. The local product argument requires extra localization and is recorded separately.
