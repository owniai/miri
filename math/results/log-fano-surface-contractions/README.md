# Radial contraction and integrability on a log Fano surface `R-ACJBAUWU`

<!-- navigation -->
[C-14J4IQVF](../../constructions/fano-constructions-and-finite-level-tests.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $X$ be the blowup of $\mathbb P^2$ at $[1:0:0]$, $D$ and $D_i$ the transforms of the lines $Z_0=0$ and $Z_0+iZ_1+i^2 Z_2=0$ respectively, $1\le i\le4$. Set $a=1/50$, $e=1/200$, $\Delta=(1-a)D+e\sum_{i=1}^4D_i$ and $L=-(K_X+\Delta)$. In coordinates $z=Z_0/Z_1$, $w=Z_2/Z_1$ put $x=\log(|z|^2/(1+|w|^2))$ and $\psi(x)=\log(1+\exp x)$. Take the metric of potential $2\log(1+|w|^2)+\psi(x)$ on $L$ and its log volume probability $\nu$.

For $200\mid k$ put $N=h^0(kL)$, $H_k=-(kN)^{-1}\log\|\det\|^2$ in a $\nu$-orthonormal basis and $\sigma_N=N^{-1}\sum_{j=1}^N\delta_{P_j}$ for the empirical measure of the points $P_j\in X$. Write $E$ for dual energy for this metric with infimum zero.

The pair is smooth log Fano with trivial connected automorphism group. Put $\tau_k=(4k+2)/(9k+6)$, $\tau=4/9$. For $0\le b\le1/10$ the mass of $e^{NbH_k}\nu^{\otimes N}$ is finite and positive if $b<a/\tau_k$ and infinite at equality. In particular it is finite and positive at $b=a/\tau$ for every admissible order.

For $T_j:(z,w)\mapsto(e^{-j/2}z,w)$, $j\ge0$ integral, the change in $H_k$ under simultaneous contraction is $\tau_k j+\sigma_N[\psi(x-j)-\psi(x)]$. For a law $\rho$ of finite entropy relative to a smooth positive probability $m_0$,

$$
E((T_j)_*\rho)-E(\rho)=\tau j+\rho[\psi(x-j)-\psi(x)].
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
