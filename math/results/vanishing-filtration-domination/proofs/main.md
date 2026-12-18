# Proof `R-76J3MKFD`

<!-- navigation -->
[Statement](../README.md) `R-76J3MKFD` · [T-MQ739QIA](../../../theory/random-sections-and-stable-families.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Normalized log Gram asymptotics on the subspace of negligible relative codimension.
<!-- /inputs -->

**Argument** Transverse integration at a generic point of each component requires the order $b_i$ to satisfy $b_i/k-a_i>-1$. This is sufficient by simultaneous division in normal crossing charts, so precisely one vanishing order is required along $D$. The dimension of the complete system follows from the Hilbert polynomial on the normal projective model of the big semiample bundle. In passing from one vanishing order to the next, each added prime component costs at most the dimension of the corresponding restriction. On that component each of the finitely many fixed twists (a Cartier multiple of $L$ and the negatives of the components) embeds in a fixed sufficiently ample bundle by multiplication by a nonzero section. Thus the restricted system embeds in an ample power of exponent $O(k)$, of dimension $O(k^{n-1})$.

Choose continuous $v_j\downarrow\phi$ and write $G_j$ for the Gram matrix with weight $e^{-kv_j}$. On its unit sphere submean on balls of radius $1/k$ gives $|s|_{h^k}^{2/k}\le e^{v_j+o_{k,j}(1)}$, with the error tending to zero at fixed $j$. For $s\in W(l)$ there is also $|s|_{h^k}^{2/k}\le C\prod_{a_i=1}|z_i|^{2l/k}$ on smaller polydisks, uniformly in $j,k,l$. Indeed the upper bound $v_j\le\sup v_1$ gives local holomorphic coefficients at most $e^{Ck}$ by submean. Divide by the vanishing monomial on a fixed larger torus and apply the maximum principle, at additional cost at most $e^{Cl}$. Hence $A(s)\le C(k/l)^n$. For $l\ge\delta k$, $0<\delta<1/4$, the second bound supplies integrable domination. Take the pointwise supremum over this sphere and apply the first bound, taking the upper limit first in $k$ and then in $j$. The resulting area upper limit is at most one by dominated convergence.

Put $l_i=\lceil\delta k2^{-i}\rceil$ down to the first $l_M=1$. Decompose $W$ orthogonally for $G_j$ into $W(l_0)$ and successive increments $W(l_i)\ominus W(l_{i-1})$. Let $B_i$ be the larger of one and the area supremum on the unit sphere of block $i$, taking one for an empty block. Rescale the block forms by $(B_i/\lambda_i)^k$, with $\lambda_0=1-\delta$ and $\lambda_i=\delta2^{-i}$ for $i>0$. On the resulting unit sphere each component has area at most $\lambda_i$, and the whole vector has area at most one by subadditivity of the $2/k$ power. The relative rank of block $i>0$ is $O(\delta2^{-i})$ since $l_{i-1}>1$. For the resulting matrix $B$ the normalized log determinant increase over $G_j$ is at most

$$
\log\frac{B_0}{1-\delta}+C\sum_{i\ge1}\delta2^{-i}(1+|\log\delta|+i).
$$

The compressed Gram formula gives $\log\det G_j/(kr)\to-\mathcal E(P_\theta v_j)$ at each fixed $j$. Apply it to a Cartier multiple, dividing both the weights and energy by the same scaling factor on return to $L$. Since $\phi\le P_\theta v_j\le v_j$, the envelopes decrease to $\phi$. Taking the limits in $k$, $j$ and finally $\delta\downarrow0$ proves the assertion.

**Notes** Take the degree limit at fixed approximant and fixed $\delta$, then remove the approximation, then send $\delta$ to zero. A single uniform integrability bound on the whole space need not exist.
