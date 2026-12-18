# Proof `R-ZZYV3AAU`

<!-- navigation -->
[Statement](../README.md) `R-ZZYV3AAU` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-DT0OGD6S](../../heat-flow-and-empirical-matching/proofs/main.md) — Uniform matching, a common lower bound and the heat bias for bounded densities.
<!-- /inputs -->

**Argument** Assume first the convergence of the means. The energies have a common lower bound. The heat equation makes $M_N(P_t^*\mu)-Ct$ nonincreasing in $t$, and the fixed-time limits are continuous. Hence the stated supremum defines a lower semicontinuous $E$. By the heat bias bounds, it is finite on bounded densities and equals their limiting mean. Apply the heat matching inequality at fixed time to any sequence with empirical limit $\mu$ and then let $t\downarrow0$. This gives the $\Gamma$ lower bound.

For a bounded density use prefixes of one infinite independent sample. The strong law and the lower bound give $(E(\mu)-h_N)_+\to0$ almost surely and in mean. Convergence of the means controls the other part. This produces recovery sequences for bounded densities. For any $\mu$ of finite energy, use $P_t^*\mu$ and diagonalize, since $E(P_t^*\mu)\to E(\mu)$. At infinite energy any empirical approximation suffices.

Conversely, compactness and the $\Gamma$ lower bound give a uniform lower bound. A recovery sequence in the heat matching inequality gives $\limsup_N M_N(P_t^*\mu)\le E(\mu)+Ct$ at each finite-energy point. Using one such point at fixed $t$ bounds $M_N(m)$ above by the heat bias bounds, hence also $M_N(\nu)$ for each bounded density $\nu$. The strong law and Fatou give $E(\nu)\le\liminf_N M_N(\nu)<\infty$. Apply the recovery estimate at $\nu$ and remove the smoothing by the heat bias bounds. Uniqueness of the $\Gamma$ limit gives the formula for $E$.

Finally assume the pressure hypothesis and define $E$ by the asserted supremum over continuous tests. Test the free energy against the product of heat kernels started at $\mathbf x$. Jensen's inequality gives $F_N(u)\le h_N(\mathbf x)+\widehat\mu_{\mathbf x}u+Ct+\|P_tu-u\|_\infty+ \beta_N^{-1}\log\sup p_t$. Hence $\min(h_N+\widehat\mu u)\to F(u)$ by sending $N$ to infinity and then $t$ to zero, since the minimum never exceeds $F_N(u)$. This gives the $\Gamma$ lower bound and a uniform lower bound. At a sequence of minimizers, any empirical limit $\rho$ satisfies $F(u+v)\le F(u)+\rho v$ by testing the same arrays at $u+v$. Thus $\rho=dF(u)=:\mu_u$, and these arrays recover $E(\mu_u)=F(u)-\mu_u u$.

For $E(\mu)<\infty$ let $v$ list the first $l$ functions of a countable dense subset of $C(X)$. Maximize $F(b\cdot v)-\mu(b\cdot v)-\epsilon |b|^2$. The negative quadratic dominates since the remaining term is at most $E(\mu)$. At the maximum $u=b\cdot v$ we have $\epsilon|b|^2\le E(\mu)-F(0)$ and $(\mu_u-\mu)v=2\epsilon b$, so $E(\mu_u)\le E(\mu)$. Thus $\mu_u\to\mu$ as $l\to\infty$ and $\epsilon\downarrow0$. Diagonal recovery and the equivalence just proved conclude the argument.

**Notes** Take $N\to\infty$ before sending heat time to zero. For the volume-form question, product means and pressures are unchanged by replacing a distributional representative on a volume-null set. The pointwise $\Gamma$-limit uses the specified heat representative. Connectedness enters the smooth positivity of heated laws and the spectral gap on the complement of constants.

**References**

- [Question] [Berman, Theorem 1.1 and Problem 4.10, arXiv:1609.05422v1](https://arxiv.org/abs/1609.05422v1) — the low-temperature assumptions and the question of mean energy for volume forms.
