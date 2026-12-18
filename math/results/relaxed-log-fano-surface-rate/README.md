# The relaxed critical rate on the log Fano surface `R-3R3CMHBD`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $X$ be the blowup of $\mathbb P^2$ at $[1:0:0]$, $D$ and $D_i$ the transforms of the lines $Z_0=0$ and $Z_0+iZ_1+i^2 Z_2=0$ respectively, $1\le i\le4$. Set $a=1/50$, $e=1/200$, $\Delta=(1-a)D+e\sum_{i=1}^4D_i$ and $L=-(K_X+\Delta)$. In coordinates $z=Z_0/Z_1$, $w=Z_2/Z_1$ put $x=\log(|z|^2/(1+|w|^2))$ and $\psi(x)=\log(1+\exp x)$. Take the metric of potential $2\log(1+|w|^2)+\psi(x)$ on $L$ and its log volume probability $\nu$.

For $200\mid k$ put $N=h^0(kL)$, $H_k=-(kN)^{-1}\log\|\det\|^2$ in a $\nu$-orthonormal basis and $\sigma_N=N^{-1}\sum_{j=1}^N\delta_{P_j}$ for the empirical measure of the points $P_j\in X$. Write $E$ for dual energy for this metric with infimum zero. Take $b=-\beta=9/200$ and $\Omega_k=e^{NbH_k}\nu^{\otimes N}$. Write $D_\nu$ for relative entropy and $F=D_\nu-bE$ on finite-entropy probabilities, extended by infinity elsewhere.

Let $\overline F$ be the weak lower semicontinuous envelope of $F$ on the probabilities on $X$. The laws of $\sigma_N$ under $\Omega_k/\int\Omega_k$ satisfy a speed-$N$ large deviation principle in the weak topology with rate $\overline F-\min\overline F$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
