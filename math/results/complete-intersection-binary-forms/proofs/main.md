# Proof `R-YKBE6GL2`

<!-- navigation -->
[Statement](../README.md) `R-YKBE6GL2` · [C-IASDYZ5X](../../../constructions/volume-and-base-locus-models.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Package the three equations as coefficients of a general multilinear form in four triples of variables. Taking the coefficients in any one triple yields a smooth model with the other three hyperplane classes as coordinates by Bertini and Lefschetz. Fix two factors. The matrix in the remaining two triples is $3\times3$ with general bilinear entries. Rank at most one occurs over finitely many points, rank zero nowhere. Indeed evaluation at any base point is surjective and these incidence conditions have codimensions four and nine over a four-dimensional base. The two models over the determinant hypersurface parametrize the two kernel lines. They are isomorphic off the rank-one locus, above which the fibres are projective lines. Thus they are isomorphic in codimension one. On the rank-two locus the adjugate is a rank-one matrix of bidegree $(2,2)$ giving the two kernel lines by the Segre map. Their hyperplane classes sum to twice the sum of the two base classes. Hence exchanging the omitted factor with the first factor transforms $(a,b,c)$ to $(-a,b+2a,c+2a)$. Sections agree in all degrees by normality, hence volumes agree, also for real classes by continuity.

Permuting $a,b$ exchanges the two variables of $M$. Reflecting $c$ changes the sign of the second variable, and permuting $a,c$ acts by congruence $M\mapsto gMg^t$ with rows $(1,0),(1,-1)$. These generate signs, swaps and elementary shears, hence all unimodular congruences. A big class has $a+b+c>0$ on every model by intersection with the square of $(1,1,1)$. If the form were negative in some integral direction, we could take the primitive vector in that direction as the second vector of a lattice basis. Adding sufficiently large multiples of it to the first vector would then make $a+b+c$ negative because the quadratic leading term is the second diagonal entry. Thus the matrix is semidefinite, and openness excludes the singular boundary.

For $M>0$ put a shortest nonzero lattice vector second in a unimodular basis. It is primitive. Shear the first vector and change sign to arrange $b+c=y$, $0\le c\le y/2$, $a+c\ge y$. The class is now nef with $a\ge y/2$. Its cube is the coefficient of $H_1^2H_2^2H_3^2$ in $(\sum a_i H_i)^3(\sum H_i)^3$, namely $9((a+b+c)q+abc)$. This is positive and comparable to $q^2/y$ since $q=ay+bc\asymp ay$. This proves the cone and volume assertions, independently of the initial model.

A wall inside the positive cone is the orthogonality locus of an integral basis. For rows $(m,n),(p,r)$ the pairing is $amp+bnr+c(m+n)(p+r)$. No two of the three integral products have opposite signs. For instance $mp$ and $nr$ of opposite signs give $|mr-np|\ge2$, and the other pairs follow by changing the coordinate pair to $(m,m+n)$ or $(n,m+n)$. The three products cannot all vanish. No wall therefore cuts the open octant. On a wall reduce the matrix to diagonal form. A further orthogonal basis must then have $mp=nr=0$, so defines the same wall.

For local finiteness, fix a compact subset of the positive cone. On this subset the product of the squared lengths of any orthogonal unimodular basis equals the bounded determinant, and each length has a uniform positive lower bound. A uniform lower eigenvalue bound now leaves only finitely many such bases. Thus each open chamber carries one cubic polynomial.

**Notes** Example 4.2 takes exactly $n=2,m=3$ and three equations of multidegree $(1,1,1)$. The maps in Propositions 3.1 and 3.3 act between the marked bases of (2.2), so a permutation can enter the matrix. The adjugate computation fixes the convention here. Propositions 3.13–3.15 describe the movable cone, its Coxeter system and boundary. The estimate for the volume follows from the displayed nef cubic and reduction, without identifying the four models as one variety.

**References**

- [Hoff–Stenger–Yáñez, Construction 2.11, Propositions 3.1 and 3.3, Example 4.2](https://arxiv.org/abs/2207.11150v2) — The four marked complete intersections and the change of basis across the flops. Construction 2.11 is attributed there to Long Wang, Construction 7.2.
