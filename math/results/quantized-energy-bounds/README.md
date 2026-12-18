# Quantized energy bounds `R-2264Q2TH`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $(X,L,h)$ be a connected compact polarized manifold of dimension $n>0$ with smooth positive metric of curvature $\theta$, $m=\theta^n/\int_X\theta^n$, and $V_k=H^0(X,kL)$ of dimension $N$. In an orthonormal basis for $h^k,m$, write $\Delta$ for the evaluation determinant in unit fiber coordinates, $h_k=-(kN)^{-1}\log|\Delta|^2$ and $d_Q=D(Q\Vert m^N)/N$. Here $D(P\Vert R)=\int\log(dP/dR)\,dP$, infinite without absolute continuity.

With $dd^c=i\partial\bar\partial/(2\pi)$, put $\theta_u=\theta+dd^cu$, $V=\int_X\theta^n$, $\mathcal E(u)=\sum_{j=0}^n\int_X u\theta_u^j\wedge\theta^{n-j}/((n+1)V)$ for bounded $\theta$-psh $u$, extended by decreasing truncation. Write $\mathcal E^1$ for the class where it is finite, $\mathrm{MA}(u)=\langle\theta_u^n\rangle/V$ and $E(\rho)=\sup_{u\in\mathcal E^1}(\mathcal E(u)-\rho u)$ with $\rho u=\int u\,d\rho$.

For smooth positive $\theta$, $E$ can be computed using only $\mathcal H=\{u\in C^\infty(X):\theta_u>0\}$. It is continuous on weak entropy sublevels relative to $m$ and $0\le E(\rho)\le C(1+D(\rho\Vert m))$.

For a positive Hermitian matrix $M$ on $V_k$ let $\ell_x$ denote evaluation in a unit fiber coordinate. Set $v_M(x)=k^{-1}\log(\ell_x M^{-1}\ell_x^*)$ and $B_M=(kN)^{-1}\log\det M$. For large $k$, $v_M\in\mathcal H$ by very ampleness. Uniformly for $M\ge I$, $-\mathcal E(v_M)\le (1+o(1))B_M+o(1)$.

Also $h_k\ge-O(\log k/k)$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
