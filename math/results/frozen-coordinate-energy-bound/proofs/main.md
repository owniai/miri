# Proof `R-48ICC0CB`

<!-- navigation -->
[Statement](../README.md) `R-48ICC0CB` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** In an orthonormal basis let $G_{k,v}$ be the Gram matrix for $h^ke^{-kv},m$.

Apply the unweighted submean bound in the fixed coordinates, then insert $e^{-kv}\ge1$ there. Thus $\int e^{-kNh_k-k\sum_{j\in J}v(x_j)}\,dm^J\le k^{O(N)}N!\det G_{k,v}$. Entropy duality gives the assertion with $-(kN)^{-1}\log\det G_{k,v}$ in place of $\mathcal E(u)$. The proof of Proposition 4.2 of Zhang bounds this term below by $\mathcal E(u)$ for $v=(1-\tau)u$ when $k\tau\theta\ge-\operatorname{Ric}(\theta)$ and the normalized reference Bergman density is at most $1/(1-\tau)$ relative to $m$. Both hold for $\tau=C/k$ by compactness and the first two terms of the smooth expansion of Zelditch (Theorem 1).

**Notes** The rate $C/k$ uses the proof of the comparison and the smooth expansion. A fixed-error formulation by itself would be insufficient. The marginal term vanishes when $J$ is empty.

**References**

- [Zhang, proof of Proposition 4.2, arXiv:2102.02438v3](https://arxiv.org/abs/2102.02438v3) — the two sufficient inequalities for the contraction parameter.
- [Zelditch, Theorem 1, arXiv:math-ph/0002009v1](https://arxiv.org/abs/math-ph/0002009v1) — the positive-line-bundle Bergman expansion, with the volume rescaled to probability.
