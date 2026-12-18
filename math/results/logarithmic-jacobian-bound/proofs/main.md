# Proof `R-WM08P1XJ`

<!-- navigation -->
[Statement](../README.md) `R-WM08P1XJ` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-BJ47A6LI](../../determinant-capacity/proofs/main.md) — The capacity bound selects a common matrix for the squared jet determinants.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Controls the logarithmic moments in growing product dimension.
<!-- /inputs -->

**Argument** On a product of coordinate patches omit the common fiber factors and row scalings. Let $A$ be a generically invertible matrix of derivative rows of orders $\le r$ and $A'$ the matrix obtained by differentiating each row $i\in I$ once in $z_{i,1}$. We claim $\int_{\mathrm{patch}}\left|\frac{\det A'}{\det A}\right|dm^N \le \exp(C_r N\log k)$. Assume $\det A'\not\equiv0$. For generic constant $c_*$ the entries of $w=A^{-t}c_*$ are nonzero rational functions. Differentiation gives $\partial_iw_j=-w_i(\partial_i A_i\,A^{-1})_j$ for $\partial_i=\partial_{z_{i,1}}$. Taking the principal minor on $I$ yields $\det\left(\frac{\partial_i w_j}{w_j}\right)_{j,i\in I} =(-1)^{|I|}\frac{\det A'}{\det A}$. Replacing the selected coordinates by $w_j$, $j\in I$, while retaining all others therefore defines a generically finite map.

To bound the multiplicity of this map, write its coordinates as ratios of sections of $(d_kL)^{\boxtimes N}$ with $d_k=O_r(k)$. Indeed $p/e^k$ has poles bounded by $k$ times a fixed divisor. Each rational coordinate derivative adds at most another fixed divisor. By ampleness, a power of one fixed section per patch clears these poles and those of the coordinates. Apply Cramer's rule after clearing denominators row by row. The generic multiplicity is bounded by the top intersection number, with $V=\int_X\theta^n$, namely $\frac{(nN)!}{(n!)^N}(d_k^n V)^N\le \exp(C_r N\log k)$. Isolated transverse solutions persist under generic perturbation, so base loci cause no problem.

Scale each $w_j$ by a constant to normalize numerator and denominator separately to supremum one, preserving the logarithmic Jacobian identity. For such a section $p$, successive application of the normalized exponential bound gives $\int\|p\|^{-2c/d_k}dm^N\le C^N$. At each step bound the slice supremum below by evaluation at the corresponding coordinate of a maximizing tuple. The remaining section still has supremum one. Thus $\|\log\|p\|\|_{L^{2N}}\le C'd_kN$ by the exponential moment, and $\|1+|\log|w_j||\|_{L^{2N}}\le1+C''d_kN$.

Put $W=\prod_{j\in I}(1+|\log |w_j||)$. By change of complex variables, the logarithmic Jacobian identity, and the multiplicity bound,

$$
\int_{\mathrm{patch}}|\det A'/\det A|^2W^{-2}\,dm^N \le e^{C_rN\log k} \left(\int_{\mathbb C^*}\frac{d\lambda(z)}{|z|^2(1+|\log |z||)^2}\right)^{|I|}.
$$

The planar integral is finite, the untouched coordinates are bounded and the smooth density costs at most $C^N$. Hölder gives $\int W^2dm^N\le(1+C''d_kN)^{2|I|}$, so Cauchy–Schwarz gives the first-moment bound.

Reach each nonzero mixed determinant in $r$ successive steps, allowing empty steps. No intermediate determinant vanishes identically since its further mixed derivative is nonzero. By Hölder, the first-moment estimate controls the integral of the final absolute ratio to power $1/r$. The fiber factors cancel and row scalings only decrease it. Sum over at most $C_r^N$ choices of patches and rows using subadditivity of the power $1/(2r)$, adding one for $\log^+$. Entropy duality gives the second claim.

By the matrix capacity inequality select the first positive Hermitian matrix $P$ in a countable dense list with $\prod_i\operatorname{tr}(PK_i)/\det P<e^{N+1}J^2$. This is measurable. Normalize its largest eigenvalue to one, preserving the quotient. Put $d_i=-k^{-1}\log\operatorname{tr}(PK_i)$, $\bar d=N^{-1}\sum_i d_i$ and $B=-(kN)^{-1}\log\det P$. Then $d_i,B\ge0$ by $\operatorname{tr} K_i\le1$, and taking logarithms gives $h_k\le \bar d-B+R/N+2/k$.

**Notes** Identically zero numerators contribute nothing. The argument uses a nonzero terminal determinant and intermediate determinants with nonzero denominators. Constants may depend on $r$. Entropy duality gives $\mathbb E_Q R/N=O_r((d_Q+\log k)/k)$.
