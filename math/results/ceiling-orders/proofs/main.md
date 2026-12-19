# Proof `R-GWD7ICJ4`

<!-- navigation -->
[Statement](../README.md) `R-GWD7ICJ4` · [Q-YRJTCJTU](../../../public-questions/sauvaget-class-limit.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** The failure of the uniform Cauchy criterion concerns the ceiling convention with zero assigned to empty projectivizations. The integral examples concern rank, not convergence on a grid where the section bundles exist.

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** We compare two finite levels at the *same* angle. In turns, the domain is $t_i\ge0$, $\sum t_i<2g-2+n$. The required order at $x_i$ is at least $kt_i-k$, so the integral log order is $m_i=\lceil kt_i\rceil$. Sections belong to $L=\omega_{\log}^k(-\sum m_i x_i)$ of degree $N=k(2g-2+n)-\sum m_i$. Lemma 4.1 instead extends grid data by rounding down.

**Rank at integral orders.** Let $g\ge2$. Take $m_i=k$ away from the first mark $p$ and $m_1=k+k(2g-2)-N$. Then $V=N/k>0$ and

$$
 L=\omega_C^k(-a p),\qquad a=k(2g-2)-N.
$$

Fix a smooth hyperelliptic curve and vary $p$, with all other marks away from the branch points. At a general $p$ the first $a$ jets on $H^0(\omega_C^k)$ have maximal rank. Indeed the Wronskian of a basis is not identically zero: in a local frame choose a basis of germs with distinct vanishing orders, so its leading coefficient is a nonzero multiple of their Vandermonde determinant. Hence $h^0(L)=\max(0,N+1-g)$ by Riemann–Roch.

At a branch point $p$ put it over infinity in the model $y^2=f_{2g+1}(x)$. The differential $dx/y$ has divisor $(2g-2)p$, so $L\simeq\mathcal O_C(Np)$. The functions $1,x,\ldots,x^{\lfloor N/2\rfloor}$ are independent sections. Their number exceeds the general dimension for every $1\le N\le2g-2$. At $N=2g-2$ the general rank is already $g-1>0$. For $N\ge2g-1$, duality gives $H^1(L)=0$ on every smooth curve, so cohomology and base change give the asserted threshold.

**Rank after rounding.** Take $(g,n)=(1,2)$, $k=3j+1$, $j\ge1$, and $t=(1/3,5/3-1/k)$. The ceiling orders are $(j+1,5j+1)$. On $(E,0,p)$ the line bundle is $\mathcal O_E(2j[0]-2j[p])$. It has no section away from $2j$-torsion and one independent section at every nonzero $2j$-torsion point. Thus the threshold for the bundle construction cannot be uniform.

**Two levels at the same angle.** Still in genus one with two markings, take

$$
k=3j+1,\qquad t=\left(\frac13,\frac53-\frac1{2k}\right),\qquad j\ge1.
$$

The slack is $1/(2k)$, the first angle is below $1/2$ and the last is below $2$. Yet $m=(j+1,5j+2)$ and $N=-1$. There are no nonzero sections. Now take $l=6k$. Both $lt_i$ are integral and the remaining degree is $3$. Put $P=l(1-t_1)>0$, $Q=l(1-t_2)<0$, so $P+Q=3$.

At level $l$ the class is the incidence pushforward of $\xi^3$, where $\xi=c_1(\mathcal O(1))$ on lines and the smooth-curve rank is three. To check this interpretation of §3.3, take a general member of the degree-three system on an elliptic curve. It has three distinct zeros away from the marks. Labelling them gives the ordinary projective stratum of signature $(-P,-Q,1,1,1)$. All orders exceed $-l$, and a simple zero precludes a power. The canonical-cover area is $l$ times the downstairs area; the metric factor $l^l$ is constant. Costantini–Möller–Zachhuber identify the curvature power on closed tests with the Chern power of the incidence line. The third power changes sign on passing from $\mathcal O(-1)$ to $\mathcal O(1)$ on both the curvature and the Chern class sides. Forgetting the three labels preserves the tautological line and has generic degree $3!$, which cancels on both sides. Indeed for one forgotten marking $y$ and stabilization $c$, the new log dualizing sheaf is $c^*\omega_{\log,\mathrm{old}}(y)$ by the collision blowup formula. This line identity extends by normality since contracted bridges lie over codimension at least two. The inclusion of old log sections is fiberwise injective on retained components, and the projective image lies in this subbundle by closure. Impose the polar bounds by jets inside the full log bundle; no local freeness of a smaller polar direct image at the boundary is required.

Test on a fixed elliptic curve $E$ by varying the pair $(0,p)$ over $p\in E$. On $E\times E$ let $S,T$ be the constant section and the diagonal over the second factor. Blow up their intersection at $(0,0)$, with blowdown $b$ and exceptional rational tail $R$. This is the stable family. Its relative dualizing sheaf is $\mathcal O(R)$, so the required bundle on the family is

$$
\omega_{\mathrm{rel}}^l(Px_1+Qx_2)
=b^*\mathcal O(PS+QT)\big((l-3)R\big).
$$

Remove $(l-3)R$. The corrected bundle has degree three on the elliptic component and is trivial on the tail. It has no $H^1$, and a section is determined on the elliptic component. Hence its direct image $F$ is a rank-three subbundle of the ambient log differentials: multiplication back into the ambient bundle is injective on every fiber. This construction works on the open substack of smooth curves and these one-node curves, using the vertical rational side for $R$. Thus the incidence closure there is exactly the projective bundle of the corrected direct image, not just a limit along the test family.

The degree of $F$ is $PQ$. Indeed blowdown gives the direct image of $\mathcal O(PS+QT)$ on the product. Start at $Q=0$, with a constant bundle, and decrease $Q$ one step at a time. All fiber degrees stay positive. Each step subtracts a line of degree $P$, by restriction to $T$ since $T^2=0$ and $S\cdot T=1$. On $\mathbb P F$ the quotient of $p^*F$ by the tautological line has rank two. Its third Chern class vanishes, so $\xi^3+p^*c_1(F)\xi^2=0$ over the test curve. As $p_*\xi^2=1$, we obtain $p_*\xi^3=-c_1(F)$. The normalized pairing is therefore

$$
-PQ/l^2=(1-t_1)(t_2-1)=4/9-1/(3k)\longrightarrow 4/9.
$$

At level $k$ the empty pushforward is zero. A fixed linear functional on cohomology thus violates the uniform Cauchy criterion. No formula for the limiting class or comparison of limiting currents is needed.

**References**

- [Question + Comparison] [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — (1), p. 1; §1.2 and Claim 1.3, p. 3; Theorem 1.4, p. 4; §§3.1, 3.3, pp. 10, 13, and §4, p. 15: domain, order convention, incidence interpretation and the different floor extension in Lemma 4.1.
- [Result] [Costantini, Möller and Zachhuber, The area is a good enough metric](https://arxiv.org/abs/1910.14151v3) — Theorem 1.1, (1) and Theorem 1.4, pp. 2–4: finite-level curvature powers represent Chern powers for prescribed orders strictly above the pole threshold.
