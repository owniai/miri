# Proof `R-6L69JYXP`

<!-- navigation -->
[Statement](../README.md) `R-6L69JYXP` · [C-IASDYZ5X](../../../constructions/volume-and-base-locus-models.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Map the plane to itself by $[U:V:W]\mapsto[-U^2:V^2:W^2]$. The vertices $A$ map to themselves. The other points map in groups of four to seven points $B$ with parameter $t=u^2$ in the parametrization

$$
[X:Y:Z]=[-(1-t)^2/t:t(1-t):1],\qquad X^2Y+Y^2Z+Z^2X-3XYZ=0 .
$$

The parametrization homogenizes to three cubics without common zero, with inverse $t=(Y-Z)/(X-Z)$ on a dense open set. Thus the curve is irreducible of degree three. Its node $[1:1:1]$ has preimages $\omega,\bar\omega=(1\pm i\sqrt3)/2$. The vertices correspond to $0,\infty,1$.

Blow up the ten image points and call the strict cubic $T$. We first show every other irreducible curve $D$ meets $T$. For exceptional curves this is immediate. Otherwise, if $D\cdot T=0$, the degree-$d$ plane curve below $D$ cuts out exactly the assigned multiplicities at the ten points. Divide its equation by the $d$th power of a coordinate linear form, whose zeros on the cubic are all vertices. The resulting rational function on the normalization has equal nonzero values at the two preimages of the node. Factoring it into linear factors gives $\prod j(t)^{m_t}=1$ for its divisor, where $j(t)=(t-\omega)/(t-\bar\omega)$ and $j(\infty)=1$. The three vertex factors are roots of unity.

For the seven other parameters write $t=a/b$ in lowest terms. The pairs $(a,b)$ are $(16,25),(64,289),(25,169),(144,1369),(49,625),(256,4225),(81,1681)$. The integers $a^2-ab+b^2$ have respective prime factors $37,409,109,73,61,3217,157$, each dividing no other listed norm, by direct reduction. A prime of $\mathbf Q(\sqrt{-3})$ over the indicated factor dividing $a-b\omega$ cannot divide its conjugate, by coprimality and exclusion of $3$. Taking its valuation in the product relation forces the corresponding multiplicity to vanish. All seven vanish. Hence the three vertex multiplicities sum to $3d$ and each equals $d$, impossible for a nonzero degree-$d$ homogeneous form.

Write $(d\mid m_i)=dH-\sum m_iE_i$. Here $T=-K$, $T^2=-1$. For $e=D\cdot T\ge1$, adjunction yields $D^2\ge e-2$, so $(D+eT)^2\ge(e+2)(e-1)$ and $(D+eT)\cdot H>0$. With $r=(5-\sqrt{21})/2$ the vector $w=(8+r\mid(1+r)^3,3^7)$ has $w^2=w\cdot T=0$ and positive degree. Both $w$ and $D+eT$ lie in the closed positive cone, so $w\cdot D=w\cdot(D+eT)\ge0$. Thus $w$ is nef. Now

$$
w+(1-2r)T=(11-5r\mid(2-r)^3,(4-2r)^7).
$$

After division by $2-r$ the class is pseudoeffective and orthogonal to $w$. Lowering its degree violates nef intersection, while increasing it by any positive amount gives a big class. Taking rational approximations from above and clearing denominators shows the infimum of $d/m$ for multiplicities at least $m$ at $A$ and $2m$ at $B$ is $\beta=(11-5r)/(2-r)$.

Pullback doubles degrees and orders at the vertices and is étale over $B$. Conversely multiply any degree-$d$ form of uniform order at least $m$ at the $31$ points by its three other sign translates. The product is even in $U,V$, hence also in $W$ by homogeneity, so descends to a form of degree $2d$ with orders at least $2m,4m$ respectively. The uniform infimum is therefore $\beta$. For a finite reduced set these orders define symbolic powers, and subadditivity identifies this infimum with $\lim_{m\to\infty}\alpha(I^{(m)})/m$, where $\alpha$ is the least nonzero degree. Scalar extension preserves the ranks of the vanishing conditions. Simplification gives the stated value and $51\sqrt{21}<239$ gives the strict inequality.

**Notes** The rational coordinates, strict inequality and sign descent are the particular claims. No priority claim is made for irrationality of a Waldschmidt constant.
