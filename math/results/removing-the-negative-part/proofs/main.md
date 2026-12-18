# Proof `R-6GDTHMA5`

<!-- navigation -->
[Statement](../README.md) `R-6GDTHMA5` · [Q-0HAMZ4Q6](../../../public-questions/positive-parts-and-numerical-dimension.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-GIQX6AIM](../../elliptic-bundle-vanishing/proofs/main.md) — Use the positive part and the dimensions of the summands on the projective bundle.
- [R-J7EC66OV](../../abelian-surface-matrix-model/proofs/main.md) — Bound a boundary coefficient after adding the ample class H by the determinant of its positive definite matrix.
<!-- /inputs -->

**Argument** Use the projective bundle in the input, with $P_\sigma(D)=p^*A$, $P=D+bp^*H$ and $B=b(R+1+b)$. Take $R$ large enough that $\sqrt B<R+1$. For rational $R$ with $mR$ integral the summands of $H^0(m(RD+P))$ have second-coordinate degree $0\le j\le m(R+1)$.

For integral $R$ and $m=1$, summing over $0\le j\le\sqrt B/2$ gives a lower bound of order $R^{3/2}$. The upper bound has the same order, since adding the effective $H$ bounds even a boundary term by $O(R)$. For $Rp^*A+P$ the identical matrix occurs with $0\le j\le m$, giving section growth of order $R$. In the volume limit the possible boundary summand contributes $O_R(m^2)$ before division by $m^3$. The two volumes are $6\int_0^a(B-z^2)\,dz$ with $a=\sqrt B,1$ respectively, by Riemann sums and continuity. The first equals $4B^{3/2}$. Sandwich any sufficiently positive fixed integral twist between $P$ and $qP$ in the effective order up to linear equivalence. For the upper twist, use the same section estimates with $m=q$ and parameter $R/q$, and use homogeneity for volumes.

The lower and upper real exponents take the supremum of $k$ for which the liminf or limsup after division by $R^k$ is positive. The volume convention at $\epsilon=1/R$ agrees by homogeneity. For the integer versions take the maximum over integral $k$. On $X\times X$ use $D\boxplus D$ and $P\boxplus P$, where $\boxplus$ denotes addition of pullbacks. Künneth squares the section counts and multiplies the squared volumes by $\binom63$. For either pullback of $G$, restrict an effective representative numerically equivalent to $(RD+P)\boxplus(RD+P)$ to a general copy of $X$ in that direction. Its coefficient along $G$ is unchanged, since no other component contains $G$ on a general slice. It is therefore at least $R+1-\sqrt B$. Dividing by $R$ and taking the limit gives a lower bound of one on each pullback. The sum of the two pullbacks plus a semiample remainder represents $D\boxplus D$, giving the reverse bounds and no other negative coefficients. The real exponents therefore double to integers.

Finally $\kappa_\nu$ is the minimum dimension of a subvariety not numerically dominated. Domination means that on some principalization $\mu$ of the ideal of $V$, with $\mathcal I_V\mathcal O_W=\mathcal O_W(-E_V)$, for every ample $J$ and every $c>0$ there are $x,y>c$ with $x\mu^*D-yE_V+J$ pseudoeffective. Every fixed thickening of a point or curve imposes $O(R)$ conditions on $RD+P$, by comparison with an ample upper twist and its Hilbert polynomial. Indeed one can choose the multiplying section to avoid all associated points of the thickening. Hence $R\mu^*D-lE_V+\mu^*P$ is effective for each fixed $l$ and all sufficiently large $R$. Choose $\delta>0$ with $J-\delta\mu^*P$ ample, then take $l$ and $R$ successively large and scale by $\delta$. This gives $x=\delta R$ and $y=\delta l$, both above any prescribed bound. A very ample prime divisor cannot be dominated, since pushing forward would make $xD$ the sum of a pseudoeffective and an ample class for large $y$, contrary to the volume estimate.

For $p^*A$ the same length argument gives domination of points. Take a curve in $G\simeq S$ surjecting onto the first elliptic factor. It cannot be dominated, since for any such $\mu$ on a very general fibre of $W\to E$ the positive part restricts trivially and $E_V$ restricts to a nonzero effective divisor. Intersection with a fixed ample class on that surface bounds $y$. Restriction of pseudoeffective classes here follows by restricting a countable sequence of effective approximations.

**Notes** Section 2.6 of Choi–Park prints $\mathcal O(E_V)$ for the ideal of an effective divisor. Here the convention is $\mathcal O(-E_V)$, consistent with $x\mu^*D-yE_V+A$ and the ideal powers in Proposition 3.1.

**References**

- [Question] [Choi–Park, Question 3.8, p. 15, pp. 2–3, §§2.1, 2.6 and Proposition 3.1](https://arxiv.org/abs/2111.00934v1) — the real and integral exponents for both limits and numerical domination on normal projective $\mathbf Q$-factorial varieties.
