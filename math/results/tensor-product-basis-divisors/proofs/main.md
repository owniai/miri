# Proof `R-D99ADVYX`

<!-- navigation -->
[Statement](../README.md) `R-D99ADVYX` · [Q-ZIBSGFCM](../../../public-questions/periods-of-quantized-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** For a divisorial valuation $v$, the sum of orders of any basis of a space $A$ is bounded by $\int_0^\infty\dim\mathcal F_v^t A\,dt$, with equality for a basis adapted to its order filtration $\mathcal F_v^t A=\{s:v(s)\ge t\}$. For two filtrations a common adapted basis exists by choosing successive complements in the intersections of the flags and lifting bases of the double quotients. Thus in testing $v(G)$ one may choose each basis adapted to $v$ and a second order filtration.

First consider a basis of $A\otimes B'$ with $B'$ an $\ell$-dimensional complex subspace of a function field $K$. A subset of rank $s$ over $K$ in $A\otimes K$ has at most $s\ell$ members. Indeed projection to $s$ suitable coordinates is injective on its span over $K$, with the projected complex vectors in $(B')^s$. On a general closed fibre all subset ranks persist by nonvanishing of finitely many minors. Hence for any order $w$ on $V$, at most $\ell\dim\mathcal F_w^t A$ restricted vectors have order at least $t$ there. Integration bounds their average order by $C(A)A_V(w)$.

If $v$ restricts trivially to $\mathbf C(W)$, its centre dominates $W$. Represent the $B_i$ in this field by rational frames. The first strict inequality and the rank bound make the restriction of $G$ to a general fibre klt. Successive inversion of adjunction along a smooth parameter flag on the base gives klt near the fibre, proving the required inequality for $v$.

Otherwise the restriction of $v$ is a positive multiple of a divisorial valuation. Indeed its value group is discrete and the extension of residue fields has transcendence degree at most $\dim V$, whereas the full residue field has transcendence degree $\dim V+\dim W-1$. Equality in Abhyankar's bound for the base follows. Extract the divisor $E$ on a smooth model $W'$ and work near its generic point. Put $F=V\times E$. The lifted centre of $v$ dominates $E$. Choose the bases adapted to both $v$ and $F$. The pullback of their boundary has the form $\lambda F+G'$ with $F$ absent from $G'$ and

$$
\lambda=\sum_i\frac{c_i}{\dim B_i}\int_0^\infty\dim\mathcal F_E^tB_i\,dt
 \le A_W(E)\sum_i c_iC(B_i)<A_W(E).
$$

The initial blocks after removing $F$ give bases of $A_i\otimes\operatorname{gr}_E^j B_i$. Dividing by the appropriate power of a local parameter identifies the second tensor factor in each block with a subspace of $\mathbf C(E)$. Applying the rank bound to each block and summing their dimensions $\dim B_i$ proves that $G'|_F$ is klt on a general fibre over $E$. As before it is klt near that fibre. Inversion of adjunction gives plt for $F+G'$ there. Consequently $v(G')+v(F)\le A_{V\times W'}(v)$. Adding $(\lambda-1)v(F)$ yields a strict bound by $A_{V\times W'}(v)+(A_W(E)-1)v(F)=A_{V\times W}(v)$, since $v(F)>0$. This also handles the order of $F$ itself. The original bases have no larger order under the tested valuation.

**Notes** The rank estimate controls nondecomposable bases. The base divisor is extracted only after fixing the tested valuation.

**References**

- [Kawakita, Theorem, p. 1](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along the smooth flag. For the purely log terminal conclusion, perturb the residual boundary slightly while its restriction remains klt.
