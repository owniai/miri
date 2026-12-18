# Proof `R-W1JI7YHV`

<!-- navigation -->
[Statement](../README.md) `R-W1JI7YHV` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Continuous obstacle Gram limit on each resolution for the pullbacks of the complete ample systems.
- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — A positive subcritical entropy bound gives integrable conditional energies.
<!-- /inputs -->

**Argument** Consider continuous weights $u(x,y)$ on product resolutions and the normalized log Gram functionals $F_k=-(kN)^{-1}\log\det G_{k,u}$ in orthonormal bases at zero, using smooth product Hilbert volumes and a common Cartier progression. Work first at the smooth semipositive reference. The product Gram matrix is $\int P_x\otimes U_x$ where integration is against the first volume, $P_x$ is the first pointwise evaluation Gram matrix, and $U_x$ the second Gram matrix at $u_x=u(x,\cdot)$ of size $r$. Set $a_x=(\det U_x)^{1/r}$, $B=\int a_xP_x$ and $A_x=B^{-1/2}a_xP_xB^{-1/2}$. Then $\int A_x=1$ as an operator. Choose an orthonormal eigenbasis of $\int A_x\otimes (U_x/a_x)$. For each basis vector, evaluate the tensor products of $A_x$ with the spectral projections of $U_x$ on that vector. These weights sum to one after integration. Applying scalar concavity of the logarithm with these weights and summing over the basis gives

$$
\log\det\int A_x\otimes(U_x/a_x)\ge
 \int\operatorname{tr}(A_x)\operatorname{tr}\log(U_x/a_x)=0.
$$

Consequently the original determinant is at least $(\det B)^r$ and $F_{k,XY}(u)\le F_{k,X}(x\mapsto F_{k,Y}(u_x))$. The Gram limit gives this inequality for $F=\mathcal E\circ P$, with $P$ the psh envelope. Convergence on the compact family of slices is uniform by the sup norm Lipschitz bound one. Equality for additive weights is immediate at each level. It persists for continuous semipositive changes of product reference by translation and subtraction of the reference values.

Now $E(\rho)=\sup_{u\in C}(F(u)-\rho u)$. For the lower bound in this identity approximate any finite-energy psh potential from above by decreasing continuous obstacles. Their envelopes dominate the potential. The reverse inequality uses $Pu\le u$. Subtract $\rho u$ in the limiting inequality, then take the supremum. Measurability follows by taking a countable dense set of continuous tests, and the conditional energies are integrable by the entropy bound at a positive subcritical slope. Additive tests give equality for products.

**Notes** The argument uses products of complete systems. The inequality gives a mean of conditional energies. It cannot interchange a group infimum with the conditional integral. The Gram limit on fixed resolutions and the subcritical comparison enter through the two indicated inputs.
