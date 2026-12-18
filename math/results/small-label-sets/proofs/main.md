# Proof `R-0Q33Y5UB`

<!-- navigation -->
[Statement](../README.md) `R-0Q33Y5UB` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WM08P1XJ](../../logarithmic-jacobian-bound/proofs/main.md) — The selected matrix, jet normalization and depths.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Uniform conditional exponential moments for interpolation losses.
<!-- /inputs -->

**Argument** We use the following jet construction. For fixed $b$ a very ample power separates first jets, with bounded right inverses on our compact patches. Taking products of a section of unit value and one vanishing with unit first derivative gives sections $h_0,\ldots,h_b$ of a fixed degree $q_0$, uniformly bounded and of orders $0,\ldots,b$ at $x$, with the corresponding first-coordinate derivatives bounded below in metric units. Use a single nonvanishing section if $b=0$. The same holds with bounded $L^2$ norms in any large degree $D$ by multiplying by a unit section of degree $D-q_0$ with value bounded below at $x$ (Zelditch, Theorem 1).

By nonnegativity pad $U$ to size $m_0$. In increasing label order, take a unit section $p_i$ of $lL$ vanishing at the preceding points of $U$ and maximizing the evaluation norm at $x_i$ under this condition. Put $e_i(U)=l^{-1}\log^+(1/\|p_i(x_i)\|^2)$. The subspace is nonzero by dimension and its projection is measurable on each rank stratum. For fixed previous points, compare the maximum with any fixed unit section in this subspace. The latter has supremum norm at least one. By the normalized exponential bound, $\int e^{c e_i(U)}dm(x_i)\le C+1$ conditionally under product measure. In particular the maxima are positive almost everywhere. Iterating and summing over $U$ yields $\int \exp\big(c\max_{|U|=m_0}\sum_{i\in U} e_i(U)\big)dm^N \le 2^N(C+1)^{m_0}$. Take $Y=(sl/k)\max_U\sum_{i\in U}e_i(U)$ and apply entropy duality.

Test the $s m_0$ rows in $T_i$, $i\in U$, of derivative orders $0,\ldots,s-1$ along the first coordinate, against the $s m_0$ columns $p_i^s h_{i,j},\ i\in U,\ 0\le j<s$, where $h_{i,j}$ have degree $k-sl$ and prescribed order $j$ at $x_i$ as above. The columns have norms at most $k^{C_\varepsilon}$ by submean applied to each $p_i$. Write the resulting matrix as $AC$, rows times columns. It is block lower triangular as each later $p_i^s$ vanishes to order at least $s$ at earlier points. Its diagonal blocks are lower triangular as well. The diagonal entries have absolute value at least $k^{-C_\varepsilon}\|p_i(x_i)\|^s$.

For the upper bound, factor $AC=(AP^{1/2})(P^{-1/2}C)$. Each row of $AP^{1/2}$ has squared norm at most $e^{-kd_i}$, while every exterior power of $P^{-1/2}$ has norm at most $(\det P)^{-1/2}$ since $P\le I$. Thus, with $Z=C_\varepsilon m_0\log k$, $-s^2l\sum_{i\in U} e_i(U)-Z\le \log|\det(AC)|^2 \le -ks\sum_{i\in U}d_i+kNB+Z$. Compare and divide by $ksN$. The $s^2$ in the lower bound leaves precisely $sl/k$ in $Y$.

**Notes** The factors $h_{ij}$ have fixed jet order at fixed $\epsilon$. A high power section of controlled norm and value supplies the remaining degree. Both $s|S|\le N$ and $sl<k/2$ hold in the iterated limit.

**References**

- [Zelditch, Theorem 1, arXiv:math-ph/0002009v1](https://arxiv.org/abs/math-ph/0002009v1) — the positive-line-bundle Bergman expansion, with the volume rescaled to probability.
