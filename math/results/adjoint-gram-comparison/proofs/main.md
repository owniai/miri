# Proof `R-MFJE6KV1`

<!-- navigation -->
[Statement](../README.md) `R-MFJE6KV1` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Local equivalence of the norms follows by integrating the parameter derivative. Put $H=(\phi_{i\bar j})$ in vertical coordinates. Take a basis $a_j$ orthonormal at the given parameter and keep it fixed. Let $\Pi$ be the orthogonal projection onto holomorphic sections. The mixed second derivative of the negative log determinant is

$$
\sum_j\left(\int \phi_{s\bar s}|a_j|^2 e^{-\phi}-
 \|(1-\Pi)(\phi_s a_j)\|^2\right).
$$

Here adjoint squares denote top densities. The second term is the squared norm of the minimal solution with $\bar\partial$-data $f=\bar\partial_x\phi_s\wedge a_j$. It suffices to bound this squared norm by $\int|\bar\partial_x\phi_s|_H^2 |a_j|^2 e^{-\phi}$: the Schur complement then makes each summand nonnegative.

To prove this bound, add the vertical curvature at the chosen parameter to the complete metric so that $f$ is square integrable. Write $D'$ for the $(1,0)$ Chern differential and $\Lambda$ for the adjoint of wedging with the Kähler form. On compactly supported line-valued $(n,1)$-forms $v$,

$$
\|\bar\partial v\|^2+\|\bar\partial^*v\|^2
=\|(D')^*v\|^2+\langle [i\partial\bar\partial\phi,\Lambda]v,v\rangle .
$$

Indeed $[\Lambda,D']=i\bar\partial^*$ and $[\Lambda,\bar\partial]=-i(D')^*$ follow in normal coordinates and a frame with zero connection at the point by contraction against exterior multiplication. Commuting once more gives the identity since $D'v=0$ and the mixed anticommutator is curvature. The bracket acts by the eigenvalue of $H$ on the antiholomorphic index.

To extend the resulting inequality to the joint graph domain, first use the affine radius to construct cutoffs tending to one whose gradient bounds tend to zero. Then mollify locally. For a smooth first-order coefficient the commutator with mollification is uniformly $L^2$ bounded on compacts by the Lipschitz bound times the first absolute moment of the differentiated kernel plus a zeroth order term. It tends to zero on smooth inputs, hence on all $L^2$ inputs by density. This proves graph approximation also for distributional domains by partition of unity.

Given $v$ in the adjoint domain, project it onto $\ker\bar\partial$ in degree $(n,1)$. This projection preserves both the pairing with $f$ and the image under $\bar\partial^*$. Weighted Cauchy–Schwarz with the curvature and its inverse bounds $|\langle f,v\rangle|$ by the square root of the asserted integral times $\|\bar\partial^*v\|$. Represent the bounded functional on the closure of the adjoint range to obtain the solution estimate.

**Notes** The argument uses the full holomorphic square integrable space and the top-form norm. When applying it on the complement of a divisor, equality with the section space of the compactification must be checked separately. This is a direct proof of the determinant estimate used here, without a priority claim for direct image positivity.

**References**

- [Comparison] [Berndtsson, Theorem 1.2, pp. 2–3](https://arxiv.org/abs/math/0511225v2) — Compact smooth case only. The calculation on the open manifold does not invoke this result.
- [Comparison] [Zhang, Proposition 4.1, pp. 7–8](https://arxiv.org/abs/2102.02438v3) — Compact smooth case only. The calculation on the open manifold does not invoke this result.
