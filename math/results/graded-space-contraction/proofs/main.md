# Proof `R-WML7MFS8`

<!-- navigation -->
[Statement](../README.md) `R-WML7MFS8` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-SSY0TIIU](../../weighted-derivative-rows/proofs/main.md) — Use the weighted coordinates and reduction by length.
<!-- /inputs -->

**Argument** By the pivot identity only terms with $v(b_l)+g_l=g$ contribute to the reduction. The columns $t^{g-g_l}q_l$ for $g-g_l\in\mathbb Z$ therefore give a basis at $g$, with distinct unit vectors as pivot coordinates.

Take $q=\lfloor s\rfloor$ and $\eta=t^{-q}D$ with $D\in\mathcal H$, $(\eta x_i)_i\in\Lambda$ lifting $\tau$. Apply $-\eta$ to the coefficient column $p$. For a word $w$ of length $l$ we have
$L_{i,w}(-\eta p)=(\eta L_{i,w})p-\eta(L_{i,w}p)$.
The last term has valuation at least $g-\lambda_i-sl-q$, strictly greater than the required $g-s-\lambda_i-sl$. In the first term the new outer letter is $t^{-q}D$. Commuting $D$ to the inside produces words of length at most $l$, with integral coefficients before multiplying by $t^{-q}$. All such errors satisfy the same strict bound.

At point $i$ choose $D_i\in\mathcal H$ with $D_i x_i=\eta x_i$, possible by the lattice condition. On each individual section function $f$ at this point, $Df=t^q D_i f$. Thus the innermost letter $D$ after multiplication by $t^{-q}$ can be replaced by $D_i$. Terms where derivatives hit $t^q$ have length at most $l$ and integral coefficients since every letter preserves $t^q R$. They too have strictly higher valuation. The resulting word of length $l+1$ gives the required bound at $g-s$, and its residue is exactly the contraction. The lift $D_i$ may depend on $i$.

**Notes** The local lifts may vary with the label. All letters preserve every power of the uniformizer.
