# Proof `R-PMWR6QPL`

<!-- navigation -->
[Statement](../README.md) `R-PMWR6QPL` · [Q-77NSXT7C](../../../public-questions/arithmetic-partition-functions.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-QVFO2EEC.b](../../negative-temperature-intervals/proofs/main.md#part-b) — The unnormalized subcritical free energy in the orthonormal convention.
- [R-9DISV64S](../../klein-quotient-smoothing/proofs/main.md) — Smooth KE double planes with finite automorphism group at small rational parameters.
<!-- /inputs -->

**Argument** Work over $\operatorname{Spec}\mathbb Z$ in relative dimension $n$. Let $\mathcal L$ denote the given bundle and fix the identification over $\mathbb Q$. If only complex isomorphism is given, a rational identification exists by scalar extension on sections of the quotient bundle. Its one-dimensional space of sections has a nowhere vanishing generator since this holds after base change. The scalar choice affects both sides.

In the metric induced by the probability volume $dV_{\mathrm{KE}}$ define $Z_k^{\mathbb Z}$ by integrating the $-2/k$ power of the norm of the degree-$k$ evaluation determinant in an integral basis of $H^0(\mathcal X,\mathcal L^k)$ against $dV_{\mathrm{KE}}^N$, $N=h^0(X,-kK_X)$. This module is a full lattice by flatness and base change over $\mathbb Q$. Write $G_k$ for the Gram matrix of the integral basis in the volume-one KE inner product.

Uniqueness implies conjugation invariance. Every automorphism preserves the metric, so the complex linear algebraic automorphism group is compact and therefore finite. Liu–Xu–Zhuang give K-polystability, hence K-stability in this case, and $\delta>1$ by the first paragraph of the proof of their Theorem 5.2. The open-temperature limit at $\beta=-1$ gives $\log Z_k^{\mathrm{orth}}=o(N)$ since the KE law minimizes entropy minus dual energy with value zero. Changing basis multiplies the squared determinant by $\det G_k$, so $\log Z_k^{\mathbb Z}=\log Z_k^{\mathrm{orth}}-k^{-1}\log\det G_k$.

The integral basis is real, hence its real covolume is $\sqrt{\det G_k}$. The arithmetic model is integral by flatness and generic integrality. The generic bundle is ample, it is vertically nef by assumption and its archimedean metric is smooth positive. Apply arithmetic Hilbert–Samuel with auxiliary bundle $\mathcal L^{-1}$, which is canonical on the generic fibre, and power $k+1$. In coordinates with $dV_{\mathrm{KE}}=h|dz|^2$, the adjoint norm density of a coefficient $f$ is $|f|^2 h^{k+1}|dz|^2=|f|^2 h^k dV_{\mathrm{KE}}$. A constant volume convention contributes only $O(N)$ to the log determinant. Thus $-\tfrac12\log\det G_k=h_{\mathrm{GS}}(k+1)^{n+1}/(n+1)!+o(k^{n+1})$. Since $N\sim \operatorname{vol}(L) k^n/n!$, substitution gives the stated limit.

The factor of one half can also be checked by rescaling the lattice. Replacing it by $p^k$ times itself changes $\log Z$ by $-2N\log p$ and the height by $-(n+1)\operatorname{vol}(L)\log p$ under the matching identification. Indeed take $\mathcal L(-\mathcal X_p)=p\mathcal L$ with the inclusion on the generic fibre. Pullback under multiplication by $p$ scales the squared metric by $p^2$, giving the height change from the constant-potential variation formula.

To see that the height need not vanish, take any sufficiently large integer $m$ and consider the double plane with branch polynomial $m^2 UVW(U+V+W)+U^4+V^4+W^4$. Over $\mathbb Q$ this is the degree-two del Pezzo family of the quartic smoothing at $\tau=1/m^2$ after rescaling the covering coordinate. Its KE metric is unique by discreteness and transitivity on KE metrics. Over $\mathbb Z$ take the finite flat double cover given by the algebra $\mathcal O\oplus\mathcal O(-2)$ on the projective plane with multiplication defined by the quartic. It is projective and flat over $\mathbb Z$, and the pullback of $\mathcal O(1)$ is relatively ample. For the two lattice choices with $p=2,3$, the heights differ by $6\log(3/2)$ in absolute value. At least one is nonzero, so the formula without the factor $1/2$ fails on at least one of these models under the real-covolume convention.

**Notes** Formula (1.5) uses the power $-2/k$. With the real arithmetic degree in Berman–Freixas i Montplet, the printed left side of Conjecture 5.2 has limit twice the intersection. A convention doubling arithmetic degree changes the statement. No interpretation of the author’s intended convention is needed.

**References**

- [Question] [Berman, 8ECM, arXiv:2112.04791v2](https://arxiv.org/abs/2112.04791v2) — Formula (1.5), p. 4 and Conjecture 5.2, pp. 31–32, specify the determinant power, lattice and proposed limit.
- [Berman–Freixas i Montplet](https://arxiv.org/abs/1209.0996v1) — Sections 2.4 and 4.1–4.4, especially (4.4) and Theorem 4.3, for the adjoint metric, real degree, height variation and arithmetic Hilbert–Samuel formula.
- [Comparison] [Andreasson–Berman](https://arxiv.org/abs/2406.19785v1) — §5.2, Theorem 5.3, curve precedent.
- [BBEGZ](https://arxiv.org/abs/1111.7158v3) — Definition 4.2, Theorems 4.8 and 5.1 for the entropy minus energy minimum and uniqueness under discrete automorphisms.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Theorem 5.2 and the first paragraph of its proof, pp. 34–35, give K-polystability from KE existence and a strict stability threshold in the discrete case.
