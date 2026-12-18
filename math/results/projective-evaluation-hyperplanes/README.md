# Projective energy and independent evaluation hyperplanes `R-BC66FZLT`

<!-- navigation -->
[T-MQ739QIA](../../theory/random-sections-and-stable-families.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $W\subset H^0(Y,kL)$ be a complex space of rank $r>0$ on a connected smooth projective manifold, with smooth fiber metric $h$. Suppose $\sigma$ is a positive measure for which $0<A(s)=\int|s|_{h^k}^{2/k}\,d\sigma<\infty$ on $W\setminus\{0\}$. Set $a=k\log A$, $\nu_s=|s|_{h^k}^{2/k}\sigma/A(s)$ and let $c$ be the log squared norm for any Hermitian inner product on $W$. Use the space of lines $\mathbb P W$, $dd^c=i\partial\bar\partial/(2\pi)$, $m=r-1$, and continuous semipositive weights. Put $\mathcal D(u,v)=\sum_{j=0}^m\int_{\mathbb P W}(u-v)(dd^c u)^j(dd^c v)^{m-j}$.

For an absolutely continuous probability $\rho$ of bounded smooth-volume density and finite $D(\rho\Vert\sigma)$, put $b_\rho(s)=\int\log|s|_{h^k}^2d\rho-kD(\rho\Vert\sigma)$. Write $F_k(\rho)=-(kr)^{-1}\int\log\|\det\|^2d\rho^r$ in a $c$-orthonormal basis and $H_j=\sum_{p=1}^j1/p$. The weights $a,b_\rho$ are continuous semipositive and

$$
\mathbb E_{(dd^ca)^m}D(\rho\Vert\nu_s)\le\frac{\mathcal D(a,b_\rho)}{kr}=\frac{\mathcal D(a,c)}{kr}+D(\rho\Vert\sigma)+F_k(\rho)+\frac1{kr}\sum_{j=0}^m H_j.
$$

For two Hermitian weights $c_G,c_H$ one has $\mathcal D(c_G,c_H)=\log(\det G/\det H)$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
