# Proof `R-CY51JBU5`

<!-- navigation -->
[Statement](../README.md) `R-CY51JBU5` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-QSBUE0WG](../../potential-from-independent-samples/proofs/main.md) — First projection limit and concavity of the product mean.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Slice compactness in square mean and a uniform small exponential moment.
<!-- /inputs -->

**Argument** Write $P_i$ for integration in coordinate $i$ and $Q_i=1-P_i$. Expanding $\prod_i(P_i+Q_i)$ gives orthogonal summands with a common symmetric kernel $f_{k,r}$ on each subset of $r$ variables. Let $v_{k,r}=\binom Nr\|f_{k,r}\|_2^2/N$. Almost every first-coordinate slice of $Q_1F_k$ is a $\theta$-psh potential of zero $\nu$-mean by holomorphy, hence belongs to a fixed precompact family in $L^2$ with a uniform small exponential moment. Supremum and mean normalizations differ by a bounded constant by that moment estimate. Therefore $\sum r v_{k,r}=\|Q_1F_k\|_2^2\le C$. Choose orthogonal projections $\Pi_m$ onto nested finite-dimensional smooth centered spaces with dense union. The supremum of $\|(1-\Pi_m)_1Q_1F_k\|_2^2$ tends to zero. It bounds $\binom Nr\|(1-\Pi_m^{\otimes r})f_{k,r}\|_2^2/N$ for each $r$ by the sum of the $r$ equal coordinate errors and orthogonality.

For smooth centered real $g$, let $A_k(t)=N^{-1}\mathbb E_{((1+tg)\nu)^N}F_k$. On a fixed small real interval the product mean is concave by the two-column argument in the first-projection result. Its derivative at fixed $t$ converges by that result applied to $(1+tg)\nu$ and the test $g/(1+tg)$. The limiting derivative is continuous at zero by the smooth positive Monge–Ampère equation, whose linearization is the Laplacian modulo constants. Equivalently squeeze the derivatives by secants of the limiting differentiable negative dual energy. Thus $A'_k(t_k)\to\nu(g\phi)$ when $t_k\to0$ is real. The identity
$A'_k(z/\sqrt N)=\mathbb E[(Q_1F_k)g(X_1)\prod_{j>1}(1+zg(X_j)/\sqrt N)]$
bounds the modulus by $C_g\exp(|z|^2\|g\|_2^2/2)$ by Cauchy–Schwarz. Normal families give locally uniform convergence to a constant. For fixed $r\ge2$ the Taylor coefficient $\binom{N-1}{r-1}N^{-(r-1)/2}\langle f_{k,r},g^{\otimes r}\rangle$ therefore tends to zero. The prefactor is comparable to $\sqrt{\binom Nr/N}$. Polarization gives the result on each finite-dimensional space. The uniform projection error estimate then gives $v_{k,r}\to0$. Since $\sum_{r>R}v_{k,r}\le C/R$ and $f_{k,1}\to\phi$ in $L^2$, this proves the approximation.

The Doob difference in coordinate $i$ averages $Q_iF_k$ over future labels. Conditional Jensen gives a uniform conditional exponential moment of its absolute value. Its conditional mean is zero, so the conditional transform for small real $t$ is at most $e^{Ct^2}$ by Taylor's formula. Iteration gives $\mathbb E e^{tY_k}\le e^{CNt^2}$. The bounded linear statistic has the same bound. Cauchy–Schwarz yields local boundedness and eventual holomorphy of the scaled joint transforms on each fixed compact neighborhood. The independent central limit theorem gives the claimed limit on imaginary arguments. Normal families and the one-variable identity theorem applied to each variable in turn give the complex limit.

**Notes** The squared norm and the sign of $F_k$ matter. A degenerate Gaussian limit is allowed. Since the limiting transform is everywhere nonzero, every fixed scaled compact set is eventually zero free. This does not imply the fixed neighborhood in Berman's equation (3.9).

**References**

- [Comparison] [Berman, 8ECM, arXiv:2112.04791v2](https://arxiv.org/abs/2112.04791v2) — (3.1), (3.8) and the stronger hypothesis (3.9) of Theorem 3.3. The latter is a fixed neighborhood for each smooth test function.
