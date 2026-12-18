# Proof `R-QSBUE0WG`

<!-- navigation -->
[Statement](../README.md) `R-QSBUE0WG` · [Q-NDK3SZD9](../../../public-questions/calabi-yau-potential.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-Q8D07CLI](../../finite-entropy-mean-energy/proofs/main.md) — Mixed integrability, convergence of the means and continuity of the centering functional.
- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Heat recovery for the possibly singular equilibrium measures in the supporting inequality.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Envelope energy, its derivative and its dual.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Compactness in all finite powers.
<!-- /inputs -->

**Argument** All mixed integrals are absolutely convergent by the finite-entropy product estimate. Thus $U_k$ is $\theta$-psh by the submean inequality and the uniform upper bound for $f$ at fixed $k$. With $M_N(\mu)=-\int f\,d\mu^N/N$, along $\mu_t=\mu+t\sigma$ with $\sigma=\nu-\mu$ and $\nu$ smooth positive, $M_N(\mu_t)$ has derivative $-\sigma U_k$ at zero. For $N\ge2$ its second derivative is $N-1$ times the average under $\mu_t^{N-2}$ of $-\iint f(x,y,\mathbf z)d\sigma(x)d\sigma(y)$.

For almost every $\mathbf z$ project the remaining evaluation vectors onto the two-dimensional orthogonal complement of the fixed ones. Write $b_x$ for the projection and $w_x=b_x/|b_x|$. Up to a constant the squared determinant is $|b_x|^2|b_y|^2(1-|\langle w_x,w_y\rangle|^2)$. Each negative logarithm is bounded below on the slice, so integrability of the sum implies integrability of each term against $(\mu+\nu)^2$. The single-variable terms cancel. Expanding the last logarithm gives nonnegative contributions since

$$
\iint|\langle w_x,w_y\rangle|^{2l}d\sigma(x)d\sigma(y) =\left\|\int(w_xw_x^*)^{\otimes l}d\sigma(x)\right\|_{\mathrm{HS}}^2 .
$$

Dominated convergence on each slice and Fubini give convexity, immediate also for $N=1$.

The pairing bound on the supremum-zero $\theta$-psh functions makes $U_k-\mu U_k$ precompact in every finite $L^p(m)$ with $\mu u=0$ at every limit $u$. Write $F(v)=\mathcal E(P_\theta v)$ and $E=\mathcal E^*$. Passing to the supporting inequality $M_N(\nu)\ge M_N(\mu)-\sigma U_k$ gives $E(\nu)+\nu u\ge E(\mu)$ for all smooth positive $\nu$. Take continuous $u_j\downarrow u$. The infimum with $u_j$ replacing $u$ is $\mathcal E(P_\theta u_j)$ by testing on heat regularizations of $dF(u_j)$ and using the product recovery criterion. Since $u\le P_\theta u_j\le u_j$, decreasing continuity gives $\mathcal E(u)\ge E(\mu)$, even a priori allowing $-\infty$. Thus $u$ attains the dual supremum and equals $\phi$ by Berman–Boucksom–Guedj–Zeriahi, Theorems 4.1 and 4.7.

**Notes** The derivative is one-sided at a density vanishing on open sets. Smooth positive test laws suffice. The normalization uses log squared norms and only one factor $1/k$.

**References**

- [Question] [Berman, Conjecture 6.1, p. 34, arXiv:1609.05422v1](https://arxiv.org/abs/1609.05422v1) — the smooth Calabi–Yau representation problem.
- [Result + Comparison] [Berman, (3.6)–(3.9) and Theorem 3.3, arXiv:2112.04791v2](https://arxiv.org/abs/2112.04791v2) — Normalization and the earlier conditional result: Theorem 3.3 assumes the fixed zero-free neighborhood in (3.9) for the smooth tests.
- [Berman–Boucksom–Guedj–Zeriahi, Theorems 4.1 and 4.7, arXiv:0907.4490v1](https://arxiv.org/abs/0907.4490v1) — the variational characterization and uniqueness in finite energy.
