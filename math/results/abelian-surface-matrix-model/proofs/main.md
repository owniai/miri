# Proof `R-J7EC66OV`

<!-- navigation -->
[Statement](../README.md) `R-J7EC66OV` · [C-IASDYZ5X](../../../constructions/volume-and-base-locus-models.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** An effective divisor on an abelian variety is nef, since one can translate it to meet any given curve properly. Thus a pseudoeffective $D$ has nonnegative degree on $z\mapsto(az,bz)$ for all integers $a,b$. The three pullback degrees for $P_1,P_2,C$ are $a^2,b^2,(a+b)^2$. Testing all rational directions gives $M(D)\ge0$.

For the converse, normalize the invariant area form on $E$ to have integral one. Pullback by the two projections and addition exhibits $M(D)$ as the Hermitian matrix of the invariant representative of $D$. Positive definiteness gives ampleness, first for rational coefficients by Kodaira and then by convexity on rational simplices in the positive cone. Semidefinite matrices are limits of positive definite ones, so the corresponding classes are pseudoeffective. Conversely, an ample class remains ample after subtraction of a small positive multiple of $P_1+P_2$, so its matrix is positive definite.

Finally, the three elliptic curves have self-intersection zero and pairwise intersection one. Kodaira vanishing and Riemann–Roch give $h^0(S,D)=D^2/2=uv-w^2$.

**Notes** This argument works in the indicated subspace even for elliptic curves with complex multiplication. It asserts no effectivity for a specified twist on the semidefinite boundary.

**References**

- [Comparison] [Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, Examples 2.2 and 4.4, pp. 4, 13–14](https://arxiv.org/abs/math/0505054v1) — The circular cone of a general product $E^2$ has this description. Here the three-dimensional subspace is fixed for arbitrary $E$.
