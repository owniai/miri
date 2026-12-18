# Proof `R-I1RCMAWP`

<!-- navigation -->
[Statement](../README.md) `R-I1RCMAWP` · [Q-SUI3OJPY](../../../public-questions/gibbs-integrability-and-ke-metrics.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZRZ7JMWE](../../double-cover-characters/proofs/main.md) — Construct the strict semistable deformation, its parameter projection and its anticanonical character.
- [R-FASHHQF8](../../fixed-level-group-integral/proofs/main.md) — Integrate in the scalar and semisimple directions at each large degree.
- [R-6GEZ2NN3](../../gorenstein-determinant-localization/proofs/main.md) — Apply the fixed-degree criterion again to the product deformation.
- [R-L2D9NJNE](../../affine-slice-flag-types/proofs/main.md) — Lift the product parameter map to the affine slice and identify the stabilizer.
<!-- /inputs -->

**Argument** Use the smooth member of the double-cover and quadrics construction. Its K-moduli point specializes to a different, singular closed orbit. The K-polystability criterion for weak Kähler–Einstein metrics precludes such a metric on the smooth member. Nevertheless the group integral estimate yields finiteness of the canonical density $|\det_k|^{-2/k}$ on the full product for every sufficiently large $k$. On a log resolution at fixed degree this is exactly strict inequality $\gamma_k>1$ for the threshold of $\operatorname{div}(\det_k)/k$.

On this member the divisor $D_0=(z=0)=Z\times B$ has discrepancy one. Choose homogeneous representatives of bases modulo the quadrics, multiply by $z^j$ and the corresponding base sections in the character formula. For each $j$ their leading coefficients along $D_0$ are independent. By flatness and high-degree vanishing their total count is the dimension $N_k$ of the full system, giving an adapted basis. Hence $S_k(D_0)=1+w_k/(kN_k)$. Blowing up $D_0^{N_k}$ gives log discrepancy $N_k$ and determinant order at least $kN_kS_k(D_0)$ by expanding in this basis. It follows that $\gamma_k\le(1+w_k/(kN_k))^{-1}\to1$, since $N_k$ has degree $24$ and $w_k$ has degree $23$.

For $n=24+e$, $e\ge2$, take the product of the family with the Fermat hypersurface $T\subset\mathbb P^{e+1}$ of degree $e+1$. Raising coordinates to that power gives a log crepant Galois quotient by the arrangement of $e+2$ general-position hyperplanes on $\mathbb P^e$, each of weight $e/(e+1)$. These weights sum to less than $e+1$ and each is strictly below their sum divided by $e+1$. The arrangement, covering and KE criteria give a KE metric. The hyperplane class is anticanonical. Comparison of mixed monomials and pure powers in its equation excludes infinitesimal projective stabilizers, so the connected automorphism group is trivial.

The central product has the product weak KE metric and the original connected group, by splitting the tangent sheaf and taking global sections. A lift of a vertex point times any fixed point of $T$ still forces all first-order coefficients to vanish. Therefore the slice projection and the bound $|s|\le C_R e^{-a}$ persist. Both $N_k$ and $w_k$ are multiplied by $h^0(T,-kK_T)$, since the section space is a tensor product with a trivial representation on the new factor. The same scalar integration and the fixed-degree criterion give eventual finiteness. The adapted basis tensored with any basis on $T$ gives the same upper bound, while the central fibre of the degeneration is again singular.

**Notes** This disproves the implication from eventual strict inequalities to KE existence in the cited formulations. The limiting threshold has no strict margin. The product construction does not give dimension $25$.

**References**

- [Question] [Berman, Conjecture 6.1, pp. 34–35](https://arxiv.org/abs/1307.3634v2) — The preceding definition requires finiteness at every sufficiently large level.
- [Question] [Berman, definition preceding Conjecture 1.2 and its first assertion](https://arxiv.org/abs/2112.04791v2) — Eventual finiteness and the implication to existence of a unique KE metric.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Equivalence of K-polystability and existence of a weak Kähler–Einstein metric.
- [Fujita, Theorem 1.5 and Corollary 1.6](https://arxiv.org/abs/1709.08213v1) — K-stability test for hyperplane arrangements in general position.
- [Zhuang, Corollary 4.13(1)](https://arxiv.org/abs/2004.09413v3) — Transfer of K-polystability under a finite surjective log crepant Galois map.
