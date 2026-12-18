# Proof `R-OYAMVKAO`

<!-- navigation -->
[Statement](../README.md) `R-OYAMVKAO` · [C-14J4IQVF](../../../constructions/fano-constructions-and-finite-level-tests.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Use $-1\le t\le1$ and simplex blocks of $d-1$ coordinates with $x_j\ge-1$, $\sum x_j\le1\pm bt$ for coprime $1\le b<d$. All slices have positive size. At each vertex the active normals are triangular by blocks with unimodular simplex blocks and one end normal, so the polytope is smooth reflexive. Opposite layers $m,-m$ at level $k$ have block count ratio $\binom{dk+bm+d-1}{d-1}/\binom{dk-bm+d-1}{d-1}$ or its inverse. For $d\le A$ every prime involved is $O(A)$ with levels fixed. There are quadratically many pairs by summing the coprime density, or by the union bound $\sum_{l\ge2}l^{-2}<1$ for a common divisor in a square and then symmetry. The prime valuations impose only $O(A)$ homogeneous constraints: there are just finitely many prescribed layers $0<m\le k$ across the fixed levels, with one relation per prime at each layer. Since the number of coprime pairs grows quadratically, the system has a nonzero integer kernel vector. Its entries specify the signed block multiplicities. Opposite counts agree, and each conditional coordinate mean is $\pm bm/d$, giving zero lattice barycentre.

Continuous slice volume is proportional to $W(t)=\prod(d\pm bt)^{(d-1)|c_{d,b}|}$. Coprimality and the single sign per pair imply unpaired roots, so $W(t)-W(-t)=2t g(t^2)$ with $g\ne0$. To make the first moment nonzero without changing the ratios of counts on opposite layers, append $j$ opposite pairs $(2,\pm1)$. Some $0\le j\le\deg g$ has $\int_{-1}^1tW(t)(4-t^2)^jdt\ne0$, since these powers span the space containing $g(t^2)$ and testing it gives $\int t^2g(t^2)^2dt>0$. The continuous barycentre is nonzero. The toric criteria now give the stated conclusions.

**Notes** An asymmetric slice polynomial alone does not force a nonzero first moment. The last paired blocks perform that test. The construction gives no violation of a dimension-dependent number of levels.

**References**

- [Question + Result + Comparison] [Jin–Rubinstein–Zhang, pp. 3–4 and Theorems 6.4 and 6.6](https://arxiv.org/abs/2511.14122v1) — The question and the toric balanced-metric and threshold criteria. By Theorem 1.2, (vi) implies (vii): a smooth toric Fano variety of dimension $n$ admits a Kähler–Einstein metric if it admits anticanonically balanced metrics at $n+1$ distinct levels.
