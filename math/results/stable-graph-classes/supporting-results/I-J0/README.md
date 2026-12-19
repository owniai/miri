# A uniform incidence estimate on the admissible grid `R-RCRJEBTC.J0`

<!-- navigation -->
[T-HH6IWLFU](../../../../theory/stable-graph-volumes.md) · [Q-YRJTCJTU](../../../../public-questions/sauvaget-class-limit.md) · [Q-DOZ4B1S9](../../../../public-questions/general-angle-volumes.md) · [Q-WV3A65T4](../../../../public-questions/cone-wall-crossing.md) · [Q-9G9I6NJK](../../../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../../../RESULTS.md) · [R-RCRJEBTC](../../README.md)
<!-- /navigation -->

**Claim** Fix $2g-2+n=K>0$, $D=3g-3+n$ and the universal stable curve $\pi$ over $X=\overline{\mathcal M}_{g,n}$. Put $\omega_{\log}=\omega_\pi(\sum x_i)$, $\mathcal H_k=\pi_*\omega_{\log}^k$. Take integral data

$$
k\ge2,\qquad m_i\ge0,\qquad N=kK-\sum m_i\ge N_0:=\max(0,2g-1).
$$

On smooth curves the sections of $L=\omega_{\log}^k(-\sum m_i x_i)$ form a bundle of rank $r=N+1-g$. Take the reduced closure of its lines in $\mathbb P\mathcal H_k$, with projection $p$ and hyperplane class $\xi$. For $0\le d\le D$ set $\mathsf S_d=p_*\xi^{r-1+d}$. Write $G_d(t)$ for the codimension-$d$ part of the graph expression on the right of (2.2) in the parent statement, using the continuous trace on $\sum t_i=K$. Then in any fixed norm on real cohomology,

$$
\left\|k^{-2d}\mathsf S_d-(-1)^dG_d(\boldsymbol m/k)\right\|\le C_{g,n,d}/k .
$$

In particular, for any rounding into this grid with $\|\boldsymbol m-kt\|_1\le C$, the error at $t$ is uniformly $O_C(1/k)$ on the **closed** simplex $t_i\ge0$, $\sum t_i\le K$. The face of zero area is a polynomial trace, not a hyperbolic metric. Log order zero is algebraic only.

Let $F:\overline{\mathcal M}_{g,n+1}\to X$ forget the last marking and put $V=K-\sum t_i>0$. Use a superscript $+$ for $n+1$ marks. If $N\ge N_0+1$, the exact Chow identity for $1\le d\le D+1$ is

$$
 F_*\mathsf S^+_d(\boldsymbol m,k+1;k)=N\mathsf S_{d-1}(\boldsymbol m;k),
$$

where the final log order is $k+1$ and the differential order after the semicolon is $k$. In real cohomology one has

$$
 F_*G^+_d(t,1-h)=hV G_{d-1}(t)+O_{g,n,d}(h^{3/2})\qquad(h\downarrow0). \tag{5.3}
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
