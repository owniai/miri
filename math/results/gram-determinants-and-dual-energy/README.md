# Gram determinants and dual energy `R-QFO596LY`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $X$ be a connected compact Kähler manifold of dimension $n>0$, with a fixed Kähler metric for heat flow and its normalized volume $m$. Let $L$ be a big line bundle with a smooth semipositive metric $h$ of curvature $\theta$. Use $dd^c=i\partial\bar\partial/(2\pi)$ and $V=\int\theta^n$. Denote the normalized non-pluripolar measure by $\operatorname{MA}(u)=\langle(\theta+dd^c u)^n\rangle/V$. We use

$$
\mathcal E(u)=\frac1{(n+1)V}\sum_{j=0}^n\int u(\theta+dd^c u)^j\theta^{n-j}, \qquad \mathcal E^*(\mu)=\sup_{u\in\mathcal E^1}(\mathcal E(u)-\mu u).
$$

Define the energy first for bounded $\theta$-psh functions, then by decreasing truncation. Write $P_\theta$ for the psh envelope and $\mathcal E^1$ for the finite-energy class.

Take $W_k\subset H^0(X,kL)$ of codimension $o(k^n)$ and an orthonormal basis for $h^k,m$. Put $N=\dim W_k$ and $H_N=-k^{-1}\log\|\det(s_i(x_j))\|_{h^k}^2$.

Let $G_{k,u}$ be the Gram matrix after changing the metric to $h^ke^{-ku}$ for $u\in C(X)$. Then $-(kN)^{-1}\log\det G_{k,u}\to F(u)=\mathcal E(P_\theta u)$, $dF(u)=\mathrm{MA}(P_\theta u)$ and the normalized determinant energy $H_N/N$ has $\Gamma$-limit $E=\mathcal E^*$ with convergence in mean for bounded product densities. Here $P_\theta u$ is the upper semicontinuous regularization of the supremum of $\theta$-psh minorants of $u$.

The same conclusions hold if the Hilbert reference volume is replaced by any smooth positive probability.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
