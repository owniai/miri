# Proof `R-SSY0TIIU`

<!-- navigation -->
[Statement](../README.md) `R-SSY0TIIU` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HS5BF6ZA](../../transversal-basis-minimax/proofs/main.md) — Obtain prices and exchange inequalities on the finite set.
- [R-JVTH2G3M](../../lattice-rank-bound/proofs/main.md) — Use the bracket and projection properties.
- [R-BJPL3NT2](../../single-point-derivative-determinants/proofs/main.md) — Use full rank to choose finite single-point bases.
<!-- /inputs -->

**Argument** At $s=0$ retain an optimal transversal and a basis at each point realizing $h_i$. In the transversal pricing formula bound the unrestricted minimum by the average over these $N$ bases. Their average multiplicity vector is $\mathbf1$, so the weights cancel and $h(0)\le N^{-1}\sum_i h_i$.

For irrational $s>0$ let $j_i$ be the lengths of minimizing rows and $q_l$ the dual columns. Apply the weighted pivot identity with $\omega_{i,w}=s|w|$, so $g_i=sj_i+\lambda_i$. It suffices to retain the pivots and for each $(i,l)$ a minimizer of $v(L_{i,w}q_l)+s|w|$. These exist by integrality, full one-point rank and $s>0$. The resulting exchange bounds hold for every word by construction.

At level $g$ reduce columns for which $\min_{i,w}(v(L_{i,w}p)+s|w|+\lambda_i)$ is at least $g$. At $i$ there is at most one $j\in\mathbb Z_{\ge0}$ with $m=g-\lambda_i-sj\in\mathbb Z$. Record $\overline{t^{-m}L_{i,w}p}$ for $|w|=j$, or zero if no such $j$ exists.

These residues define symmetric $j$-linear forms on $W_i$, with scalars in degree zero. Indeed changing letters in $\mathcal H$ by linear combinations over $R$ gives multilinearity modulo shorter words, which have strictly higher required valuation. Commutators also shorten words since $\mathcal H$ is closed under brackets. Thus a letter projecting to zero in $W_i$ can be moved innermost. It lies in $\ker(\mathcal H\to\Lambda_i)+t\mathcal H$, where the kernel kills the local section functions by the étale coordinate rule. This proves descent.

Denote the image of this reduction by $U_{[g]}$, a $\kappa$-linear space. Multiplication by $t$ shifts $g$ by one and does not change the image, hence $[g]\in\mathbb R/\mathbb Z$ suffices. Put
$U=\bigoplus_{[g]}U_{[g]}\subset\bigoplus_i\bigoplus_{j\ge0}\operatorname{Sym}^j W_i^*$.
Distinct grades have disjoint components $(i,j)$.

**Notes** Irrationality separates lengths modulo integral orders. The proof uses only finitely many pivot tests at any fixed parameter.
