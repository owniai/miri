# An energy lower bound with frozen coordinates `R-48ICC0CB`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $(X,L,h)$ be a connected compact polarized manifold of dimension $n>0$ with smooth positive metric of curvature $\theta$, $m=\theta^n/\int_X\theta^n$, and $V_k=H^0(X,kL)$ of dimension $N$. In an orthonormal basis for $h^k,m$, write $\Delta$ for the evaluation determinant in unit fiber coordinates, $h_k=-(kN)^{-1}\log|\Delta|^2$ and $d_Q=D(Q\Vert m^N)/N$. Here $D(P\Vert R)=\int\log(dP/dR)\,dP$, infinite without absolute continuity.

For smooth $u$ with $\theta_u=\theta+dd^cu>0$ write $u\in\mathcal H$ and set $\mathcal E(u)=\sum_{j=0}^n\int u\theta_u^j\theta^{n-j}/((n+1)\int\theta^n)$.

Fix arbitrary values in any subset of the coordinates, leaving $J$ free. For a law $P$ on $X^J$ with $a_P=N^{-1}D(P\Vert m^J)<\infty$, write $\rho$ for its average marginal and $\lambda=|J|/N$. For $u\in\mathcal H$ with $\sup u=0$ and $v=(1-C/k)u$, $C$ fixed sufficiently large, $\mathbb E_P h_k\ge \mathcal E(u)-\lambda\rho v-a_P/k-O(\log k/k)$. The marginal term is zero if $J$ is empty. The error is uniform in $u$, the fixed coordinates and their values.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
