# Proof `R-N1THKI5I`

<!-- navigation -->
[Statement](../README.md) `R-N1THKI5I` · [Q-3H5Q4TPV](../../../public-questions/gushel-mukai-fano-varieties.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** These are sufficient conditions on the branch. The proof does not establish the required branch bounds for all smooth covers.

<!-- inputs -->
**Inputs**

- [R-B1MF01HU](../../ordinary-gushel-mukai-fourfolds/proofs/main.md) — Use quantitative local bounds off the closed orbit of the fivefold base and global strict stability of the branch in the exceptional model-quadric case.
<!-- /inputs -->

**Argument** By the double cover description in Liu–Wang, Remark 2.3(2), the base $M=M_n$ is a smooth hyperplane section of $\operatorname{Gr}(2,5)$ for $n=5$ and the Grassmannian itself for $n=6$. Let $H$ denote the Plücker class and its restrictions. The smooth branch $Q=Q_{n-1}$ belongs to $|2H|$. By adjunction $-K_M=(n-1)H$ and $-K_Q=(n-3)H$. We will prove

$$
(n-2)S_H^M(v)+\tfrac12 v(Q)<A_M(v)
$$

for every prime divisor order $v$ over $M$, then pass from the pair to the cover.

For a smooth projective variety $Y$ and an ample divisor $H$, write $S_H^Y(v)=\lim_k S_k(v)$, where $S_k(v)$ is the largest average order of a basis of $H^0(Y,kH)$ divided by $k$. The local threshold $\delta_x(Y,H)$ is the infimum of $A_Y(v)/S_H^Y(v)$ over prime orders whose centres contain $x$. The global threshold uses all prime orders; we omit the polarization for the anticanonical class. A basis adapted to the order filtration achieves $S_k(v)$ by summing the dimensions of its steps. Two flags have a common adapted basis by lifting bases of the successive double quotients.

**Restriction.** On a smooth $n$-fold $Y$ let $V\in|bH|$ be smooth irreducible through $x$ with $\delta_x(V,H|_V)\ge D>0$. For $v$ centred through $x$,

$$
S_H^Y(v)\le\frac{v(V)}{b(n+1)}+\frac{n}{(n+1)D}\big(A_Y(v)-v(V)\big).
$$

We use the compatible bases and adjunction argument of Abban–Zhuang, Lemma 3.1 and Theorem 3.3. Choose a basis adapted to both $v$ and $V$. The coefficient along $V$ in the normalized basis divisor is $\sum_{j\ge1}h^0((k-bj)H)/(k h^0(kH))\to1/(b(n+1))$ by the Hilbert polynomial. After removing $V$, the restricted blocks consist of bases of the images of restriction in degrees $k-bj$. All sufficiently large such degrees give the full systems by Serre vanishing. Their total normalized remaining degree tends to $1-b/(b(n+1))=n/(n+1)$. For any fixed small error, Blum–Jonsson Corollary 3.6 bounds the order of each sufficiently large normalized block at every relevant prime by $(1+\mathrm{error})A_V/D$. The finitely many small degrees contribute $o(1)$ relative to discrepancy since each fixed system has a positive local alpha invariant, and its dimension is bounded independently of $k$. Thus the restricted remainder is log canonical near $x$ after scaling by any positive rational below $(n+1)D/n$ for large $k$. Inversion of adjunction with coefficient one on $V$, followed by passage to the limit, proves the estimate.

**Branch thresholds.** Write $t=v(Q)/A_M(v)\in[0,1]$ and $D=\delta(Q,H)=(n-3)\delta(Q)$. For $t>0$ we can apply the restriction inequality with $b=2$ at any closed point of the centre. When $t=0$ we use only the base bound.

In dimension five the defining alternating form has rank four. Let $K$ be its kernel line and $\Pi\simeq\mathbf P^3$ the locus of two-planes containing $K$. Liu–Wang, Theorem 4.1, gives $\delta(M_5)=15/16$. Thus for $t>0$ we have

$$
\frac{S_H^M(v)}{A_M(v)}\le\min\left\{\frac4{15},\frac t{12}+\frac{5(1-t)}{6D}\right\}.
$$

The first bound holds also at $t=0$. For $D\ge15/7$ these bounds give strict comparison with $(1-t/2)/3$ except possibly at $t=2/5$. Indeed the first term suffices below $2/5$ and the second is affine, giving at most $4/15$ at $2/5$ and $1/12$ at $1$.

Even at $2/5$ equality would force $v$ to compute $\delta(M_5)=15/16$. By Zhuang Theorem 1.5 the centre must contain the unique minimal optimal destabilizing centre, which is invariant under every automorphism. Any nonempty closed invariant subset contains $\Pi$. In fact scaling the kernel line $K$ contracts a plane with nonzero projection onto $K$ to a point of $\Pi$ in the limit, and a shear into $K$ first makes this projection nonzero. These maps preserve the alternating form and the symplectic group is transitive on $\Pi$. But $t>0$ would then imply $\Pi\subset Q$, impossible by Lefschetz. Indeed $\Pi$ would be a divisor on the smooth fourfold $Q$ with $H^3\Pi=1$ whereas $\operatorname{Pic}(Q)=\mathbf Z H$ and $H^4=10$. For a centre contained in $Q$ the same argument only needs $\delta_x(Q,H)\ge15/7$ at one point $x$ of the centre.

The ordinary fourfold criterion gives $D\ge15/7$ in the stated rank-three cone case. The same follows under the pointwise alternative in the claim, since both local anticanonical bounds $25/23$ and $675/616$ exceed $15/14$.

For $M_6=\operatorname{Gr}(2,5)$ the base is K-semistable, so the first bound is $1/5$. This is strictly less than $(1-t/2)/4$ for $t<2/5$. For $t\ge2/5$ the restriction bound is $t/14+6(1-t)/(7D)$ with $D=3\delta(Q_5)$. If $D>3$, it is strictly below $(1-t/2)/4$ at both $2/5$ and $1$, hence throughout this range.

**The smooth quadric section of the closed orbit.** Return to $M=M_5$ and suppose that $Q=Q_4$ contains no plane and meets $\Pi$ in a smooth quadric surface. We prove

$$
3S_H^M(v)+v(Q)/2<A_M(v)
$$

for every prime order $v$. The ordinary fourfold result gives $D>2$. If the centre is not contained in $Q$, the base bound $4/15$ suffices. If it is contained in $Q$ but not in $\Pi$, the ordinary fourfold proof gives $\delta_x(Q,H)\ge15/7$ at a point $x$ of the centre outside $\Pi$. Indeed the common-column exception lies in $\Pi$, and the double-root case gives exactly the required lower bound. We treat centres in $Q\cap\Pi$ below.

The alternating form induces a symplectic form on $\mathbf C^5/K$. Suppose first that in some symplectic coordinates on $\Pi$ with pairs $(0,2),(1,3)$ the equation of $Q|_\Pi$ is proportional to $X_0 X_2+X_1 X_3$. In the Plücker coordinates of Liu–Wang §4.1 these are precisely the four coordinates along $K\wedge(\mathbf C^5/K)$. Scaling $K$ alone is an automorphism of $M_5$. On equations, scaling these four coordinates by $s$ and dividing the equation of $Q$ by $s^2$ degenerates it as $s\to\infty$ to $Q_0=(X_0 X_2+X_1 X_3=0)$ on $M_5$. Liu–Wang Theorem 5.6 gives K-polystability of $(M_5,Q_0/8)$.

This degeneration transfers the semistability inequality to $(M_5,Q/8)$ for every such branch, even if the branch is not general. For fixed $v$ take a basis of $H^0(kH)$ adapted to both the weight flag of this scaling and the order of $v$. The normalized basis divisor $B_k$ degenerates to another basis divisor $B_{k,0}$ by independence of the weighted initials. For any rational $0<\rho<1$ and all sufficiently large $k$, the pair with boundary $Q_0/8+\rho(15/4)B_{k,0}$ is lc. Indeed Zhuang Theorem 2.5 gives $(15/4)S_H^M(u)\le A_M(u)-u(Q_0)/8$ for all prime orders $u$, and Blum–Jonsson Corollary 3.6 bounds $u(B_{k,0})$ by $(1+o(1))S_H^M(u)$ uniformly. Semicontinuity for the simultaneous degeneration gives log canonicity with $Q,B_k$. Letting $k$ grow and then $\rho$ tend to one yields $(15/4)S_H^M(v)\le A_M(v)-v(Q)/8$.

For $t>0$, restriction with $D>2$ gives $(12/5)S_H^M(v)\le A_M(v)-(4/5)v(Q)$, strictly for $t<1$. At $t=1$ we have $S_H^M(v)/A_M(v)\le1/12$, so the preceding estimate from $Q_0/8$ is strict instead. Adding $4/9$ of the estimate from $Q_0/8$ and $5/9$ of the restriction estimate gives the required strict inequality for the half-branch pair. This argument also applies whenever a one-parameter group of automorphisms degenerates $Q$ to $Q_0$.

**The chart along the closed orbit.** Write the ambient basis as $e_0,\ldots,e_4$ with $e_0$ spanning $K$, and symplectic pairs $(e_1,e_4),(e_2,e_3)$ of pairing one on the complement. At any $p\in Q\cap\Pi$ take $p=[e_0\wedge e_1]$. On the standard affine chart for $M_5$ a two-plane has rows

$$
e_0+t e_2+u e_3+n e_4,\qquad e_1+x e_2+y e_3+z e_4,
\qquad n=ty-ux.
$$

Here $t,u$ are coordinates, unrelated to the earlier discrepancy ratio. The hyperplane sections include $1,x,y,z,t,u,n,tz-nx,uz-ny$, and $\Pi$ is $t=u=0$. We use the torus of diagonal scalings of $(x,y,z,t,u)$ by $(X,Y,XY,XH',YH')$, which preserve the chart equations and extend to $M_5$ by scaling the ambient basis. We trivialize by the constant Plücker coordinate. For another use of extra coordinate orders at centres in $\Pi$ where the branch section is smooth, compare Jihao Liu, Proposition 16.25, Case 2.

Suppose first the linear part of the local branch equation has nonzero $x$ coefficient. For every basis divisor $B_k$ of $kH$, normalized by $k h^0(kH)$, we have log canonicity near $p$ of

$$
(3-o(1))B_k+\tfrac12 Q+\tfrac14(u=0),
$$

where the loss is uniform in the basis. Use the lowest weights $(4,5,5,5,7)$ in the indicated coordinate order, refining ties. The nine sections above give $1,x,y,z,t,u,ty,tz,uz$, and the equation has initial $x$. Indexing these monomials from zero, cone from zero over $12568,12378,12678,14567,15678$. The five simplices have determinant of absolute value one and the weighted mean is $(1/6,7/30,3/10,3/10,7/30)$. They fill the degree five by the same lattice argument as for the ordinary fourfold, now in dimension five. More explicitly, each exponent vector, augmented by its section degree, lies in the group generated by the first six terms. Subtracting integer parts from generator coefficients in the cone gives finitely many possible lattice remainders, cleared by a common positive translate. Hence only $O(k^4)$ terms remain uncounted. Their degrees are $O(k)$ since ordinary point order is at most $5k$ by general hyperplane cuts, and the positive weights compare with ordinary order.

For any specified valuation choose a simultaneous basis for its order and this initial flag. For each fixed $k$ we realize the flag by separated positive integer weights, since terms above a sufficiently large Taylor degree cannot affect it. Scaling by these weights and removing the initial powers gives the monomial limit on the smooth chart. The displayed mean gives coefficient at most one on each axis after a uniform vanishing loss in the coefficient of $B_k$. Semicontinuity at the origin yields the assertion for the adapted basis, hence for every basis by maximality of the order sum. The assertion with $y,t$ in place of $x,u$ follows by exchanging the symplectic coordinate directions with a sign. In particular any valuation centred in $\Pi$ with such a point in its centre gives strictness since the added coordinate has positive order.

**The characteristic case.** The remaining possibility at $p$ is that the linear part on $\Pi$ is proportional to $z$, with nonzero coefficient since $Q\cap\Pi$ is a smooth quadric. Normalize that coefficient to one. The quadratic restriction to $z=t=u=0$ is a nondegenerate binary form, since the tangent section of a smooth quadric surface is a pair of distinct lines. A determinant-one change in the $e_2,e_3$ plane makes it $a xy$ with $a\ne0$. The torus weights $(1,1,2,4,4)$ degenerate the equation to $q=z+a xy$. If $a=\pm1$ the homogeneous model is $Q_0$ above, after the symplectic interchange when needed. The interpolation argument already proves strictness. Suppose $a\ne\pm1$.

For any tested prime order take simultaneous bases for that order and the torus weight flag, first using the displayed weights and refining by the torus characters. This is realized at each finite $k$ by a single nearby rational direction scaled to integral weights. All retained terms of $q$ have the same character. We get a basis of torus eigenvectors, since the torus acts on the entire section space. Write $B$ for its normalized divisor. It suffices to prove on the chart

$$
(3-o(1))B+\tfrac12(q=0)+\tfrac1{10}\big((t=0)+(u=0)\big)
\quad\text{is log canonical}.
$$

Indeed the family preserves $t=0,u=0$, and semicontinuity at $p$ then transfers the inequality to the original basis. At a centre contained in $\Pi$ both extra terms have positive order.

Test this model at an arbitrary prime order $v$ with centre meeting the chart. Write $A=A_M(v)$, $w_i=v(i)$ for the five coordinates, $r=w_t+w_u$ and $s=w_x+w_y$. We have $A\ge r+s+w_z$ by normal crossings. If $v(q)=\min(w_z,s)=m$, use the checked pair $(M_5,Q_0/8)$, with equation $z+xy$ in these coordinates. Since $v(Q_0)\ge m$, uniform convergence from above gives

$$
(3-o(1))v(B)+m/2
\le \tfrac45(A-m/8)+m/2
=A-(A-2m)/5\le A-r/5.
$$

**Cancellation and change of weights.** Otherwise $w_z=s$ and the residue of $z/(xy)$ is $-a$. Shift the three torus weights by

$$
\lambda=(-w_x,-w_y,h),\qquad
h=\epsilon-\min(w_t-w_x,w_u-w_y)
$$

for arbitrarily small positive rational $\epsilon$. The shifted weights of $x,y,z$ are zero. Those of $t,u$ are $\epsilon$ and $b+\epsilon$ in some order, with $b=|w_t-w_x-w_u+w_y|$. Put $r'=b+2\epsilon$. The shifted centre is on $\Pi$, with $x,y$ nonzero and $z=-a xy$.

Here is a precise way to use this shift, including its discrepancy cost. At a smooth general point of the divisor of $v$ take a parameter $\tau$. On this model times an independent three-torus with coordinates $g_j$, map to the chart by acting with torus elements $g_j\tau^{\lambda_j}$ on the original coordinates. For fractional powers take $\tau=\sigma^m$ clearing denominators and divide orders by $m$. This defines a dominant map $F$ regular at the generic point of $\sigma=0$ because all shifted coordinate weights are nonnegative. Each eigenfunction gains precisely its character paired with $\lambda$. For any boundary $D'$ log canonical near a general image point,

$$
\operatorname{ord}_{\sigma=0}(F^*D')/m
\ \le\ A-2s+r'-r .
$$

Indeed pull back the coordinate volume form and wedge with the three logarithmic differentials of $g_j\tau^{\lambda_j}$. The terms differentiating the torus action then drop out. The result is the original pulled-back volume form times the product of the coordinate scaling factors, wedged with $\bigwedge_j d\log g_j$. Its order in a logarithmic frame along $\sigma=0$, divided by $m$, is $A$ plus the sum of weight changes, exactly the right side.

To see why this order bounds the order of the pulled-back boundary from above, take a log resolution of the target. There, the volume form in a logarithmic frame along the total boundary and exceptional divisors has coefficient with orders the log discrepancies, at least the boundary pullback multiplicities. Lift the map at the generic point by properness. Pullbacks of logarithmic differentials have at most log poles along $\sigma=0$, so the order of the wedged form is at least the order of the pulled-back boundary.

At any image point with coordinates $x_0,y_0,z_0$ on $\Pi$, recenter by replacing $e_1$ by $e_1+x_0e_2+y_0e_3+z_0e_4$ and $e_2,e_3$ by $e_2+y_0 e_4,e_3-x_0 e_4$. This symplectic change keeps $t,u$ unchanged. The two linear coefficients of $q$ in the new contact coordinates are $(1+a)y_0$ and $(a-1)x_0$, both nonzero. Thus we can use the chart estimate with the extra quarter on whichever of $t,u$ has greater shifted weight.

The character of the normalized product defining $B$ is independent of the eigenbasis. The resulting change in the normalized order is

$$
-\tfrac12 s+\tfrac4{15}(r'-r)+o(1)(A+\epsilon).
$$

To see this, the earlier monomial flag refines by eigenvectors because the chart coordinates are eigenfunctions and the torus preserves the section space. Pair its five mean exponents with the weight changes, using $\Delta w_z=\Delta w_x+\Delta w_y$ and $\Delta w_t-\Delta w_u=\Delta w_x-\Delta w_y$. The error is uniform since all weight changes are bounded by a constant times $A+\epsilon$. The order of $q$ changes by $-s$. The discrepancy inequality with the noncharacteristic chart estimate now gives

$$
(3-o(1))v(B)+\tfrac12 v(q)
\le A+\tfrac15(r'-r)-\tfrac14(b+\epsilon)+o(1)(A+\epsilon).
$$

Let $\epsilon$ decrease to zero. The right side is at most $A-r/5+o(1)A$. This uniform error can be absorbed by a further vanishing loss on $B$, since $q$ is smooth and $A-v(q)/2-r/10\ge 2A/5$. Together with the case without cancellation this proves the claimed log canonicity. Taking adapted bases and limits gives strictness along $\Pi$ and completes the fivefold criterion.

**Covers.** In both dimensions $-(K_M+Q/2)=(n-2)H$. Thus the strict inequalities above give K-polystability of $(M,Q/2)$ by Zhuang, Corollary 4.14, with the trivial reductive group. Corollary 4.13(1) gives K-polystability upstairs since $K_X=\pi^*(K_M+Q/2)$ for the finite Galois double cover $\pi$.

To exclude nontrivial product actions, a local branch equation $x_1=w^2$ and the even and odd derivatives on base functions give $\pi_*T_X=T_M(-\log Q)\oplus T_M(-H)$. Indeed even fields downstairs must be tangent to the branch, and odd fields act on base functions as $w$ times a base field. There are no sections of $T_M(-H)$. The restricted Euler sequence and $H^0(-H)=H^1(-H)=0$ by ampleness and Kodaira vanishing show any such section is induced by a constant vector tangent to the affine cone of the embedding. Differentiation in that direction preserves the cone ideal, so Taylor expansion gives translations preserving the cone. They must preserve its unique singular vertex, forcing the vector to be zero.

It follows that every vector field on $X$ commutes with the involution. In characteristic zero any one-parameter torus on $X$ therefore centralizes the involution, since its intersection with the centralizer has full Lie algebra. It descends to $M$ preserving $Q$. Its action on $Q$ is trivial since $\delta(Q)>1$ implies uniform K-stability, which excludes nontrivial product actions by testing an action and its inverse. The infinitesimal generator on $M$ would then belong to $H^0(T_M(-2H))=0$, by multiplication into $H^0(T_M(-H))$. The action upstairs is consequently trivial, since the deck group is finite. K-polystability now gives K-stability.

**Notes** For the fivefold base we use the value $15/16$ from Liu–Wang v5, Theorem 4.1 and the computation on p. 18; Theorem 1.4 prints the reciprocal. The model pair in Theorem 5.6 is used only for the specified quadric $Q_0$. In the characteristic case the change of weights is applied to torus eigenbases, and the extra coordinate term is retained when returning to the original chart.

**References**

- [Question] [Xu–Zhuang, Problem 11, p. 4](https://arxiv.org/abs/2601.15576v2) — asks for all smooth Gushel–Mukai Fano varieties.
- [Result + Comparison] [Liu–Wang, Remark 2.3(2), §4.1, Theorems 4.1, 5.6 and 7.3](https://arxiv.org/abs/2405.10797v5) — The double cover, the fivefold base threshold, the model pair and K-polystability of the Grassmannian. Theorem 7.3 uses interpolation for general special members.
- [Method] [Abban–Zhuang, Lemma 3.1 and proof of Theorem 3.3, (3.5)–(3.6)](https://arxiv.org/abs/2003.13788v3) — Simultaneous adaptation and restriction of basis divisors followed by inversion of adjunction.
- [Blum–Jonsson, Corollary 3.6 and Theorems A–C, pp. 2–3, 15](https://arxiv.org/abs/1706.04548v2) — for uniform finite-level bounds, the divisorial formula and the smooth Fano criterion.
- [Zhuang, Theorems 1.5 and 2.5 and Corollaries 4.13(1), 4.14, pp. 2, 6, 19–20](https://arxiv.org/abs/2004.09413v3) — for containment in every optimal destabilizing centre of an unstable log Fano pair, the complex divisorial criterion, strictness with the trivial group and K-polystability under a crepant finite Galois cover.
- [Comparison] [Jihao Liu, liuxiv 2612.0051v1, Propositions 16.25, 17.29–17.30 and Corollary 19.28](https://jihaoliu.org/abs/2612.0051/) — The manuscript treats centres on and off the closed orbit for special fivefolds and states K-stability in both dimensions without a branch threshold hypothesis.
