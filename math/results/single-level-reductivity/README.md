# Single-level reductivity and balanced configurations `R-PRSX95MW`

<!-- navigation -->
[Q-UH3LBRK6](../../public-questions/single-level-reductivity.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $(X,\Delta)$ be a smooth complex projective klt log Fano pair of dimension $n$ with effective rational boundary, $L=-(K_X+\Delta)$, $H=\operatorname{Aut}^0(X,\Delta)$ and $G\subset H$ a closed reductive subgroup of rank $r$. Fix a positive rational $k$ with $A=kL$ a line bundle and $N=h^0(X,A)>0$. Let $D$ be the evaluation determinant divisor on $Y=X^N$ and $\Delta^{[N]}$ the sum of boundary pullbacks. Assume that a positive power of the determinant section is $G$-invariant for the natural lift on a divisible power of $A^{\boxtimes N}$, and that $\operatorname{lct}(Y^{ss}_G,\Delta^{[N]};D/k)>1$ for the semistable locus in that lift.

Let $R$ be the connected kernel in $G$ of the projective action on the complete system $|A|$. Use simple factors up to finite central covers. For a simple group $J$ let $c(J)$ be one plus the greatest height of a positive root, its Coxeter number.

Let $b$ be the general orbit dimension on $X$ of a Borel subgroup of a Levi subgroup of $H$. Equivalently, $n-b$ is the complexity of this reductive action. Put $e=\min(n-b,n-r-1,n-N-1)$.

Under these hypotheses $H$ is reductive if **any** of the following holds.

* $N\ge n-4$.
* Every simple factor $J$ of the derived group of $R$ has a semisimple Lie subalgebra of full rank whose simple factors have Coxeter numbers at most $N$. One may take the whole Lie algebra of $J$. In particular, for $N\ge2$ this test allows any number of factors of types $A_1,B_l,C_l,D_{2l},E_7,E_8,F_4,G_2$ with no upper bound on the classical ranks. At $N\ge4$ the only possible obstructing type is $A_l$ with $l\ge N$.
* $N\ge2$ and the identity component of the general $G$-stabilizer on $Y$ is reductive. It is enough that the general one-point stabilizer for $R$ on $X$ have reductive identity component.
* $k$ and $k\Delta$ are integral and $G$ has an open orbit on $X$. At $k=1$ with $\Delta=0$ it suffices that $G^0$ be semisimple and $X$ have Picard number one, or that some closed $G^0$-orbit in $Y\setminus D$ have stabilizer with semisimple identity component.
* $n-b\le3$, or $n-r\le4$. The former includes $n-\operatorname{rank}H\le3$.
* $A=hP$ for a line bundle $P$ and a positive integer $h\ge\max(3,2e-7)$.

At any $k\le1$, the hypotheses themselves force every nonzero exterior power of $H^0(X,A)$ to be irreducible under the connected projective action, in the sense of having no proper nonzero invariant subspace. Moreover the two first-level conditions on the group and orbits above still force an open orbit on $X$. The deduction of reductivity from an open orbit here uses the integral-level condition.

More precisely, failure of reductivity requires a simple factor $J$ failing the second test, of rank $s$, with

$$
N<c(J)\le n-4-(r-s).
$$

It also requires a smooth variety $F$ of Fano type with $4\le\dim F\le\min(n-b,n-c(J)-(r-s))$ and an ample line bundle on $F$ with no section in degree $h$ whenever $A=hP$. One can even require $\operatorname{Aut}^0(F)$ to be unipotent.

In particular all dimensions through five are covered, as is dimension six with $N\ge2$. The rank-independent divisibility bound $h\ge\max(3,2n-11)$ suffices. For a boundary-free pair at an integral level one may take $h=k$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
