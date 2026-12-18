# Proof `R-GIQX6AIM`

<!-- navigation -->
[Statement](../README.md) `R-GIQX6AIM` · [C-IASDYZ5X](../../../constructions/volume-and-base-locus-models.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-J7EC66OV](../../abelian-surface-matrix-model/proofs/main.md) — Test ampleness and pseudoeffectivity of the coefficient classes and count sections in the positive definite range.
<!-- /inputs -->

**Argument** The first coordinate is a section of $D-p^*A$, so $D=G+p^*A$. Both summands twisted by $bH$ have positive definite matrices and are ample. Thus $P$ is ample.

For rational $R>0$ take $m$ with $mR$ integral. In $H^0(m(RD+P))$ the monomial of second-coordinate degree $j$, $0\le j\le m(R+1)$, has order $m(R+1)-j$ along $G$ and coefficient matrix $\left(\begin{smallmatrix}m(R+1+b)&j\\j&mb\end{smallmatrix}\right)$. Put $B=b(R+1+b)$. Effectivity requires $j\le m\sqrt B$, and strict inequality supplies $m^2B-j^2$ sections. For large $R$ we have $\sqrt B<R+1$. Taking the largest integer strictly below $m\sqrt B$ and letting $m$ grow gives $\operatorname{ord}_G\|RD+P\|\le R+1-\sqrt B$.

For the reverse bound even under numerical equivalence, take any effective real divisor $T\equiv RD+P$ with coefficient $c$ along $G$. On $G\simeq S$ the tautological bundle restricts to $A+U$ and $G|_G=U$. Thus $(T-cG)|_G$ is effective of class $(R+1)A+bH+(R+1-c)U$. Its matrix is positive semidefinite, so $(R+1-c)^2\le B$. This proves equality. Dividing by $R$ and passing to the limit along the ample perturbations $D+P/R$ gives $\sigma_G(D)=1$. For $mD$ itself only $j=0$ occurs, so its ordinary asymptotic order also equals one. All other prime coefficients of $N_\sigma(D)$ vanish because $D-G$ is semiample. Thus $P_\sigma(D)=p^*A$.

**Notes** The ordinary asymptotic order of $D$ along $G$ also equals one. The dimension formula makes no assertion on the semidefinite boundary.

**References**

- [Method] [Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, Example 2.2 and (1), pp. 4–5](https://arxiv.org/abs/math/0505054v1) — Cutkosky’s split bundle construction as described there. Here $A$ lies on the nef boundary and the cutoff in the summands gives the order along $G$.
