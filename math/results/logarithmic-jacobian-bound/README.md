# Exponential bound for the logarithmic Jacobian `R-WM08P1XJ`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $(X,L,h)$ be a connected compact polarized manifold of dimension $n>0$ with smooth positive metric of curvature $\theta$, $m=\theta^n/\int_X\theta^n$, and $V_k=H^0(X,kL)$ of dimension $N$. In an orthonormal basis for $h^k,m$, write $\Delta$ for the evaluation determinant in unit fiber coordinates, $h_k=-(kN)^{-1}\log|\Delta|^2$ and $d_Q=D(Q\Vert m^N)/N$. Here $D(P\Vert R)=\int\log(dP/dR)\,dP$, infinite without absolute continuity.

By Kodaira and algebraization we work on a smooth projective variety. Use finitely many relatively compact coordinate patches with algebraic étale coordinates $z_1,\ldots,z_n$ and a nonvanishing algebraic local frame $e$ of $L$ on a larger neighborhood. Assign one patch to each point by a Borel partition. For fixed $r\ge1$ form the matrix $T_{i}=T_{k,r}(x_i)$ with rows indexed by $0\le\alpha\le r$, $T_{i,\alpha}p=k^{-A_r}\|e(x_i)\|_h^k \partial_{z_1}^\alpha(p/e^k)(x_i),\qquad K_i=T_i^*T_i$. Choose $A_r$ fixed so $\operatorname{tr} K_i\le1$ at every point for large $k$. Indeed submean and Cauchy estimates on radius comparable to $k^{-1}$ give polynomial bounds for each functional uniformly, since the metric factor varies by a bounded ratio there. We use the same choice at other large levels. Set $J^2=\sum_{|\alpha_i|\le r}\left|\det(T_{i,\alpha_i})_{i=1}^N\right|^2,\qquad R=k^{-1}\log^+(J^2/|\Delta|^2)$. The determinant $\Delta$ is nonzero almost everywhere since the evaluations span $V_k^*$ and $X$ is connected. Throughout we ignore null sets for $m^N$.

For every fixed $r$ there is $C_r$ such that $\log\int_{X^N}e^{kR/(2r)}dm^N\le C_rN\log k,\qquad \mathbb E_Q R/N\le C_r(d_Q+\log k)/k$.

Moreover one can choose a measurable positive definite $P$ of maximum eigenvalue one such that $d_i=-k^{-1}\log\operatorname{tr}(PK_i)$ and $B=-(kN)^{-1}\log\det P$ are nonnegative and $h_k\le\bar d-B+R/N+2/k$, where $\bar d=\sum_i d_i/N$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
