# Simultaneous recovery by independent sampling `R-ZZYV3AAU`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Use symmetric $H_N\in L^1(m^N)$ on a connected closed Riemannian manifold $X$ with normalized Riemannian volume $m$, $\Delta_iH_N\le C$ and the canonical heat representative. Write $h_N=H_N/N$, $M_N(\mu)=\int h_N\,d\mu^N$ and $\widehat\mu$ for the empirical probability. Take $\Gamma$-limits along empirical maps with weak convergence.

Convergence of the product means $M_N(\mu)$ to finite values $A(\mu)$ for every smooth positive probability density is equivalent to $\Gamma$-convergence of $h_N$ to a proper lower semicontinuous $E$ bounded below. In this case $E(\mu)=\lim_{t\downarrow0}A(P_t^*\mu)=\sup_{0<t\le1}(A(P_t^*\mu)-Ct)$. For every bounded density, $E(\mu)$ is finite and $\int|h_N-E(\mu)|\,d\mu^{\otimes N}\to0$. Both conditions hold if, for some $\beta_N\to\infty$, $F_N(u)=-\frac1{N\beta_N}\log\int e^{-N\beta_N(h_N+\widehat\mu_{\mathbf x}u)} \,dm^{\otimes N}\longrightarrow F(u)$ on $C(X)$ with $F$ finite and Gâteaux differentiable. Then $E(\mu)=\sup_u(F(u)-\mu u)$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
