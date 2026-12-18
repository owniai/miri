# Shrinking energy windows and conditional empirical laws `R-FIWMCX1V`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $L$ be an ample rational line bundle on a normal projective variety $X$ of positive dimension. On a smooth projective resolution take any smooth metric on the pullback and a finite volume $dV=w\,dm$, with $m$ smooth positive, $w\in L^p(m)$, $w^{-1}\in L^c(m)$ for some $p>1$, $c>0$, and $w$ smooth positive off a proper analytic set. Put $\nu=dV/dV(X)$. Let $E$ be dual energy for this metric, normalized to have infimum zero. In a $dV$-orthonormal basis of the Cartier multiples set $N=h^0(kL)$ and $H_k=-(kN)^{-1}\log\|\det\|^2$. Write $\sigma_N=N^{-1}\sum_{j=1}^N\delta_{x_j}$ for the empirical probability and $D_\nu$ for relative entropy with respect to $\nu$.

Consider open intervals $I_k$ with both endpoints tending to the same $e>0$ and $\log |I_k|=o(N)$. Write $A=\{e\}$ and $d_A=\min_{E(\rho)\in A} D_\nu(\rho)$. Then

$$
N^{-1}\log dV^{\otimes N}\{H_k\in I_k\}=\log dV(X)-d_A+o(1).
$$

Under $\nu^{\otimes N}$ conditioned on $H_k\in I_k$, the laws of $\sigma_N$ satisfy a good weak large deviation principle at speed $N$ with rate $D_\nu-d_A$ on the finite-entropy part of $E^{-1}(A)$ and infinity elsewhere. Along any subsequence with limiting empirical law $\pi$, the fixed $l$-point marginals converge in total variation to $\int\rho^{\otimes l}d\pi(\rho)$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
