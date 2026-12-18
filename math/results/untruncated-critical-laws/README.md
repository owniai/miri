# Untruncated critical laws on klt Fano varieties `R-P1FARDBS`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**MSC 2020** · Secondary: `14J45`

**Claim** Let $X=X_u$ be any projective klt Fano variety of positive dimension with $d=\delta(X)\le1$. Take all Cartier orders and use $N=h^0(-kK_X)$, the complete anticanonical system, a positive root embedding metric and its associated volume, or a continuous change to a semipositive metric with the corresponding adapted volume. Use a volume-orthonormal basis. Let $t_k\to d$ with $t_k<\gamma_k$ eventually. Consider the **untruncated** empirical images of $e^{Nt_k H_{k,u}}dV_u^N$ at speed $N$, with $H_{k,u}=-(kN)^{-1}\log\|\det\|^2$. Put $F=D_{dV_u}-dE_u$ on finite-entropy laws and extend by infinity. Then $\inf F>-\infty$. In particular, whenever

$$
c_k=N^{-1}\log^+\!\big(1/(\gamma_k-t_k)\big)\to0,
$$

the cost is the weak lower semicontinuous envelope $\overline F$ and $N^{-1}\log Z_k\to-\inf F$. This includes fixed $t_k=d$ whenever eventually integrable. At nonintegrable orders the probability is undefined.

Here is the full rule for arbitrary approach speeds. Use the resolved group graph of the finite boundary table over all finite base points. Pass to a subsequence with fixed set $\mathcal A$ of primes attaining the finite-order threshold and $c_k\to c\in[0,\infty]$. Let $j(z)$ count members of $\mathcal A$ through $z$ and $J=\max j(z)$. For the embedding metric the cost after multiplying the measures by $e^{-NJc_k}$ is the lower semicontinuous envelope in the output of

$$
\inf_{z,\rho:\ T_{z*}\rho=\sigma}
\{D_{\mu_z}(\rho)-dE_z(\rho)-dB_\infty(z)+\Phi(z)+(J-j(z))c\}.
$$

Here $0\cdot\infty=0$, $T_{z*}$ uses the projective map, and the tests are bounded probability densities for induced volume on compact regular patches away from its kernel. The scalar functions and energy at boundary points are specified below by continuous or fixed-degree limits. A semipositive metric change or continuous log density change adds the continuous tilt specified at the end. Subtract the minimum to normalize. The normalized laws have a full LDP exactly when the resulting rates agree for every subsequential pair $(\mathcal A,c)$.

All these conclusions extend to the product of this $X$ with a projective klt pair of entropy threshold strictly larger than $d$, equipped with effective rational boundary, ample rational polarization and adapted probability. Use the sum polarization, product reference and the full product dimension for $N$. The exact large-order threshold in this case is given at the end.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
