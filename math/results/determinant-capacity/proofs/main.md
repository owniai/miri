# Proof `R-BJ47A6LI`

<!-- navigation -->
[Statement](../README.md) `R-BJ47A6LI` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** $p$ has nonnegative coefficients and its square-free coefficient is $J^2$ by Cauchy–Binet. It is Hurwitz stable since the matrix has positive definite Hermitian part for $\Re t_i>0$. Thus Gurvits, Corollary 2.5, gives $\mathcal C\le (N^N/N!)J^2$. To bound the matrix infimum by the polynomial infimum, apply the arithmetic–geometric mean inequality to $t_i\operatorname{tr}(PK_i)$ with $P=(\sum t_iK_i)^{-1}$. For the reverse bound, apply the same inequality to the eigenvalues of $P^{1/2}(\sum t_iK_i)P^{1/2}$ with $t_i=1/\operatorname{tr}(PK_i)$.

**Notes** The polynomial has nonnegative coefficients, with degree and variable count both equal to $N$. The bound applies before any degeneration. The factor is independent of the arc parameter.

**References**

- [Gurvits, Corollary 2.5, (14), p. 8](https://arxiv.org/abs/0711.3496v2) — The mixed coefficient is at least $N!/N^N$ times the capacity. Cauchy–Binet identifies the coefficient with $J^2$.
