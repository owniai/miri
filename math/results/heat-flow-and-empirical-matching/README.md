# Heat flow and empirical matching `R-DT0OGD6S`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $X$ be a connected closed Riemannian manifold, with normalized volume $m$, heat semigroup $P_t$, and $\Delta=\operatorname{div}\nabla$. Let $H_N\in L^1(m^{\otimes N})$ be symmetric, with $\Delta_i H_N\le C\quad\text{in distributions},\qquad C\ge0$ uniformly in $i,N$. Use the lower semicontinuous representative $H_N=\lim_{t\downarrow0}(P_t^{\otimes N}H_N-CNt)$, an increasing limit by the slice bound. Put $h_N=H_N/N$, $M_N(\mu)=\int h_N\,d\mu^{\otimes N}$. Regard $h_N$ as a function on $\mathcal P(X)$ by assigning $+\infty$ off empirical measures of size $N$. We use the Wasserstein distance $W_1$ for the weak topology. All statements allow subsequences of sizes.

For fixed $t>0$, $P_t^{\otimes N}H_N/N$ is $L_t$-Lipschitz in the empirical probability $\widehat\mu_{\mathbf x}=N^{-1}\sum_i\delta_{x_i}$, with $L_t$ independent of $N$.

For every $\mathbf x$ and $\mu$,

$$
M_N(P_t^*\mu)\le h_N(\mathbf x)+Ct+L_t\big(W_1(\widehat\mu_{\mathbf x},\mu)+e_N\big), \qquad e_N=\sup_{\nu}\mathbb E_{\nu^{\otimes N}}W_1(\widehat\mu,\nu)\to0.
$$

The smoothed mean is $L_t$-Lipschitz in $\mu$. Moreover $h_N\ge M_N(m)-aC$ and for $d\mu/dm\le B$, $|M_N(\mu)-M_N(m)|\le bCB,\qquad |M_N(P_t^*\mu)-M_N(\mu)|\le 2CBt$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
