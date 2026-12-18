# An entropy bound by random ordering `R-WGJFCTM8`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** On $\mathcal C=\mathbb R\times S^1$ use $d\lambda=dx\,d\theta/(2\pi)$ and $J(x,\theta)=-\log|1-e^{-|x|/2+\mathrm i\theta}|^2$. Write $q^2 K=\int K\,d(q\otimes q)$ and $[K]_N=\sum_{i\ne j} K(u_i,u_j)/(N(N-1))$.

Use $d\tau_0=d\lambda/(\pi(1+x^2))$ and let $\tau$ take this law on one cylinder or equiprobably on three copies $-,0,+$. Translate each copy by $b_i$ in $x$ before taking differences in $J$, setting interaction at infinite separation to zero. Write $K_N\to K$ when these kernels correspond to convergent shift differences in the extended line.

For $0<d<1$ the functional $D_\tau(q)-d q^2K$, defined as infinity at infinite entropy, is jointly lower semicontinuous in the probability and the shifts' differences. It dominates $cD_\tau(q)-C$ uniformly. For sets $A_N$ of tuples whose empirical laws converge uniformly weakly to $q$ and $d'_N\to d$,

$$
\limsup_N N^{-1}\log\int_{A_N}e^{Nd'_N[K_N]_N}\,d\tau^N
 \le d q^2K-D_\tau(q).
$$

The right side means $-\infty$ at infinite entropy. The unrestricted integrals are at most $e^{CN}$ for large $N$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
