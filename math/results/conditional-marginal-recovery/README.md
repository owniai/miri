# Common conditional marginal and mean-square recovery `R-RSA1B2TN`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** On a connected compact polarized manifold $X$ of complex dimension $n>0$ fix a Riemannian distance of diameter one. Take $q$ ample line bundles $L_i$ of equal volume with smooth positive metrics of curvatures $\theta_i$. Put $m_i=\theta_i^n/\int\theta_i^n$ and let $m$ be a common smooth positive probability. Write $D=D_m=D(\cdot\Vert m)$. Use the complete spaces at degree $k$, bases orthonormal for $m_i$, dimensions $N_i$ and $N=\max_i N_i$. Then $N_i/N\to1$. For any prescribed $I_i\subset\{1,\ldots,N\}$ of size $N_i$ write $H_i$ for the negative log squared determinant divided by $k$ on these labels, $h_i=H_i/N_i$. Write $\mathcal E_i$ for the potential energy with reference $\theta_i$ and $E_i$ for its dual. The empirical probability $\widehat\mu$ uses all $N$ labels. Keep $d_Q=N^{-1}D(Q\Vert m^N)$.

There are $\eta_k\downarrow0$ independent of the label sets and sampling laws such that the following hold for all large $k$.

For every law $Q$ of finite entropy there is a random probability $\rho$ coupled to $x\sim Q$ with

$$
\begin{aligned} W_1(\widehat\mu,\rho)&\le\eta_k\quad\text{almost surely},& \mathbb E D(\rho)&\le d_Q+\eta_k(1+d_Q),\\ \sum_i\mathbb E|h_i-E_i(\rho)|&\le\eta_k(1+d_Q). \end{aligned}
$$

For any probability $\sigma$ of finite entropy and each $i$, $\|h_i-E_i(\sigma)\|_{L^2(\sigma^{N_i})}\le\eta_k(1+D(\sigma))$. The exponent two cannot be increased even on $\mathbb P^1$.

The assertions remain true for the entropy reference $\nu=w m$ with $w\ge c>0$, $\nu(X)=1$ and $w\in L^{1+p}(m)$ for some $p>0$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
