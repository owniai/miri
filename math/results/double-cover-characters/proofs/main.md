# Proof `R-ZRZ7JMWE`

<!-- navigation -->
[Statement](../README.md) `R-ZRZ7JMWE` · [C-14J4IQVF](../../../constructions/fano-constructions-and-finite-level-tests.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-L2D9NJNE](../../affine-slice-flag-types/proofs/main.md) — Identify the closed orbit and recover parameter directions inside the affine quotient chart.
<!-- /inputs -->

**Argument** **Two factors.** Let $F\to\mathbb P^{11}$ be the double cover $w^2=\sum x_i^{12}$ and let $Z\subset\mathbb P^{19}$ be cut out by eight diagonal quadrics $Q_i$ whose coefficient matrix has every eight columns independent, for instance a Vandermonde matrix. On $Z$ at least nine coordinates are nonzero, so the Jacobian has full rank. Both factors are smooth of dimension eleven with $-K_F=6H$ and $-K_Z=4H_Z$ for the induced hyperplane classes.

The square map on $Z$ gives a Galois cover of a linear $\mathbb P^{11}$ ramified over twenty hyperplanes, each with boundary coefficient $1/2$. Raising the twelve base coordinates of $F$ to the twelfth power gives a Galois cover with coefficients $11/12$ on the twelve coordinate hyperplanes and $1/2$ on the extra sum hyperplane. The independent phases and the sign of $w$ act transitively on each general fibre. Both arrangements are in general position and log crepant by ramification. Their total weights are $10,23/2<12$ and the maximum weights are strictly below $10/12,23/24$ respectively. Fujita gives K-stability downstairs, Zhuang gives K-polystability upstairs and Liu–Xu–Zhuang gives KE metrics.

Connected automorphisms preserve the polarizations by $H^1(\mathcal O)=0$. The complete system of $H$ is the covering map. Infinitesimal invariance of the Fermat branch polynomial forces a scalar matrix by comparison of the mixed and pure powers, and the covering kernel is finite. On $Z$ automorphisms act on the defining space of quadrics. Its discriminant is the arrangement of twenty coefficient hyperplanes in general position. A connected group preserving it acts projectively trivially on this space. A general pair of quadrics has simple relative spectrum, so preservation up to a common scalar allows only diagonal signs modulo scalars. Both connected groups are trivial.

**Deformation.** Set $B=\mathbb P^1\times F$, $D=P+H$ with $P$ the first hyperplane class. In the bundle of lines of $\mathcal O_B^{20}\oplus\mathcal O_B(-D)$ let $\xi=\mathcal O(1)$, with coordinates $x_j$ in $\xi$ and $z$ in $\xi-D$. For $A=(A_i)\in H^0(B,2D)^8$ impose $Q_i(x)+z^2A_i=0$. Off $z=0$ these are the finite flat coordinate-square pullbacks of eight independent affine equations. At $z=0$ the family is relatively smooth by the Jacobian on $Z$. Thus it is a flat complete intersection of dimension $24$ over parameter space. The parameter derivatives are surjective off $z=0$, so the general fibre $X_A$ is smooth. It is connected by the Koszul resolution, since all direct images of $\mathcal O(-2i\xi)$ vanish for $1\le i\le8$. The canonical bundle formula gives $-K_{X_A}=5\xi+P+5H$, ample since $\xi$ is relatively very ample and globally generated.

On $Y=X_0$ the transverse singularity at the vertex section is the affine cone over $Z$. Blowing it up resolves it with discrepancy $19-16=3$. Thus $Y$ is normal Gorenstein klt. Scalar multiplication $z\mapsto s^{-1}z$ sends $X_A$ to $X_{s^2A}$.

**Central metric.** Use local weights $\phi_Z,\phi_P,\phi_F$ of positive metrics on the three polarizations whose curvature forms have Ricci multiples $4,2,6$. The complement of the vertex is the total space of $H_Z-D$ over $Z\times B$. In fibre coordinate $\zeta$ put $t=\log|\zeta|^2-\phi_Z+\phi_P+\phi_F$ and take the weight
$\Phi=5\phi_Z+\phi_P+5\phi_F+\varphi(t)$.
Choose $x=\varphi'$ increasing from zero to five by $x'=\Theta(x)=x(25-x^2)/(25(1+x))$. The curvature has horizontal coefficients $5-x,1+x,5+x$ and vertical coefficient $x'$. Relative to the product of the three base volumes and Euclidean fibre area its determinant is proportional to $p(x)x'/|\zeta|^2$, with $p=(1+x)(25-x^2)^{11}$. Since $(p\Theta)'=(1-x)p$, integration gives $\log(p(x)x')=t-\varphi(t)+C$. Substitution gives the anticanonical density of $\Phi$, up to a constant which is fixed by scaling.

The simple zeros of $\Theta$ with slopes $1,-1/3$ give a solution on the whole real line. Near the zero section integration of $dt=dx/\Theta$ makes $x$ analytic in $e^t$ with positive first derivative at zero. At the opposite end $\varphi(t)-5t$ tends to a finite constant. In the vertex frame subtract $5\log|\zeta|^2$ to get limit $6\phi_P+10\phi_F+C$, independent of $Z$. The bounded psh weight extends across the normal singularities. Its nonpluripolar product has full mass and neither measure charges the singular locus. This gives a weak KE metric and K-polystability of $Y$. K-semistability is open on the klt locus near zero. Scalar contraction therefore gives K-semistability throughout the family and places all its members in the moduli fibre of the central member. A smooth member cannot represent the singular closed orbit.

**Action on the slice.** A connected automorphism of $Y$ preserves $P,H,\xi$ and descends by the pullback of a very ample system on $B$. The only connected base action is $\mathrm{PGL}_2$, lifted via $\mathrm{SL}_2$. Over the base, the complete relative system of $\xi$ gives linear changes in $\mathcal O^{20}\oplus\mathcal O(-D)$ up to scalar. One off-diagonal block vanishes by preservation of the vertex and the other by $H^0(-D)=0$. The remaining constant block preserves $Z$ and is scalar in the identity component. This proves the claimed covering, with kernel generated by $(-1,-I)$.

The parameter map into the K-moduli stack is injective on tangent vectors at zero. In a trivial first-order deformation every vertex point would lift over the dual numbers. Substitution in the chart $z=1,x=0$ forces each first-order coefficient $A_i$ to vanish there, hence everywhere on $B$. The map lands in the reduced geometric fibre since its source is reduced and the good-moduli map is constant.

Lift it equivariantly to the affine slice by framing the principal bundle at zero and extending over infinitesimal neighbourhoods as in the slice proof. Here the acting cover is reductive and every parameter has scalar weight two, so each homogeneous formal coordinate is again polynomial. The weight-two projection is precisely the injective linear term and has an equivariant left inverse. Choose $A$ general so its three binary quadratic coefficients in $H^0(F,2H)^8$ are independent. Its stabilizer under $s^2\operatorname{Sym}^2$ is finite, as is the stabilizer of its slice image. This gives finite automorphism group on the smooth member.

**Character.** At $z=0$ only the normal direction moves under the scalar, with weight $-1$, hence the natural fibre weight of $-K_Y$ there is $-1$. In degree $k$ the $z^j$ summand has weight $j-k$. The quotient by the homogeneous quadrics in $x$ gives

$$
w_k=\sum_{j=0}^{5k}(j-k)(k+j+1)H_Z(5k-j)H_F(5k+j),
$$

where $H_Z(l),H_F(l)$ denote the Hilbert functions. Their series have denominator $(1-t)^{12}$ and numerators $(1+t)^8,1+t^6$ respectively by complete intersection and double cover. Write $C_Z=2^8/11!$, $C_F=2/11!$. In $H_Z(v-2)/C_Z$ and $H_F(v-3)/C_F$ the two leading terms are $v^{11}+55v^9$ and $v^{11}+440v^9$, with remaining degree at most seven. Indeed the polynomials are averages of $v\prod_{i=1}^5(v^2-i^2)$ translated by $4-\operatorname{Bin}(8,1/2)$ and by equiprobable $\pm3$. Their variances are two and nine.

Put $K=k+1/2$, $x=(j+1/2)/K$, $f=(x^2-1)(25-x^2)^{11}$ and $g=f((5-x)^{-2}+8(5+x)^{-2})$, extended polynomially. Dividing the sum by $C_ZC_F$ gives $K^{24}\sum f(x)+55K^{22}\sum g(x)+O(K^{21})$. Midpoint summation to $(5k+1)/K$ yields $K^{-1}\sum f=\int_0^5 f+O(K^{-4})$, since $f'(0)=0$ and $f$ vanishes to order eleven at five. For $g$ the error is $O(K^{-2})$. The first integral vanishes by $f=-(x(25-x^2)^{12})'/25$. For the second, put $J=\int_0^1(1-t^2)^9dt=\prod_{i=1}^9 2i/(2i+1)<3/10$. Substitution $x=5t$ and two beta recursions give

$$
5^{-21}\int_0^5 g(x)\,dx=\int_0^1(25t^2-1)(1-t^2)^9(9(1+t^2)-14t)\,dt
=9\frac{144J}{21\cdot23}-7\frac{14}{110}<0.
$$

This proves the stated sign and order.

**Notes** The group estimate requires an injection into actual deformation directions. The vertex lifting calculation provides it. The sign is a large-degree statement. The first midpoint boundary term has to vanish to identify that sign.

**References**

- [Fujita, Theorem 1.5 and Corollary 1.6](https://arxiv.org/abs/1709.08213v1) — K-stability test for hyperplane arrangements in general position.
- [Zhuang, Corollary 4.13(1)](https://arxiv.org/abs/2004.09413v3) — Transfer of K-polystability under a finite surjective log crepant Galois map, attributed there to Liu–Zhu, Theorem 1.2.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Equivalence of K-polystability and existence of a weak Kähler–Einstein metric.
- [Blum–Liu–Xu, Corollary 1.2 and Theorem 1.3](https://arxiv.org/abs/1907.02408v3) — Openness over a normal base and the good moduli space of K-semistable Fano varieties.
