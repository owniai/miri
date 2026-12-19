# Proof of flat area curvature converges to Weil–Petersson powers `R-VHGAOMWN`

<!-- navigation -->
[Statement](../README.md) `R-VHGAOMWN` · [T-KZVZAFY2](../../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** The uncut comparison requires finite area. At cusps, controlled cuts give strong convergence. For the larger class with the stated growth and one-sided curvature bounds, the sharp conditions concern weak convergence on smooth tests. At fixed order, equal logarithmic depths give a unique limit, whereas unequal depth ratios can change the boundary current. The volume is signed in the complex orientation.

<!-- inputs -->
**Inputs**

- [R-VHGAOMWN.D2](../supporting-results/I-D2/proofs/main.md) — Use analytic dependence of the hyperbolic pairing and convergence of base derivatives at cusps.
- [R-VHGAOMWN.K4](../supporting-results/I-K4/proofs/main.md) — Use boundary tightness, strong convergence for controlled cutoffs and the fixed-level mass comparison. Apply (9.7) with zero mesh divisor for the small-angle normalization.
- [R-RCRJEBTC.J0](../../stable-graph-classes/supporting-results/I-J0/proofs/main.md) — Compare the incidence classes before and after raising the zero log orders to bound the boundary defect, and evaluate the four-point total.
<!-- /inputs -->

**Argument** There are two orders of passage to the limit. In the simultaneous limit the concentration and boundary theorems give the same hyperbolic form for finite area and for controlled cutoffs on the full bundle. We first identify that form, including its scale. At fixed $k$ we instead resolve the contraction onto the locus of finite area. This locates the residual powers, separates the possible boundary mass and shows how a depth depending on the base changes the answer. The change detects precisely the tests not covered by integration by parts on the compactification. Sections 10–11 determine how much negative curvature can be allowed in the simultaneous limit. Section 12 gives a boundary formula at fixed order, including the cases where the limiting current is independent of the relative depths and an example where it is not.

### 1. The hyperbolic form and its normalization

Write $d\mu=\rho\,dx\,dy$ for hyperbolic area divided by $2\pi V$ and $\phi=\log(2\pi V\rho)$ off the marks. The construction in the smooth-family theorem gives the conformal metric, its uniqueness and its dependence on the parameters. Let $\vartheta$ be the curvature of the induced metric on the real divisor class $K_\pi+\sum_i(1-t_i)x_i$, with the marked powers removed in the local weight. The form that occurs in both limits is

$$
\Omega=\tfrac12\pi_*(\vartheta^2),
$$

defined by the change of weight in (6.1), also for cusps. We show directly, without assuming a cohomology class for the Weil–Petersson form, that

$$
4\pi^2\Omega=\omega_t\quad\text{on }B.
$$

**Peripheral classes.** Work on a marked local family. Normalize a developing map by a frame off the punctures. The frame equations along fixed paths give holonomies and first base derivatives real analytic in positive angles by the estimates preceding Lemma 6.1. At a positive angle the developing map has a limit in the disk along a lifted radius by finite length, fixed by peripheral holonomy since circles shrink. Send that point to zero. If the multiplier is $e^{2\pi\mathrm i\beta}$, $0\le\beta<1$, the developing function is $z^\beta h(z)$ with $h$ single-valued and holomorphic at zero: its growth is at most $O(|z|^{-\beta})$. The exponent $\beta+\operatorname{ord}_0 h$ is positive, and comparison of metric powers gives exactly $t_i$. In particular the holonomy is the identity for a positive integral turn. At a cusp the shrinking circles exclude hyperbolic holonomy. For elliptic holonomy one could center at its fixed point and again remove the singularity of $h$; for trivial holonomy a bounded developing function would extend directly, with value in the disk by the maximum principle. Both alternatives give finite radial length. Thus the class is nontrivial parabolic.

**Comparison on one open set.** First suppose $n>0$, $D>0$ and $0<t_i<1/2$. We compute the two pairings in the same lift. In the notation of Lemma 6.1, temporarily writing $X=\partial_s+\xi\partial_z$ for a lift and $H=(\phi_{a\bar b})$, take $X$ horizontal for the log-density Hessian off the marks:

$$
\xi=-\phi_{s\bar z}/(\pi V\rho),\qquad b=\partial_{\bar z}\xi .
$$

Then $f=X\phi+\partial_z\xi=0$ since $\partial_z(\rho\xi)=-\partial_s\rho$, and $A_b=\rho^{-1}\partial_z(\rho b)=0$ by $H(X,\partial_{\bar z})=0$. Near a mark $\xi=O(|z|)$ with bounded first spatial derivatives. Indeed center the developing map at the elliptic fixed point, which is smooth in the base here. Write it as $z^t h(z)$, $t=t_i$, with $h(0)\ne0$ and smooth parameter dependence by Cauchy's formula on a fixed circle. The physical density is

$$
e^\phi=4|z|^{2t-2}|th+zh'|^2/(1-|z|^{2t}|h|^2)^2 .
$$

Thus $\phi_{s\bar z}=O(|z|^{2t-1})$ with first spatial derivatives $O(|z|^{2t-2})$, giving the bounds. Apply (6.3) with $\xi$ cut to zero on disks of radius $\epsilon$ and unchanged outside radius $2\epsilon$, with cutoff derivative $O(1/\epsilon)$. The modified $f,b$ stay bounded, and the modified $H(X,\partial_{\bar z})$ has squared integral $O(\epsilon^{4t})$ there. Hence by polarization, writing $b_v$ for the coefficient of the lift of the $(1,0)$ part of a real vector $v$,

$$
4\pi^2\Omega(v,w)=2\int_C\operatorname{Im}(\overline{b_v} b_w)\,d\mathrm{area}_{\rm hyp} .
$$

This is exactly the relative cup pairing with invariant form $2\operatorname{tr}(UV)$. To see this, put $P=(E_{12}+E_{21})/2$ in matrix units, $Q=\tfrac12\operatorname{diag}(1,-1)$, $J_0=[Q,P]$. For a local oriented orthonormal coframe $e_1,e_2$ let $F$ be the developing frame in $\mathrm{PSL}_2(\mathbb R)$, based at $\mathrm i$ with the standard horizontal and vertical unit vectors. Then

$$
F^{-1}dF=P e_1+Q e_2+J_0\gamma=\mathcal A,\qquad
(d+\mathrm i\gamma\wedge)(e_1+\mathrm i e_2)=0 .
$$

The first two coefficients follow by evaluating the infinitesimal action at $\mathrm i$; the coframe equation is the first two components of $d\mathcal{A} + \mathcal{A}\wedge\mathcal{A}=0$. Identify the varying fibers infinitesimally by the real lift $X+\bar X$. Vary the coframes by the symmetric positive square root of the metric change, so the rotations between overlapping coframes are fixed. For this calculation on any compact set off the marks the lift may be cut off farther out on the ends. For $\zeta=e_1+\mathrm i e_2=e^{\phi/2}dz$, one gets $\dot\zeta=b_v\bar\zeta$: the real dilation is $\operatorname{Re}f=0$. Since $\mathrm i\gamma=(\phi_z dz-\phi_{\bar z}d\bar z)/2$, one has $(d+\mathrm i\gamma\wedge)(b_v\bar\zeta)=0$ by $A_{b_v}=0$. Thus $\dot\gamma=0$ by the differentiated coframe equation.

In the flat frame $\operatorname{Ad}_F\dot{\mathcal A}=d(\dot F F^{-1})$ represents the holonomy variation by differentiated equivariance. On a lifted sector near a mark $F$ stays in a compact set and this one-form is $O(|z|^{t-1})$ in Euclidean norm. Its primitive has a common limit along all radii since the circle integrals are $O(|z|^t)$. Subtracting that constant gives an equivariant local primitive $O(|z|^t)$: its equivariance defect is constant and tends to zero. Hence one may evaluate the relative pairing by the ordinary wedge integral; cutting off the primitive costs a Stokes term $O(\epsilon^{2t})$. Finally $P,Q$ are orthonormal for $2\operatorname{tr}$, so pairing $\dot e_1,\dot e_2$ by wedge product gives precisely the preceding integral.

**Length–twist scale.** In particular the Goldman pairing above is positive in the Weil–Petersson convention. Indeed $\partial_z(\rho b)=0$ and $b$ is bounded, so $\rho\bar b$ is a holomorphic quadratic differential off the marks with at most simple poles. The cutoff representatives converge to $b$ in pairing with every such quadratic differential by boundedness. Thus $b$ represents the given tangent and is its harmonic representative. In particular the Hermitian square in the convention $4\pi^2\Omega(v,\mathrm i v)=2A(v,v)$ is $A(v,v)=\int |b_v|^2 e^\phi\,dx\,dy$, dual to $\int |Q|^2 e^{-\phi}\,dx\,dy$ for the quadratic differential $Q\,dz^2$. The displayed area pairing is therefore a fixed positive multiple of the Weil–Petersson form in the length–twist convention of Anagnostou–Norbury (1). Since invariant pairings on $\mathfrak{sl}_2$ are proportional, this also gives the sign of the normalized Goldman pullback. To fix the scale, the mesh divisors vanish in this range, so (9.7) with test $1$ gives

$$
\int_B\frac{\Omega^D}{D!}=\int_{\overline B}\frac{1}{D!}
\left(\frac{\kappa_1-\sum_i t_i^2\psi_i}{2}\right)^D
=\int_B\frac1{D!}\left(\frac{\omega_t}{4\pi^2}\right)^D.
$$

Here $\kappa_1=\pi_*c_1(\omega_{\log})^2$ and $\psi_i=c_1(x_i^*\omega_\pi)$. The second equality is Anagnostou–Norbury, Corollary 1.2: substitute $L_i=2\pi\mathrm i t_i$ in their (3), whose exponent becomes $4\pi^2\delta$ for $\delta=(\kappa_1-\sum_i t_i^2\psi_i)/2$. All pair sums of angles are less than $2\pi$. This fixes the positive scalar since the volume is nonzero. If $D=0$ both two-forms are zero and the degree-zero statement is the fiber mass identity.

**Continuation through an identity.** Use the relative Goldman pairing on the image of relative in absolute cohomology with adjoint coefficients, taking circles around the markings as boundary. For a fixed-angle variation of the representation $\varrho$ let $u(\gamma)=\dot\varrho(\gamma)\varrho(\gamma)^{-1}$. A relative lift at a peripheral generator with matrix $P$ uses a primitive $X$ with $u(\gamma)=(1-\operatorname{Ad}P)X$. Pair one such lift with the other absolute cocycle by cup product and evaluation on the relative fundamental class. This is analytic in the matrices, cocycles and chosen primitives (use a fixed finite triangulation). Changing a primitive pairs an invariant vector with a peripheral coboundary and has no effect.

Near $t_i\in\mathbb Z_{>0}$ take a local $\mathrm{SL}_2$ lift of $P$. Its traceless part vanishes along the entire hyperplane, so

$$
J=\frac{P-\tfrac12(\operatorname{tr}P)\mathrm{Id}}{\sin(\pi t_i)}
$$

extends real analytically. The rotation trace gives $J^2=-\mathrm{Id}$, also on the hyperplane. The unique fixed point of $J$ in the upper half-plane varies analytically (solve its Möbius fixed-point equation). This point remains the developing center at the identity: the upper disk barrier preceding (6.2) bounds the distance left along a radius by $O(r^a)$ locally uniformly for $t_i\ge a>0$, so the center varies continuously. Choose an analytic isometry $A$ taking the reference center to this point. Then $A^{-1}PA$ is a rotation independent of base at fixed angles, so $\dot P P^{-1}=(1-\operatorname{Ad}P)\dot A A^{-1}$. Thus $X=\dot A A^{-1}$ works even at $P=\pm I$. This construction is independent at the different punctures. Hence the pulled-back pairing is real analytic throughout the connected positive angle domain, as is $\Omega$ by (6.1). The calibrated identity extends to that whole domain.

**Cusps and unmarked curves.** Approach zero angles keeping the positive ones fixed. The estimates at (6.2) give convergence in (6.1) and of the frame solutions and their first base derivatives off the markings. At a nonidentity parabolic limit $1-\operatorname{Ad}P$ still has rank two, as for the nearby nonidentity rotations. Solving on a fixed nonsingular minor gives continuous primitives. Use zero primitives at the fixed identities. This proves the equality at cusps without evaluating a flat metric with an order-$k$ pole. For $n=0$ add a marking of one turn. The hyperbolic metric is unchanged, and both pairings pull back under forgetting that marking: for holonomy the representation factors through the filled surface and the peripheral cocycles vanish. Pullback by this submersion is injective on forms. The harmonic calculation for the unmarked curve then applies without any disk cutoffs.

### 2. Simultaneous limits

For $m_i\ge1$, $m_i/k\to t_i$, the local convergence of the smooth-family theorem (Corollary 7.5) and tightness from the boundary theorem give coefficient convergence to $\Omega^d/d!$, in each fixed finite $L^p$ on relatively compact smooth-family charts and in $L^1$ after zero extension to stable charts. By Section 1 this proves (1.1). In degree zero the fiber mass in (6.4) is one. Indeed the continuous curvature products are computed on the ordinary locus, and on each fiber the class is the hyperplane class. In every degree we always extend the resulting pushforward by zero, not a power formed from a singular extension.

For the full-rank assertion let $\varnothing\ne J\subseteq\{i:t_i=0\}$ be the set of zero log orders; the other orders are positive, including possibly at further limiting cusps. Use the actual projective dimension $m$ and form $k\,dd^c\log I_k$ **before** passing to any limit. We recall the admissibility hypotheses of the boundary theorem. On the stable universal family $w_k\ge0$ is bounded independently of $k$, is $C^2$ off the sections in $J$ and tends to one in $C^2$ on compact subsets there, including in total-space charts at nodes. Use a fixed finite cover by relatively compact charts with product disks $z$ at these markings, $l=\log(r_0/|z|)\ge0$. For fixed $k$ the factor and its first two base derivatives at fixed $z$ have an integrable majorant for $dl\,d\theta$, locally uniform up to the stable boundary. There is no uniform bound on this integral. The separate condition (C1) is that, for unit base vectors $v$ at fixed $z$,

$$
 \frac{|\partial_v w_k|^2}{w_k}+|\partial_v\partial_{\bar v}w_k|
 \le C w_k+h_k(l),\qquad h_k\ge0,\qquad \int_0^\infty h_k(l)\,dl\le C,
$$

with uniform constants and possibly chart-dependent majorants. The quotient is zero at a zero of $w_k$; the second derivative is still included. The full-bundle limit (C2) of the boundary theorem under these hypotheses gives the same two coefficient limits $\Omega^d/d!$. In particular it gives convergence against every smooth complementary test, not just against closed forms. This application does not use an interchange of the two limits studied below.

For example, let $r_j^2=|z|^2 e^{u_j}$ near the section, with smooth $u_j$, and take $0<r_j^2\le1$ away from the section, identically one outside disjoint marked neighborhoods. For either of the factors

$$
 \frac{r_j^2}{r_j^2+e^{-2R_{j,k}}},\qquad (r_j^2)^{1/(2R_{j,k})}
$$

the logarithmic base derivatives through order two at fixed $z$ are bounded for $R_{j,k}\ge1$. The tails for fixed $k$ are bounded by constants at that level times $e^{-2l}$ and $e^{-l/R_{j,k}}$, respectively. Thus products with one such choice at each mark satisfy (C1) with $h_k=0$. One may even use $P_0(-\log r_j-R_{j,k})$ for a smooth $0\le P_0\le1$ equal to one below $-1$ and zero above $1$: Taylor's inequality gives $|P_0'|^2\le2\|P_0''\|_\infty P_0$, and the differentiated terms are supported in a band $|l-R_{j,k}|\le C$. All these choices permit $R_{j,k}\to\infty$ independently, however slowly or rapidly relative to $k$.

**Uniformity in the angles.** Fix either coefficient norm, using a fixed relatively compact interior chart and a fixed finite exponent for the local assertion. For $t^{[j]}\to t$ approximate $U_d(t^{[j]})$ within $1/j$ in this norm by the finite-area currents of strictly increasing orders $k_j$ with log orders $\max(1,\lceil k_j t_i^{[j]}\rceil)$. Their order ratios tend to $t$, so the sequential finite-area theorem gives continuity of $U_d$ in the chosen norm. Failure of uniform convergence for the rounded orders on a compact subset of $V>0$ would yield a sequence with angles converging there, contradicting the same theorem and continuity. For the literal ceilings and the indicated cutoffs with minimum depth tending to infinity, pass also to a subsequence with the same actual set $J$ of zeros. Any additional limiting cusps have positive orders along it. Apply the full-bundle assertion if $J\ne\varnothing$ and the unweighted finite-area assertion if $J=\varnothing$. This proves uniformity also in this case. The argument works for families satisfying the admissibility hypotheses on every such nonempty-$J$ subsequence and taking $w_k=1$ for the empty set. It gives no assertion at zero area.

### 3. The literal area at a cusp

In Sauvaget’s (5) we integrate on the projectivization specified by $p$ and the dimension, using the dual first Chern form: the area to the power $k$ is the proposed squared norm on the tautological line. The differential order bound in §1.2 is exactly $m_i-k$ for $m_i=\lceil kt_i\rceil$. With no cusps Section 2 gives the actual limit in Definition 1.1. From now on take these ceiling orders and suppose

$$
 J=\{i:t_i=0\},\quad b=|J|>0,\quad k\ge2,\quad N-b\ge2g+1 .
$$

The degree condition holds eventually, uniformly on compact angle sets of positive area. Write $E=E_k$, $P=\mathbb P E$ and $p_0=2/k$. At $j\in J$ write $q=(a_j+zh(z))(dz/z)^k$. The coefficient $a_j$ is intrinsic: changing uniformizer adds only a regular term to $dz/z$. Duality gives $H^1(C,L_k(-\sum_{j\in J}x_j))=0$ on every smooth fiber. Thus evaluation gives

$$
 0\longrightarrow E_+\longrightarrow E\xrightarrow{a}\mathcal O^b\longrightarrow0,
 \qquad Z=\mathbb P E_+\xrightarrow{i}P,\qquad p_+=p\circ i,\qquad m_+=m-b .
$$

Here $E_+$ raises the zero log orders to one, and $m_+$ is the projective fiber dimension of $Z$. Since $p_0\le1$,

$$
 \big|\,|u+v|^{p_0}-|u|^{p_0}\big|\le |v|^{p_0},\qquad
 \int_{\epsilon<|z|<r_0}|q|^{p_0}
 =2\pi |a_j|^{p_0}\log(r_0/\epsilon)+O_q(1).
$$

The remainder is integrable by $\int_0^{r_0}r^{p_0-1}\,dr<\infty$. Replacing $z$ by $\lambda z$ in the inner cutoff changes the finite part by $2\pi |a_j|^{p_0}\log|\lambda|$. At the other marks the radial exponent is at least $2m_i/k-1>-1$. Hence the finite-area lines are exactly $Z$. On the dense open complement the area is infinite, its logarithm is not locally integrable and the reciprocal is zero. No modification on a null set gives a Hermitian metric or even a singular metric with locally integrable log weight. The strict differential-order hypothesis before (1) of Costantini–Möller–Zachhuber excludes precisely the poles of order $k$ allowed here. Thus at cusps Sauvaget’s Definition 1.1 in v1 lacks the required area metric. This is not an inequality between two defined currents.

**Loss of mass already for $d=0$.** Dividing the area cut at common logarithmic depth $R$ by $2\pi R$ gives the limit $\sum_{j\in J}|a_j|^{p_0}$. Any scalar normalization independent of the section that gives a finite nonzero limit at one line outside $Z$ gives a constant multiple of this function on that fiber. Even if the scalar depends on the base, vertical curvature off $Z$ factors through

$$
 [a]:P\setminus Z\longrightarrow\mathbb P^{b-1}.
$$

Its ordinary vertical rank is at most $b-1<m$. The top fiber power extended by zero thus gives zero, not one; any degree-zero test of nonzero integral distinguishes them. Nor do partial coordinate hyperplanes repair this loss: locally smooth the continuous potentials on $\mathbb P^{b-1}$ and pull them back. The vertical $m$-th power is zero throughout $P\setminus Z$ by the continuous-product rule of the smooth-family theorem. If this product is retained off $Z$, recovery of the mass requires a prescription charging $Z$. Merely integrating the uncut $m$-th power on the smaller fibers of dimension $m_+$ cannot give that mass.

The dependence of singular curvature products on approximation has precedents in the examples of Andersson–Błocki–Wulcan. Andersson–Lärkäng treat Segre forms of certain singular Hermitian metrics by adding a smooth reference metric, with a part supported on the degeneracy set. Here the singularity occurs on the curve, the uncut area is infinite on an open set of lines and the $k$-th power of a flat area need not be a quadratic norm on the vector bundle. We compute the contribution on $Z$ directly.

### 4. Residual powers at fixed order

Fix the defining norms of Section 2. Let $c_j$ be positive smooth functions on $B$ and let the numbers $R_j$ tend independently to infinity, with $k$ fixed. Use one factor per cusp,

$$
 w_j=(r_j^2)^{1/(2R_j c_j)}\qquad\text{or}\qquad
 w_j=\frac{r_j^2}{r_j^2+e^{-2R_j}}\quad\text{with }c_j=1\text{ in the second case}.
$$

In an exponent, $c_j$ is pulled back from the base. Put

$$
 I_R(q)=\int_C\Big(\prod_{j\in J}w_j\Big)|q|^{p_0},\quad
 I_+(q_+)=\int_C|q_+|^{p_0},\quad
 \alpha_R=k\,dd^c\log I_R,\quad \alpha_+=k\,dd^c\log I_+,\quad
 \beta_j=k\,dd^c\log c_j .
$$

For $0\le h\le m_++D$, assume either $h\ge D$ or all the $c_j$ are constant. Then, as currents on the **whole** projective bundle over $B$,

$$
 \lim_{\min R_j\to\infty}\alpha_R^{b+h}
 =i_*\left(\sum_{u+|\ell|=h}\alpha_+^u\wedge p_+^*\Big(\prod_{j\in J}\beta_j^{\ell_j}\Big)\right). \tag{R1}
$$

Here $u$ and the entries of $\ell$ are nonnegative integers, and all products of forms are exterior products. Thus constant depths give $i_*\alpha_+^h$ without any choice of norm in the answer. The distinction from Section 3 is that we take powers before removing the cutoff.

#### A lower bound independent of the depths

Over a relatively compact base chart a common smooth base shift makes $\alpha_R$ semipositive for all sufficiently large depths. We give the details because the $c_j$ need not satisfy a bound uniform in $k$. Use a lift $X_0=\partial_s+\xi\partial_z$ of a base disk tangent with $\xi=0$ in smaller product disks about the markings. On an ordinary line use a local holomorphic lift of the differential, write $q=q(s,z)(dz)^k$ in an unmarked frame, and put

$$
 F=k^{-1}X_0\log q(s,z)+\partial_z\xi,\qquad
 w=\prod_j w_j,\qquad d\nu=w|q|^{p_0}/I_R .
$$

The differentiation in Lemma 6.2 gives, in coefficient notation,

$$
 (\log I_R)_{s\bar s}=\operatorname{Var}_\nu(F+X_0\log w)
 +\int_C\left((\partial\bar\partial\log w)(X_0,\bar X_0)-|\partial_{\bar z}\xi|^2\right)d\nu .
$$

Indeed, the divergence in $\bar X_0 F$ integrates against the cut density to $-\int (\bar X_0\xi)\partial_z\log w\,d\nu$, changing $\bar X_0 X_0\log w$ to the indicated Levi form. There is no flux at the marks. On an ordinary line $F$ stays bounded near each mark, and the fixed-depth factors damp the logarithmic measure exponentially, also after two base differentiations up to polynomial factors in $l$. At a moving simple zero the mixed derivative has the integrable singularity $O_q(|z-Y|^{p_0-2})$ of (6.4). The same calculation works for tangents with any vertical variation of the line; its potentially negative terms involve only the base tangent.

For the rational factor the logarithmic base derivatives in the product disk are bounded as in Section 2. For a power factor,

$$
 \log w_j=-l/(R_j c_j)+O_k(1/R_j),\qquad l=\log(r_0/|z|),
$$

where the remainder has the same bound through two base derivatives at fixed $z$. For a unit tangent the Levi form is bounded below by $-C_k(1+l/R_j)$. To bound the expectation, let $M(l)$ be the circular mean of $|a_j+zh|^{p_0}$. It is nonincreasing in $l$ by subharmonicity. For $\lambda=R_j c_j$,

$$
 \int_0^\infty lM(l)e^{-l/\lambda}\,dl
 \le\lambda\int_0^\infty M(l)e^{-l/\lambda}\,dl .
$$

Indeed the product of the differences of $l$ and of $M(l)$ at two points is nonpositive; integrate it against two independent exponential probabilities of mean $\lambda$. The actual weight on this disk is comparable to $e^{-l/\lambda}$ up to a bounded factor and a constant from the other disks. Hence the conditional expectation of $l/R_j$ is bounded on the chart, without a lower bound on $|a_j|$. On the complement all differentiated terms of the factors are bounded. This gives the required shift. At finite depths the weights extend continuously across the nonordinary locus by domination, and positivity after the shift extends by removability. We use the continuous-potential products established before (6.4); they agree with ordinary integration and give no mass to proper analytic subsets.

#### Rescaling on the source

On a small chart $U$ split $E=E_+\oplus\mathcal O^b$ holomorphically using a right inverse $s$ to evaluation. Work in local holomorphic frames of both summands. Define a projective automorphism and a homogeneous area function in these coordinates by

$$
 F_R[q_+,a]=\left[q_++s\big(((2\pi R_j)^{-k/2}a_j)_j\big)\right],
 \qquad I_*(q_+,a)=I_+(q_+)+\sum_j c_j|a_j|^{p_0}.
$$

The rescaling uses only numbers, not the functions $c_j$. On $I_*=1$ the area $I_R$ of the displayed vector tends uniformly to $I_*$ over smaller charts. To verify this, first multiply each rational factor by $1+e^{-2R_j}$. The resulting factor is one off its disk and at most one everywhere. These base-independent scalars tend to one and do not change curvature. This avoids a relative error on one disk from all the other rational factors, which need not decay at the rate of that disk.

On the normalized set all vector coordinates are bounded, by continuity, positivity on nonzero vectors and homogeneity of $I_*$. In logarithmic polar coordinates the constant coefficient on the $j$-th disk contributes

$$
 (2\pi R_j)^{-1}|a_j|^{p_0}\int w_j\,dl\,d\theta
 =\big(c_j+O_k(R_j^{-1})\big)|a_j|^{p_0} .
$$

For a power this follows by integrating the exponential above; for a rational factor bound $r_j^2$ between two constant multiples of $|z|^2$, obtaining $2\pi R_j+O(1)$ for the integral. The nonconstant part of each rescaled lift after removing its value at that mark vanishes to first order in $z$. By the inequality of Section 3 all such parts cost $O_k(\sum_i R_i^{-1})$ in area. It remains to separate the constant and the kernel section. For $l\le\sqrt{R_j}$ the constant costs $O_k(R_j^{-1/2})$ and the weight tends uniformly to one. For $l>\sqrt{R_j}$ the kernel section has area $O_k(e^{-p_0\sqrt{R_j}})$ since its log coefficient vanishes at the mark. Applying the same inequality to each of these replacements proves the assertion on the disks. Elsewhere the lifts tend to zero in finite area uniformly, using the fixed positive orders at the other marks. This proves locally uniform convergence of the potentials of $F_R^*\alpha_R$ to those of

$$
 \alpha_*=k\,dd^c\log I_* .
$$

The common base shift is unchanged by $F_R$. In particular all fixed powers converge on the source. This is not uniform convergence of the weights on the original target.

#### The limiting graph

Let $W=\{q_+=0\}$ in the source and let $\mathcal G_R\subset P\times_U P$ be the graph of $F_R$, source first. In the adapted trivialization these graphs are products of $U$ with graphs of linear projective automorphisms. Each mixed hyperplane intersection of total degree $m$ on a fiber graph is one. Thus the positive closed graph currents have locally bounded mass, and along any sequence of depths tending to infinity we can pass to a weakly convergent subsequence. Away from $W$ in the first factor the graphs converge smoothly with multiplicity one to the graph of $[q_+,a]\mapsto i[q_+]$. Its closure is the smooth bundle

$$
 \mathcal G=\mathbb P_Z\big(\mathcal O_Z(-1)\oplus\mathcal O_Z^b\big):
$$

the source line lies in the sum of the chosen kernel line and the leading coefficient space. Its part above $W$ is a divisor of zero integration mass. By restriction off $W$ and exhaustion, the graph limit is consequently $[\mathcal G]+S$ with $S$ positive, closed and supported on $W\times_U P$.

Write $\pi_1,\pi_2$ for the projections and $j'=b+h$. We have

$$
 \alpha_R^{j'}=(\pi_2)_*\left([\mathcal G_R]\wedge\pi_1^*\big((F_R^*\alpha_R)^{j'}\big)\right).
$$

The product here is formed recursively starting with the graph current, equivalently by restricting potentials to the graph. It converges along the chosen subsequence. In fact, after adding the common shift locally, suppose $Q_R\to Q$ are positive closed currents with locally bounded masses and $u_R\to u$ are locally uniformly convergent continuous plurisubharmonic potentials. Then $u_R Q_R\to uQ$: use the mass bound for the uniform error and smooth approximation of the fixed continuous multiplier. Applying $dd^c$ gives the next convergence; positivity follows by smoothing the potentials, and moving derivatives to a larger cutoff bounds the next local masses. Iterate and expand to remove the smooth shift. The projection is proper over compact subsets of the chart.

The part $S$ cannot be discarded merely because its support is analytic. It is the pushforward of a positive closed current on $W\times_U P$. Indeed each holomorphic normal coordinate and its conjugate annihilate $S$ since it has order zero. Closedness shows that their differentials also annihilate it by exterior multiplication. Thus it acts only on restrictions of tests; local extension by a projection and a cutoff gives positivity, and closedness descends as well. Multiplication by continuous potentials and $dd^c$ commute with this pushforward. On $W$ the restricted potential is

$$
 k\log\sum_j c_j|a_j|^{p_0},
$$

coming from $U\times\mathbb P^{b-1}$, or just $\mathbb P^{b-1}$ for constant $c_j$. Smooth locally on that smaller space alone and pull back. After removal of the shift the smooth powers vanish by dimension for $j'>D+b-1$, or for $j'>b-1$ in the constant case. The recursive convergence just proved gives the same vanishing against $S$. This is why (R1) has a restriction on $h$ for variable depths. For instance for $b=1$ the curvature off $Z$ can tend to $p^*\beta_1$ in degree one: there the potentials after subtraction of $k\log(2\pi R_1)$ tend locally uniformly to $k\log c_1+\log|a_1|^2$.

#### Fiber integration on the main graph

Only $[\mathcal G]$ contributes in the asserted range. On this smooth graph we may omit the divisor at infinity, the nonordinary locus of $q_+$ and the coordinate hyperplanes, by the continuous-product rule. In the affine chart over a representative $q_+$ of a kernel line the potential is

$$
 k\log\left(I_+(q_+)+\sum_j c_j|a_j|^{2/k}\right).
$$

Substitute $a_j=y_j^k$. At any ordinary point of $Z$ choose the representative of the kernel line and rescale each $y_j$ by a holomorphic unit so that the logarithms of $I_+$ and of the effective coefficients of $|y_j|^2$ have zero first derivative there. This leaves their log Hessians unchanged. The horizontal and vertical blocks now separate. With

$$
 x_0=\frac{I_+}{I_++\sum_j c_j|y_j|^2},\qquad
 x_j=\frac{c_j|y_j|^2}{I_++\sum_i c_i|y_i|^2},
$$

the horizontal block is $x_0\alpha_++\sum_j x_j p_+^*\beta_j$. The vertical block is $k$ times Fubini–Study in the coordinates $\sqrt{c_j/I_+}\,y_j$. Its top power contributes $k^b$, canceled by the degree $k^b$ of the substitution. In $v_j=c_j|y_j|^2/I_+$ the angularly integrated Fubini–Study probability has density $b!(1+\sum v_j)^{-b-1}\prod dv_j$. The change $x_j=v_j/(1+\sum v_i)$ gives constant density $b!$ on the simplex. Repeated beta integration therefore gives moment $b!u!\prod_j\ell_j!/(b+h)!$ for $x_0^u x^\ell$, $u+|\ell|=h$. The final coefficient is

$$
 \binom{b+h}{b}\frac{h!}{u!\prod_j\ell_j!}
 \frac{b!u!\prod_j\ell_j!}{(b+h)!}=1 .
$$

This proves (R1). All subsequential graph limits give the same result after the product and projection, regardless of the relative rates; the formula is independent of the splitting and glues on $B$.

#### Fixed-level pushforwards

Put

$$
 T^R_{k,d}=(-k^2)^{-d}p_*\alpha_R^{m+d},\qquad
 T^+_{k,d}=(-k^2)^{-d}(p_+)_*\alpha_+^{m_++d},\qquad
 \gamma_j=-k^{-1}dd^c\log c_j .
$$

For $m_+\ge D$, automatic for all sufficiently large $k$, take $h=m_++d$ in (R1). Terms with $u<m_+$ have insufficient vertical degree and $(-k^2)^{-1}\beta_j=\gamma_j$. Hence locally in currents on $B$,

$$
 \lim_{\min R_j\to\infty}T^R_{k,d}
 =\sum_{|\ell|\le d}T^+_{k,d-|\ell|}\wedge\prod_j\gamma_j^{\ell_j}. \tag{R2}
$$

For constant $c_j$ no additional dimension hypothesis is needed. In particular, for the rational smoothing, or the constant power depths, we have on each split chart the exact identity

$$
 p_*\alpha_*^{m+d}=(p_+)_*\alpha_+^{m_++d} .
$$

Indeed $p\circ F_R=p$ and all the rescaled powers converge with the continuous potentials. Thus the original power degree on $P$ gives the pushforward of $i_*\alpha_+^{m_++d}$ over the smooth locus. This prescription has finite variation after projection and extension by zero for all sufficiently large $k$, and converges in coefficient $L^1$ to $U_d(t)$ by (1.1). It does not prescribe the boundary part of a limit taken after zero extension.

### 5. The boundary defect and its sharp order

Set $c_j=1$ in Section 4; arbitrary positive constants can be absorbed into the power depths. Extend $T^R_{k,d}$ and $T^+_{k,d}$ by zero to $X$. At each sufficiently large fixed $k$ the former have weakly precompact tails as $\min R_j\to\infty$. Every cluster current $T$ satisfies

$$
 \operatorname{supp}(T-T^+_{k,d})\subset X\setminus B,\qquad
 \|T-T^+_{k,d}\|_{\mathrm{TV}}\le C/k . \tag{R3}
$$

We use coefficient variation on a finite cover by relatively compact orbifold charts, equivalently the mass norm of a fixed Kähler metric. For $D=0$ this follows from fiber mass one. Assume $D>0$.

#### Shifted masses at a fixed level

Take the Kähler form $H$ on $X$ and the exhaustion $\tau\ge1$ in (9.1) of the boundary theorem. Near the boundary, with $l_e=-\log|s_e|^2$ for the nodal parameters, $\tau=\sum_e\log l_e+O(1)$. For small $c_*>0$ put $\Lambda=H-c_*dd^c\tau$ on $B$. We use $H\le C\Lambda$, $|\partial\tau|_\Lambda+|dd^c\tau|_\Lambda\le C$ and the integrability of $\Lambda^D$. Pullbacks of base forms are implicit. With the same bounded shift $c=C_0 k/(m_++1)$ for both bundles, define for projective dimension $m'$ and curvature $\alpha$ on the bundle in question

$$
 A=\alpha/k+c\Lambda,\qquad M_j=k^{m'-j}p_* A^{m'+j},\qquad
 B_j=\int_B M_j\Lambda^{D-j},\qquad 0\le j\le D .
$$

Both $A_R$ and $A_+$ are positive for $C_0$ sufficiently large, uniformly in the constant depths $R_j\ge1$. This is the shift of the boundary theorem: on the marked disks at fixed $z$ the logarithmic base derivatives of both types of factors are bounded independently of $k,R$; on the transition annuli use the thick-part lifts, and the factors are constant on the collars.

For either order vector let $\mathsf S_l$ denote the pushforward of $\xi^{m'+l}$ on the reduced closure of its lines in $\mathbb P\mathcal H_k$ over $X$, where $\mathcal H_k=\pi_*\omega_{\log}^k$ on the stable family and $\xi=c_1(\mathcal O(1))$. The exact formula needed is

$$
 B_j=\sum_{l=0}^j\binom{m'+j}{j-l}(c/k)^{j-l}
       \int_X k^{-2l}\mathsf S_l H^{D-l}. \tag{R4}
$$

To see this, use the fixed-level shifted total mass comparison in the boundary theorem on a common smooth projective modification $Y\to X$ extending both bundles as subbundles of the pulled-back $\mathcal H_k$. Write $\overline P\to Y$ for the corresponding compact projectivization and $F_0=k^{-1}dd^c\log\|q\|^2$ for the smooth comparison curvature divided by $k$ from the ambient norm of Lemma 9.1. The comparison identifies $B_j$ with $k^{m'-j}\int_{\overline P}(F_0+cH)^{m'+j}H^{D-j}$. In particular the hypothesis on growth is only at fixed $k,R$: the thick-part disks give the lower bound for the area relative to $\|q\|^{2/k}$, and the supremum in log frames gives the upper bound by a constant at that level times $1+\sum_e l_e+\sum_j R_j$. Indeed each constant power or rational cut has logarithmic mass $O(1+R_j)$ in its disk. On the raised bundle positive log orders suffice. Hence the potential differences for $A+x\Lambda+yH$ and $F_0+(c+x+y)H$ are $O_{k,R,x}(1+\tau)$ for $x,y>0$. The two-sided comparison of (9.5) applies before taking polynomial coefficients: the interior $x\Lambda$ and the smooth base summand on the other side absorb small boundary curvature perturbations. At fixed parameters send the perturbation to zero, then compare coefficients of $x^{D-j}y^0$ in the integrated top powers. All coefficients are finite by positivity and evaluation at $x=y=1$.

The compact projective bundle maps properly and birationally to the incidence closure, being an isomorphism over $B$. Since $[F_0]=\xi/k$ with $\xi$ pulled back, the projection formula gives (R4): the term with $m'+l$ hyperplane factors has scalar $k^{m'-j}k^{-(m'+l)}c^{j-l}=k^{-2l}(c/k)^{j-l}$ besides the binomial coefficient.

Use superscripts $0,+$ for the original and raised order vectors and put

$$
 a_{jl}(s)=\binom{s+j}{j-l}(c/k)^{j-l},\qquad
 \sigma_l^\bullet=\int_X k^{-2l}\mathsf S_l^\bullet H^{D-l},\qquad \bullet\in\{0,+\} .
$$

The admissible-grid estimate for incidence classes permits zero log orders and requires $k\ge2$ and residual degree at least $\max(0,2g-1)$. Both our vectors qualify, and both differ from $kt$ by at most $n$ in $\ell^1$. Thus their normalized classes are within $O(1/k)$ of the same signed class at $t$. In particular

$$
 \sigma_l^0,\ \sigma_l^+=O(1),\qquad \sigma_l^0-\sigma_l^+=O(1/k).
$$

These estimates are uniform on compact angle sets of positive area: for boundedness the common class there can also be compared with the finitely many roundings at a single sufficiently large level. We use the grid estimate only for algebraic classes, not for variation of currents. The coefficients $a_{jl}(m),a_{jl}(m_+)$ are bounded since $m=O(k)$ and $c$ is bounded. By (R4) all $B_j^R,B_j^+$ are bounded independently of the depths.

#### The exact missing mass

On $B$ expand

$$
 M_j^R=\sum_{l=0}^j a_{jl}(m)(-1)^l T^R_{k,l}\wedge\Lambda^{j-l}.
$$

By (R2) this converges locally weakly to $\widehat M_j$ given by replacing $T^R_{k,l}$ by $T^+_{k,l}$ **with the same $m$**. On the raised bundle the corresponding expansion of $M_j^+$ has $m_+$ instead. Each $T^+_{k,l}\Lambda^{D-l}$ has uniformly bounded variation: expanding $\alpha_+/k=A_+-c\Lambda$ bounds it by a sum of the positive $M_u^+\Lambda^{D-u}$ with absolute coefficients $\binom{m_++l}{l-u}(c/k)^{l-u}$. Integrating the raised expansion and comparing with (R4), the matrix $a_{jl}(m_+)$ is unit lower triangular, so

$$
 (-1)^l\int_B T^+_{k,l}\Lambda^{D-l}=\sigma_l^+ .
$$

Let $\mu_j$ be any weak cluster measure on $X$ of the zero extensions of $M_j^R\Lambda^{D-j}$. Such measures exist by positivity and bounded mass. Since $X$ is compact and the interior limit is known, we obtain the exact difference

$$
 0\le\mu_j(X\setminus B)
 =B_j^R-\int_B\widehat M_j\Lambda^{D-j}
 =\sum_{l=0}^j a_{jl}(m)(\sigma_l^0-\sigma_l^+)=O(1/k).
$$

In particular subtracting $B_j^+$ instead would use the wrong fiber dimension in the second term.

For $j\le d$ the positive $M_j^R\Lambda^{d-j}$ have trace against $H^{D-d}$ at most $C M_j^R\Lambda^{D-j}$. These traces control all absolute coefficients. Take a common subsequence of their zero extensions and of the trace bounds; the inequalities persist on the boundary in the limit. Now

$$
 T^R_{k,d}=(-1)^d\sum_{j=0}^d\binom{m+d}{d-j}(-c/k)^{d-j}M_j^R\Lambda^{d-j}
$$

has bounded coefficients in this expansion. This proves precompactness, and the bound on each $\mu_j(X\setminus B)$ gives the asserted defect bound along any convergent subsequence. The interior equality is (R2). No boundary-supported current has been multiplied by $\Lambda$ on $X$.

For every fixed smooth test $\eta$ this proves

$$
 \limsup_{\min R_j\to\infty}\left|\langle T^R_{k,d}-T^+_{k,d},\eta\rangle\right|
 \le C\|\eta\|_\infty/k .
$$

In particular either inner upper or lower limit on a real test, followed by $k\to\infty$, gives $\int_B U_d(t)\wedge\eta$. We do not assert a unique cluster current at fixed $k$ on $X$, an estimate of this order for the upper limit of the variation norms before clustering, or an $L^1$ rate in the simultaneous limit.

**Sharpness.** Take the five-pointed sphere with $t=(0,6/5,1/10,1/10,1/10)$ and ceiling orders. The five-point calculation of the boundary theorem gives, for every finite rational cutoff and $a=\lceil6k/5\rceil-k$,

$$
 \langle T^R_{k,1}-T^+_{k,1},H\rangle
 \le -\frac{a}{k^2}\int_{\Delta_{12}}H .
$$

Here the vanishing to order at least $a$ of the leading coefficient along the tail with marks $1,2$ comes from the successive negative degrees $-a,-a+1,\ldots,-1$ on that tail. The inequality for the **difference** persists in every cluster. Since $\int_{\Delta_{12}}H>0$ and $a/k\to1/5$, the defect can be of order $1/k$. Thus at a fixed level removal and zero extension need not commute.

### 6. Depths varying over the base

In the power factors of Section 4 let $c_j=\exp(k f_j)$ with real $f_j\in C_c^\infty(B)$, so that $\gamma_j=-dd^c f_j$. Compare with the same depths and $c_j=1$. At fixed $k$ the difference of the two cut pushforwards is supported on a fixed compact subset of $B$ for every $R$. By inserting a single base cutoff equal to one there, (R2) determines its global weak limit on $X$. For the common unperturbed part use (R3). Taking any weak cluster as $\min R_j\to\infty$ at each sufficiently large $k$, and then taking $k\to\infty$, gives on every smooth complementary test the zero extension of

$$
 [z^d]\;\exp\left(z\,\frac{\omega_t}{4\pi^2}\right)
             \prod_{j\in J}(1-z\gamma_j)^{-1},\qquad 0\le d\le D . \tag{R5}
$$

Indeed the coefficient is $\sum_{|\ell|\le d}U_{d-|\ell|}(t)\wedge\prod_j\gamma_j^{\ell_j}$ by (1.1) and (R2). The geometric factors have no factorials. The same result holds with inner upper and lower limits of the pairings on real tests. This is a formula in forms, not just in cohomology.

More generally suppose the smooth $c_{j,k}>0$ equal constants $C_{j,k}>0$ off a **common** compact set $K_0\subset B$ and $k^{-1}dd^c\log c_{j,k}$ converge uniformly on $K_0$, hence globally. Replace $R_j$ by $R_j C_{j,k}$ and $c_{j,k}$ by $c_{j,k}/C_{j,k}$ before comparison. This leaves each factor unchanged and matches the constant comparison near the boundary, with the new depths still tending to infinity for fixed $k$. Formula (R5) holds with $\gamma_j$ the negative uniform limits: the remaining products in (R2) converge by coefficient $L^1$ convergence in (1.1) and uniform convergence of the multipliers.

Agreement with $U_d(t)$ in **all** degrees on all smooth tests is equivalent to

$$
 \sum_{j\in J}\gamma_j^a=0\qquad(1\le a\le\min(b,D)).
$$

Indeed in the commutative ring of even forms truncated modulo $z^{D+1}$ the exponential is a unit. The denominator $\prod_j(1-z\gamma_j)$ has degree at most $b$, and Newton's identities identify the stated vanishing with its equality to one in that ring. For a single cusp and $D>0$ this requires $dd^c f_1=0$ in the exponential example. Already in degree one the change is $-\sum_j dd^c f_j$. With one nonconstant real bump $f$ supported in a chart and $\eta=fH^{D-1}$ it pairs to

$$
 -\int_B f\,dd^c f\wedge H^{D-1}
 =\frac{\mathrm i}{2\pi}\int_B\partial f\wedge\bar\partial f\wedge H^{D-1}>0 .
$$

In contrast, every change in (R5) pairs to zero with closed tests. Each nonconstant term contains a compactly supported exact factor, the other factors being closed on $B$ by (6.1) and construction. For continuous limiting Hessians apply Stokes first with the smooth compactly supported Hessians of $-k^{-1}\log(c_{j,k}/C_{j,k})$ and then use uniform convergence. This assertion concerns the iterated limit, not the boundary defect at fixed $k$.

### 7. Which tests are independent of the cutoff?

Retain the ceiling orders with $b\ge1$ and fix $0\le d\le D$. Only the $(D-d,D-d)$ part $\eta$ of a smooth complex complementary test on $X$ contributes. We now allow the constants controlling base variation to depend on the level.

Take scalar factors $0<w_k\le1$ off the cusp sections, increasing to one and converging smoothly to one on compact sets there, including in total-space charts at nodes. At each sufficiently large $k$ require the following fixed-level bounds. The area $I_k=\int_C w_k|q|^{2/k}$ is finite and positive on nonzero vectors and defines a continuous weight on $P$. On the modification and compact projective bundle of Section 5, with the same comparison norm, put

$$
 A_0=dd^c\log I_k,\qquad F_0=k^{-1}dd^c\log\|q\|^2,\qquad
 a=\log I_k-k^{-1}\log\|q\|^2 .
$$

Require that for some $C_k>0$ on $P$,

$$
 A=A_0+C_k\Lambda\ge0,\qquad |a|\le C_k(1+\tau),
$$

and that the continuous-potential powers agree with integration on the ordinary stratum. This last property follows from the product rule before (6.4) when the weight is smooth there. We impose no uniformity in $C_k$ and no convergence assumption on the integrals of the powers.

The rational factors with increasing constant depths tending to infinity qualify. So do the power factors with $c_{j,k}$ smooth positive on $X$ and effective depths $R_{j,k}c_{j,k}$ increasing to infinity, provided the indicated off-section smooth convergence holds. Indeed for fixed $k$ these functions and their reciprocals have finite bounds through two base derivatives on the compact charts. The conditional expectation argument of Section 4 applies up to the boundary with these fixed constants and the lifts of (9.1); the marked factors are one on the collars. The thick-part lower bound and the log-frame upper bound of Section 5 still apply, since the added logarithmic mass in each marked disk is bounded at this level. This gives both bounds. Ordinary-locus differentiation and continuity follow as in Section 4. When $D=0$ the base bounds are just compact-fiber bounds, and one can take $\tau=1$.

**Test criterion.** The following three assertions are equivalent:

1. $dd^c\eta=0$.
2. Every sequence in this class satisfies $\langle T^w_{k,d},\eta\rangle\to\int_B U_d(t)\wedge\eta$.
3. Any two sequences in this class for which the scalar pairings converge give equal limits.

For the implication from the third assertion to the first it suffices to compare power cutoffs with the effective depth varied at only one cusp. When the first assertion holds, at each sufficiently large level we have the stronger identity

$$
 \langle T^w_{k,d},\eta\rangle
 =(-1)^d k^{-2d}\int_{\overline P}(kF_0)^{m+d}\wedge p^*\eta . \tag{T}
$$

Here $p$ on $\overline P$ denotes the composite projection to $X$. This is an integral of forms even if $\eta$ has no de Rham class.

#### Proof of the fixed-level identity

Increase $C_k$ so that $F=F_0+C_k H$ is semipositive on $\overline P$, using the comparison norm of Lemma 9.1. We first prove finite mass for all mixed top products of $A,F,\Lambda,H$ on $P$. Set

$$
 W=A+F+\Lambda+H,\qquad V_0=2F+2H,\qquad
 W=V_0+dd^c v,\quad v=a-(C_k+1)c_*\tau .
$$

If the boundary is empty this follows by compactness. Otherwise put $u=-\log\|s_{\partial X}\|^2$ on $B$ for a smooth norm of the reduced boundary divisor. We have $v=O_k(1+\tau)=o(u)$ at the boundary. Let $\Theta_\partial$ be the smooth curvature representative on $X$ equal to $dd^c u$ on $B$. For $\epsilon>0$ small,

$$
 V_\epsilon=V_0+\epsilon\Theta_\partial=W+dd^c(\epsilon u-v)\quad\text{on }P
$$

extends smoothly and semipositively to $\overline P$: the smooth side contains $2H$ and $2H+\epsilon\Theta_\partial\ge0$ already on $X$ before pullback. No strict positivity is needed in exceptional directions. Since $p$ is proper over $B$, $\epsilon u-v\to+\infty$ off compact sets. The elementary one-sided comparison used for (9.5) gives, for $n_P=m+D$,

$$
 \int_P W^{n_P}\le\int_P V_\epsilon^{n_P}\le\int_{\overline P}V_\epsilon^{n_P}<\infty .
$$

Expansion into nonnegative terms proves all the mixed bounds.

For $d=0$ the fiber mass is one on either side of (T), by comparing continuous weights with a smooth hyperplane metric on the compact fibers, or by telescoping over compactly supported base tests. Suppose $d\ge1$. Put $r'=m+d$ and

$$
 S=\sum_{i=0}^{r'-1} A_0^i F_0^{r'-1-i},\qquad
 A_0^{r'}-F_0^{r'}=dd^c(aS).
$$

This telescoping identity holds by the continuous-product definition. Insert a smooth base cutoff $\chi_T=\chi(\tau/T)$ equal to one up to $T$ and zero beyond $2T$ in $\tau$, and move $dd^c$ to $\chi_T\eta$. If $dd^c\eta=0$ the undifferentiated cutoff term vanishes. The terms involving $dd^c\chi_T$, $\partial\chi_T\wedge\bar\partial\eta$ and $\bar\partial\chi_T\wedge\partial\eta$ all have norm bounded on the base by

$$
 |dd^c(\chi_T\eta)|_\Lambda\le C_\eta T^{-1}\mathbf 1_{\{T\le\tau\le2T\}} .
$$

Indeed (9.1) bounds the first and second derivatives of $\tau$ in this norm, and smoothness on $X$ with $H\le C\Lambda$ bounds $\eta$ and its first derivatives. The factor $|a|=O_k(T)$ on this band cancels the loss. Expand $A_0=A-C_k\Lambda$, $F_0=F-C_k H$ in $S$. In pairing with each positive product, dominate the remaining base test by the corresponding multiple of $\Lambda^{D-d+1}$ before pullback. The absolute error is at most

$$
 C_{k,\eta}\int_{\{\tau\ge T\}} W^{r'-1}\Lambda^{D-d+1}\longrightarrow0 .
$$

The degrees sum to $n_P$, so this is the tail of an integrable mixed top product. The two original integrals are likewise absolutely convergent. With no boundary take the cutoff identically one. The smooth term on $\overline P$ gives no mass to the exceptional locus. Multiplying the resulting equality by $(-1)^d k^{m-d}$ proves (T). On the compact model a change of smooth norm also changes the power by a $dd^c$-exact form, hence does not affect this pairing.

Use (T) on the same model for the given sequence and for rational cuts, for example with $R_{j,k}=k$. The latter converge by Section 2 on every smooth test. This proves the second assertion from the first, without any cohomological interpretation of a nonclosed test. The second implies the third immediately.

#### Necessity by variation at one cusp

Only $d\ge1$ needs proof. Choose one cusp, denoted by $1$, a real function $f\in C_c^\infty(B)$ and $x\in\mathbb R$. At that cusp take $c_{1,k}=e^{kxf}$, at the others $c_{j,k}=1$. Compare the power factors with all $c_{j,k}=1$. For each fixed pair $x,f$ we can choose a common sequence of depths for which the two scalar pairings converge separately and the difference of the limits, perturbed minus unperturbed, is

$$
 \sum_{l=1}^d(-x)^l\int_B U_{d-l}(t)\wedge(dd^c f)^l\wedge\eta .
$$

Here are the quantifiers in this application of (R5). At each sufficiently large fixed $k$ the change is supported on a fixed compact set. By (R2) choose the common depth so large that the change in the pairing is within $1/k$ of its inner limit. By (R3) at the same time the unperturbed pairing differs from $\langle T^+_{k,d},\eta\rangle$ by at most $C\|\eta\|_\infty/k+1/k$. Both inequalities hold for all sufficiently large depths. Increase the depth further so that the minimum effective depth in the two choices exceeds the preceding maximum and is at least $k$, and both weights are within $1/k$ of one in $C^k$ on the $k$-th compact of an exhaustion away from the cusp sections. These requirements are possible because at each level the smooth positive $c_{j,k}$ extend over $X$ and equal one off a compact set in $B$. Thus the **weights** are monotone and converge smoothly off the sections, including at nodes. Both sequences meet the fixed-level bounds. By (1.1) the unperturbed pairing tends to $\int_B U_d(t)\wedge\eta$, and (R2) gives the displayed polynomial for the change. No choice of depths uniform in $x$ is required. For nonconstant $xf$ these power factors do not satisfy (C1). Indeed at a point and in a direction with $\partial_v(xf)\ne0$, put $\lambda=R_{1,k}e^{kxf}$ there. On $\lambda\le l\le2\lambda$ the weight is bounded below and $\partial_v\log w_k=(l/\lambda)k\partial_v(xf)+O((1+k)/\lambda)$. Thus the first term in (C1) alone would require an error of order at least $k^2$ throughout a band of length $\lambda\to\infty$.

Under the third assertion the polynomial vanishes for every real $x$. Its highest coefficient, up to sign, is $\int_B(dd^c f)^d\wedge\eta$ since $U_0=1$. It has no factorial and does not depend on the rank of $\omega_t$. Replace $f$ by $\sum_{i=1}^d t'_i f_i$ for real compactly supported smooth $f_i$ and take the coefficient of $t'_1\cdots t'_d$. The factors commute and give $d!$ times the mixed product. Moving $dd^c$ from the first factor by compactly supported integration by parts gives

$$
 \int_B f_1\,dd^c f_2\wedge\cdots\wedge dd^c f_d\wedge dd^c\eta=0 .
$$

Vary $f_1$ first, testing real and imaginary parts separately. The remaining top form vanishes pointwise. On a chart in the dense locus with trivial effective stabilizer, any real $(1,1)$ form at a point is the Hessian of a real Hermitian quadratic polynomial times a cutoff. Wedges of $d-1$ such forms span the complementary space: after complexification the coordinate forms $dz_i\wedge d\bar z_j$ span in bidegree $(1,1)$ and their products give all coordinate wedges. The pointwise pairing is perfect, including the empty product for $d=1$. Hence $dd^c\eta=0$ there. Ineffective stabilizers act trivially on functions, and smoothness extends the equality to all of $X$. Conversely, a nonzero $dd^c\eta$ gives a nonzero mixed pairing by this argument, then a nonzero diagonal coefficient by polarization and a nonroot $x$. Thus two distinct finite limits really occur whenever the criterion fails.

For $0<d<D$ the criterion is strictly weaker than closedness: on an interior chart take $\eta=\partial\zeta$ with $\zeta$ of type $(D-d-1,D-d)$ compactly supported and $\bar\partial\partial\zeta\ne0$. Such a form is obtained by multiplying a constant coordinate wedge by a bump with a nonzero mixed second derivative in unused directions. In degree $d=0$ all tests have top type and the condition is automatic. For $d=D$ a smooth scalar test must be pluriharmonic, hence constant on each compact connected component. At both endpoints the criterion agrees with closedness; for $D=0$ only the fiber mass occurs.

### 8. A difference of one half with equal totals

Take $(g,n)=(0,4)$ and $t=(0,0,0,3/2)$. Then $D=1$, $V=1/2$ and there is no generic stabilizer. In a coordinate disk with closure in $B$ put $u=|z|^2$ and take

$$
 f(z)=F(u)=\exp\big(-u/(1-u)\big)\quad(u<1),\qquad F(u)=0\quad(u\ge1),
$$

extended by zero off the disk. This is smooth, with all derivatives vanishing at its rim. Fix the test $\eta=f$ and take $x=1$ in Section 7. In $z=x_1+\mathrm i y_1$ we have $dd^c f=(F'+uF'')\,dx_1\,dy_1/\pi$. Thus the two limiting pairings differ by

$$
 -\int f\,dd^c f
 =-\int_0^1 F(u)(uF'(u))'\,du
 =\int_0^1 uF'(u)^2\,du
 =\int_0^\infty(v+v^2)e^{-2v}\,dv=\frac12,
 \qquad v=\frac{u}{1-u} .
$$

The boundary terms vanish at both endpoints. The disk and the test are fixed before either limit. This is a difference of two finite pairings, not a subtraction of divergent areas.

For the constant test $1$, (T) gives identical totals already at each sufficiently large $k$. Their common limit can be computed directly from the admissible-grid estimate for incidence classes. The sign $(-1)^1$ in that estimate cancels the sign in (T). In the degree-one expression on the grid the edgeless contribution at $t$ is

$$
 \frac12\int_{\overline{\mathcal M}_{0,4}}(\kappa_1-\tfrac94\psi_4)=-\frac58 .
$$

Indeed fix three points at $0,1,\infty$ and let the fourth move. The stable family is the blowup of $\mathbb P^1\times\mathbb P^1$ at the three collisions of the diagonal with the constant sections. The relative log canonical class is the pullback of bidegree $(2,1)$, fiber coordinate first, minus the three exceptional curves. Its square is $4-3=1$, and the moving section has self-intersection $2-3=-1$. Thus both displayed tautological degrees are one. There are three labelled one-edge splittings, each of multiplicity one. The vertex with mark $4$ has degree $1-3/2=-1/2$ and the other has degree $1$. Feasibility requires transport of at least $1/2$ across the edge, attained with that amount. With the squared-flow bound $2s$, the one-edge integrand in the class estimate is therefore $1-\mathbf 1_{\{2s\ge(1/2)^2\}}$. Its integral over $s\ge0$ is $1/8$. No higher-edge term has degree one. The common signed limit is $-5/8+3/8=-1/4$.

### 9. The signed volume comparison

Testing degree $D$ by $1$ gives $\mathcal V_{g,n}(t)$ in (1.1) and for the controlled full-rank cutoffs. For the monotone class of Section 7 at cusps, (T) realizes the same comparison at the original rank by the exact signed incidence number

$$
 \langle T^w_{k,D},1\rangle
 =\frac{(-1)^D}{k^{2D}}\int_{\overline P}(kF_0)^{m+D}
 =\frac{(-1)^D}{k^{2D}}\int_X\mathsf S_D^0 .
$$

Here again the projection formula uses the reduced incidence closure. This number tends to $\mathcal V_{g,n}(t)$; raising the zero orders need not preserve finite-level intersections. Since $D-(g-1+n)=2g-2$, the sign is the one in Sauvaget’s (7) on its stated angle domain, and the normalization is that of (2). The signed top comparison is the contribution here to Chen–Mullane’s Problem 2.4(1). Their (4) does not include the division by $(4\pi^2)^D$. Conversion to a positive total requires an orientation analysis in addition to the change of scale. No positivity of this signed integral, nor convergence of an ordinary Petersson metric integral at high angles, is used or asserted.

### 10. Selection by a one-sided curvature bound

We now keep the full rank and take a single limit in $k$. We first allow the order sequences of Section 2: $m_i/k\to t_i$, $V>0$, the nonempty set $J$ of actual zero log orders is fixed, and $m_i\ge1$ off $J$. In particular, other limiting angles may also be zero. Write $b=|J|$, $m=kK-\sum_i m_i-g$, $m_+=m-b$, $p_0=2/k$, and use $E,P,p,E_+$ and the leading coefficients $a_i$ as in Section 3. All level conditions and constructions below are for sufficiently large $k$; in particular $k\ge2$, $N-b\ge2g+1$, $m\ge2b$ and $N\ge6(g+b)$. Both $m/k$ and $m_+/k$ tend to $V$. We suppress pullbacks from the base and use $d^c=\mathrm i(\bar\partial-\partial)/(4\pi)$.

Take **jointly Borel** factors $0\le w_k\le1$ on the stable universal curve off the sections in $J$, tending to one uniformly on compact subsets there, including at nodes. No monotonicity, radiality or convergence of derivatives is required. The area $I=I_k(q)=\int_C w_k|q|^{p_0}$ is to be finite, positive and continuous on $E\setminus0$. Write $u=\log I$, so $u(\lambda q)=u(q)+k^{-1}\log|\lambda|^2$. Require the growth bound of Section 7 with the same comparison norm:

$$
 \left|u-k^{-1}\log\|q\|^2\right|\le C_k(1+\tau)\quad\text{on }P . \tag{S1}
$$

There is no restriction on the growth of $C_k$. To make the distinction from this level-dependent bound precise, write the curvature hypothesis in the form

$$
 dd^c u\ge -C\kappa_k\Lambda,\qquad \Lambda=H-c_*dd^c\tau,\qquad \kappa_k\ge1 . \tag{S2}
$$

Here $C$ is independent of $k$. The bound is on the logarithm of the **area**, not of its $k$-th power. We use the continuous-potential products on $P$ over $B$ and then extend the pushforwards by zero to $X$. For an interpretation by ordinary integration one needs the agreement with these products as in Section 7, for instance smoothness of the potentials on the ordinary stratum.

With $\kappa_k=1$ we claim, for every $0\le d\le D$,

$$
 T^w_{k,d}=(-1)^d k^{m-d}p_*(dd^c u)^{m+d}
 \ \rightharpoonup\ U_d(t)=\frac{1}{d!}\left(\frac{\omega_t}{4\pi^2}\right)^d . \tag{S3}
$$

This holds on $X$ against each complementary test with continuous coefficients. We will also prove some estimates for general $\kappa_k$ for use in Section 11. Degree zero, hence also $D=0$, follows from the compact fiber mass one of $(k\,dd^c u)^m$. For $J=\varnothing$ we use $w_k=1$ and Section 2.

#### Disk integrals and the fixed-level condition

Fix a finite system of relatively compact product charts covering each selected section **up to and including the stable boundary**, with room to enlarge the charts and the disks. In a disk put $l=\log(r_0/|z|)\ge0$, $q=f(z)(dz/z)^k$, and set

$$
 W_{i,k}=\int_{|z|<r_0}w_k\,\frac{d^2z}{|z|^2},\qquad
 b_{i,k}=k+W_{i,k},\qquad \rho_{i,k}=\log b_{i,k}. \tag{S4}
$$

Here $d^2z/|z|^2$ is $dl\,d\theta$ in cylinder coordinates. Use a Borel choice among the smaller charts over $B$; the integrals are measurable by joint measurability. Any two choices at the same point change $\rho_{i,k}$ by at most a uniform constant: the cylinder measures are uniformly comparable in a common smaller disk and the remaining parts have bounded cylinder area. The same convention applies on finite quotient charts. Each $W_{i,k}$ is finite on $B$: take a section with $a_i=1$ by Section 3 and use its nonvanishing log coefficient near the center.

One can replace (S1) by the sufficient condition that at each level the supremum of $W_{i,k}$ over the smooth base in each of these stable charts is finite, with no rate restriction. Indeed the thick disks used in the proof of (C24) have $w_k\ge1/2$ eventually. Their submean lower bound and the log-frame upper bound there give

$$
 c\le I/\|q\|^{2/k}\le C\left(1+\sum_e l_e+k+\sum_{i\in J} W_{i,k}\right)
$$

with the local disk choices, where $l_e=-\log|s_e|^2$ for the nodal parameters. No derivatives of the factors enter these two bounds. Now use $\tau=\sum_e\log l_e+O(1)$ near the boundary. In what follows we assume only (S1), not the finiteness of the suprema.

We record another consequence of $w_k\le1$ and the eventual lower bound $w_k\ge1/2$ on fixed rims. Uniformly on the smaller disks,

$$
 |a_i|^{p_0}\le C I(q),\qquad |f(z)-a_i|^{p_0}\le C I(q)e^{-2l/k},\qquad
 b_{i,k}|a_i|^{p_0}\le Ck I(q). \tag{S5}
$$

In fact submean for $|f|^{p_0}$ on a larger annulus bounds its supremum on an outer circle by $C I(q)$. Apply Cauchy's formula to the nonconstant part, then use the inequality of Section 3 and $\int_0^\infty e^{-2l/k}dl=k/2$. The same bounds hold for any of the auxiliary cuts below that are one on those annuli.

#### Shifted masses and an energy on the open bundle

For now take $\kappa_k=1$. For a logarithmic weight $v$ of the same homogeneity satisfying (S1), put

$$
 A_v=dd^c v+c\Lambda,\qquad M_j^c(v)=k^{m-j}p_* A_v^{m+j} .
$$

We take $c$ fixed and large enough for semipositivity of all weights being compared after the shift, and for semipositivity of the smooth comparison $F_0+cH$ of Section 7. The shift $C_0 k/(m_++1)$ in (C6) is bounded and may be increased to such a $c$. In (C24) only positivity, continuity of local potentials and the fixed-level growth estimate are needed. Consequently, for $0\le j\le D$ and $0\le v'\le D-j$,

$$
 \int_B M_j^c(v)\Lambda^{v'}H^{D-j-v'}
 = k^{m-j}\int_{\overline P}(F_0+cH)^{m+j}H^{D-j}<\infty . \tag{S6}
$$

The right side on the compact model of Section 7 is independent of the weight at that level. For a reference sequence satisfying Section 2 and (C1), the local coefficient $L^1$ limit of $M_j^c$ is

$$
 M_{j,\infty}^c=\sum_{a=0}^j\frac{(cV\Lambda)^{j-a}}{(j-a)!}(-1)^a U_a(t) . \tag{S7}
$$

Indeed the scalar coefficients before passage to the limit are $\binom{m+j}{j-a}(c/k)^{j-a}$. The proof following (C23)–(C25) gives tightness of the positive reference measures $M_j^c\Lambda^{D-j}$ before undoing the shift: increasing the shift uses just a binomial expansion with bounded coefficients in the lower shifted degrees. Since $H\le C\Lambda$, the integrals in (S6) thus converge to the integrals of (S7) with the indicated multipliers. In particular they are bounded for every such $v$. This argument alone does not give tightness for arbitrary $v$.

Fix $1\le d\le D$ and put $r=m+d-1$. Use base forms

$$
 \Theta=\Lambda^{D-d+1}\quad\text{or}\quad
 \Theta=(C'\Lambda+dd^c\psi)\Lambda^{D-d},\qquad
 \psi\in C_c^\infty(B,\mathbb R),\quad C'\Lambda+dd^c\psi\ge0 ,
$$

with $C'$ bounded independently of $k$. We allow finite sums with nonnegative coefficients whose sum is bounded independently of $k$. For weights with bounded differences on $P$ at each level define

$$
 \mathcal F_d(v,u;\Theta)=k^{m-d}\int_P(v-u)\sum_{a=0}^{r} A_v^a A_u^{r-a}\Theta . \tag{S8}
$$

For **each** product of $r$ shifted factors paired with $\Theta$ the mass times $k^{m-d}$ is $O(1/k)$. For a pure power this is (S6) in degree $d-1$, since the term with $dd^c\psi$ integrates to zero by compact support and closedness. Apply this equality to every convex combination of the weights. Homogenizing and equating polynomial coefficients shows that each mixed mass equals the pure mass, without a loss depending on $r$. For $T$ a product of $r-1$ shifted factors times $\Theta$, $\int_P\Lambda T$ is also finite, by the same argument in degree $d-2$ or by base dimension when $d=1$.

The energy is additive under successive changes, monotone in its first argument, and bounded in absolute value by $C\|v-u\|_\infty$ since $(r+1)/k=O(1)$. For additivity we justify integration by parts. For bounded differences $f,g$ of the weights at this level, insert $\chi_s=\chi(\tau/s)$, one up to $s$ and zero beyond $2s$ in $\tau$, with $0\le\chi_s\le1$. By (9.1), $|dd^c\chi_s|_\Lambda\le C/s$ and $|\partial\chi_s|_\Lambda\le C/s$. We have

$$
 2\int_P\chi_s\,df\wedge d^cf\,T
 =\int_P f^2 dd^c\chi_s\,T-2\int_P\chi_s f\,dd^cf\,T .
$$

The right side is bounded at fixed $k$ since $dd^cf$ is a difference of shifted factors. For continuous potentials the displayed distributional identity defines the nonnegative quadratic term: convolve locally after adding common smooth shift potentials, use local uniform convergence and the mixed-product rule before (6.4), and polarize. The first-derivative Cauchy–Schwarz estimates pass to the limit by the same approximation. Thus $f$ and $g$ have finite Dirichlet integrals against $T$ and the errors in exchanging them in $\int\chi_s f\,dd^cg\,T$ are $O_k(1/s)$ by Cauchy–Schwarz and $\int\Lambda T<\infty$. Hence $\int f\,dd^cg\,T=\int g\,dd^cf\,T$. On the simplex of convex combinations of any finite list of the weights the one-form

$$
 f\longmapsto (r+1)k^{m-d}\int_P f A_u^r\Theta
$$

therefore has symmetric directional derivatives. Its line integral from $u$ to $v$ is (S8), proving additivity. The other assertions follow from positivity and the mixed mass bounds.

If $v\ge u$ and a compactly supported real test $\eta$ has $-\Theta\le dd^c\eta\le\Theta$ in the weakly positive order, telescoping and moving $dd^c$ give

$$
 |\langle M_d^c(v)-M_d^c(u),\eta\rangle|\le\mathcal F_d(v,u;\Theta). \tag{S9}
$$

Indeed the mixed products are strongly positive by smooth local approximation. For unordered weights a uniform $o(1)$ difference suffices for an $o(1)$ pairing by the same mixed mass estimate. These arguments apply in degree $1\le j\le d$ with test $\eta\Lambda^{d-j}$ and control $\Theta\Lambda^{d-j}$. In degree zero there is no difference.

#### The cost of a term involving few linear coordinates

Suppose $J_h$ is continuous and nonnegative on the whole cone, homogeneous of degree $2/k$ in absolute value, smooth and positive on the ordinary locus, with $B_h=dd^c\log J_h+c\Lambda\ge0$ there. Suppose it depends in each fiber locally through at most $h$ holomorphic linear coordinates. We apply this argument to a weight $u$ as in (S8), smooth on the ordinary locus, with $J_h/e^u$ bounded at each level. For a real parameter $s$ put

$$
 v_s=\log(e^u+e^s J_h),\qquad x=e^s J_h/e^{v_s}=1-e^{u-v_s},\qquad A=A_{v_s} .
$$

On the ordinary locus, writing $y=\log J_h-u$ and $Q=\frac{\mathrm i}{2\pi}x(1-x)\partial y\wedge\bar\partial y$, we have

$$
 A=(1-x)A_u+x B_h+Q,\qquad dd^c x+x A=x B_h+(1-x)Q .
$$

Positivity of $A$ extends by continuity of potentials and removability. By homogeneity the vertical rank of $B_h$ is at most $h-1$. Semipositivity makes the vertical kernel annihilate the mixed block too. Thus the right side of the second identity lies between zero and $A$ and has rank at most $h+D$. Taking its trace relative to $A$ on any complex $r$-plane gives

$$
 x A^r\Theta\le\frac{h+D}{r} A^r\Theta-dd^c x\, A^{r-1}\Theta .
$$

For a singular form take the trace after adding a small positive form to the denominator and pass to the limit. The plane calculation suffices by decomposition of $\Theta$ into simple positive terms.

The last term can be integrated without any singular contribution. Let $a,b'$ be local potentials for $A_u,A$ obtained by adding the same shift potential to $u,v_s$. Let $\varphi$ be the exponential on the negative half-line continued by its tangent at zero on the positive half-line. Then

$$
 x=1+b'-[b'+\varphi(a-b')] .
$$

The bracket is a convex, coordinatewise nondecreasing composition, hence continuous plurisubharmonic. Thus $dd^c x\,A^{r-1}\Theta$ gives no mass to the nonordinary analytic set. Its absolute value is bounded by $A^r\Theta$ by the two identities above, and its integral is $\lim_{s'\to\infty}\int_P x\,dd^c\chi_{s'} A^{r-1}\Theta=0$.

Here $\dot v_s=x$ with difference quotients converging uniformly on all of $P$ since $\partial_s x=x(1-x)$. As the parameter tends to a fixed value, the positive mixed measures in (S8) converge locally weakly, and their equal total masses, including at the limit, rule out loss at infinity. By additivity and (S8) the energy derivative is therefore $(r+1)k^{m-d}\int_P x A^r\Theta$. This proves

$$
 0\le\mathcal F_d(v_{s_2},v_{s_1};\Theta)
 \le C(s_2-s_1)\frac{h+D}{k}\qquad(s_2\ge s_1) . \tag{S10}
$$

In particular this applies to $J_1=|a_i|^{p_0}$. Local smooth dependence on a parameter alone would not justify differentiation of an energy on the open bundle.

#### From shallow to deep cuts

Use the fixed defining norms $r_i$ of Section 2, and put $l_i=-\log r_i$. In the marked disks $l_i-l$ is smooth and bounded. Choose a smooth nonincreasing $0\le\chi\le1$ equal to one up to $1$ and zero from $2$ on. Denote by $I_{\mathbf R}$ the area with factor $\prod_{i\in J}\chi(l_i/R_i)$, and by $I_R$ this area at common depth $R$. These cuts satisfy Section 2 and (C1) when the minimum depth tends to infinity. Indeed $|\chi'|^2\le C\chi$ and on each disk one may take $h_R(l)=C R^{-1}\mathbf1_{[R-C,2R+C]}(l)$ at its own depth $R$. They have the uniform shift of (C6), the growth (S1), and smooth potentials on the ordinary locus. The cuts are constant off the marked neighborhoods. We will use this same family both for comparison and as the reference in (S7).

For arbitrary base-independent numbers $b'_i\ge0$ put

$$
 U_R(\mathbf b')=I_R+\sum_{i\in J} b'_i |a_i|^{p_0} .
$$

Its logarithm has the same shift by positivity of the logarithm of a sum after shifting, and differs from $\log I_R$ by a bounded function at each fixed level by (S5). All the constant-depth cuts used at any one level with large depths also have bounded log differences from each other: the additional area on a marked disk is bounded by its finite cylinder length times the supremum bound from a fixed rim.

We need terms $J_{i,h}$ measuring the first $h$ Taylor coefficients of the log coefficient at mark $i$, for $1\le h\le k$. Take finitely many product charts with smooth base cutoffs $0\le\lambda_a\le1$ supported in relatively compact subcharts and equal to one on open sets still covering $X$. In the corresponding coordinates write $q=(\sum_{v\ge0}a_{av}z^v)(dz/z)^k$ and set

$$
 J_{i,h}=\left(\sum_a\lambda_a^{2k}\sum_{v=0}^{h-1}|a_{av}|^2\right)^{1/k} .
$$

Include the finite chart translates in the sums, equivalently summing the local contributions over the chart lifts. This defines a continuous function on the whole cone over $B$, smooth where the jet does not vanish. It is uniformly comparable on each smaller chart to the $2/k$ power of the Euclidean coefficient norm there. Indeed, on an overlap a coordinate change $z=\psi(y)$ involves $(y\psi'(y)/\psi(y))^k$ and the powers $\psi(y)^v$, $v<h$. On a uniform small disk these are bounded by $C^k$. Cauchy's formula up to order $h-1$ bounds both transition matrices, including the inverse, in operator norm by $C_1^k$. All charts and estimates here extend up to the stable boundary.

The lower bound for $dd^c\log J_{i,h}$ off the zero set is the weighted average of the $2dd^c\log\lambda_a$, since the coefficient vectors are holomorphic. Their negative parts are bounded by $C\lambda_a^{-2}H$, whereas the corresponding shares are at most $\min(1,(C_1\lambda_a)^{2k})$ after enlarging $C_1$. The products are uniformly bounded, with zero cutoffs handled by differentiation or continuity. Thus a common shift suffices. The coordinate changes use only the same $h$ coefficients, so the rank hypothesis of (S10) holds even for the sum over charts.

Let $S=S_k\to\infty$ with $S\le\sqrt k$, and double from $S$ to the first $T\ge k^2$, so $T<2k^2$. For a step $R\mapsto2R$ take

$$
 h=\left\lceil A_0 k\log R/R\right\rceil
$$

with $A_0$ a sufficiently large fixed number; eventually $h\le k$. On the circle at $l=R/3$ one has $\sup |f|^{p_0}\le C I_R/R$. In fact the circular means are nonincreasing with depth, so integration from $0$ to $R/4$ bounds the mean at $R/4$; apply the Poisson upper bound on the smaller circle. Cauchy's inequalities now give

$$
 R J_{i,h}\le C e^{2(h-1)R/(3k)} I_R\le C R^{C_0'} I_R . \tag{S11}
$$

The exponent uses $h-1$, important when $h=1$. For $l\ge R-O(1)$ the Taylor remainder starting at $h$, raised to $p_0$, is at most $C(I_R/R)e^{-hR/k}$ by summing the Cauchy bounds with radius ratio $e^{-l+R/3}$. The initial polynomial to this power is bounded by $C J_{i,h}$ by the coefficient norm and a geometric series. The increase of the cut is supported in $R-O(1)\le l\le4R+O(1)$. By subadditivity for $p_0\le1$, suppressing $\mathbf b'$, we obtain

$$
 U_R\le U_{2R}\le(1+C R^{-3})U_R+C R\sum_{i\in J}J_{i,h} .
$$

Start each added term with coefficient $R\cdot R^{-C_0'-5}$, at relative cost $O(R^{-3})$ by (S11), then increase its log coefficient over an interval of length $O(\log R)$ by (S10). The scalar change of $U_R$ costs $O(R^{-3})$ as well. By monotonicity and additivity,

$$
 0\le\mathcal F_d(\log U_{2R},\log U_R;\Theta)
 \le C\left(R^{-3}+\frac{(\log R)^2}{R}+\frac{\log R}{k}\right).
$$

Summation over the doublings bounds the cost from $S$ to $T$ by

$$
 C\left(\frac{(1+\log S)^2}{S}+\frac{(\log k)^2}{k}\right)=o(1) . \tag{S12}
$$

This is independent of $\mathbf b'$. Increasing the logarithms of positive $b'_i$ by $o(k)$ also costs $o(1)$ by (S10) with $h=1$.

Finally $U_T(\mathbf b')$ can be matched to an actual reference cut. Write $c_\chi=\int_0^2\chi(s)\,ds$ and use independent depths

$$
 R'_i=T+\frac{b'_i}{2\pi c_\chi} . \tag{S13}
$$

Both cuts are one up to $l=T-O(1)$. In disk $i$ the integral of the difference of the two factors against $dl\,d\theta$ is $2\pi c_\chi(R'_i-T)+O(1)$: squeeze $l_i$ between $l$ plus two fixed constants and use monotonicity. Replacing $|f|^{p_0}$ by $|a_i|^{p_0}$ in this difference costs $O(ke^{-2T/k}I_T)$ by (S5), and $T|a_i|^{p_0}\le C I_T$ by circular submean. Consequently

$$
 |I_{\mathbf R'}-U_T(\mathbf b')|\le C(T^{-1}+ke^{-2T/k})I_T .
$$

Thus the log difference is uniformly $o(1)$, even for arbitrarily large and unrelated $b'_i$. All $R'_i$ are constants on the base and at least $k^2$.

#### Controlling the depths over the base

For this step allow general $\kappa_k$ in (S2). Put $L=-\log\|s_{\partial X}\|^2\ge1$ for a smooth norm of the reduced boundary divisor. Then $dd^c L$ on $B$ extends smoothly to $X$, $L\in L^1(X,H^D)$, and

$$
 \log(1+L)-C\le\tau\le C(1+\log L)
$$

by (9.1). Use $L=1$ if there is no boundary. Write $\lambda_i=\rho_{i,k}/\kappa_k$. We prove that for a fixed sufficiently large $a$ the numbers $M_i^*=\sup_B(\lambda_i-aL)$ are finite and satisfy

$$
 \int_B|\lambda_i-M_i^*|H^D\le C . \tag{S14}
$$

Moreover, on each sufficiently small relatively compact interior chart $U$ there are smooth real functions $v_{i,k}$ with

$$
 |v_{i,k}-\lambda_i|\le C_U,\qquad v_{i,k}\le M_i^*+C_U,\qquad
 dd^c v_{i,k}\ge-C_U H . \tag{S15}
$$

The constants in these estimates are independent of the level and of $\kappa_k$.

To prove this, on charts meeting the boundary let $\delta$ be a local reduced boundary equation with $|\delta|\le1$; use $\delta=1$ on interior charts. There are holomorphic families $\widetilde s_i$ in the ambient log power, satisfying the orders off $J$, with

$$
 a_j(\widetilde s_i)=\mathbf1_{j=i}\delta^{e_{i,k}},\qquad
 0\le e_{i,k}\le Ck ,
$$

and coefficients bounded by $C^k$ in fixed log frames on the smaller charts. Here is the extension of the finite-degree lifting argument before (C10). Increase each $t_j$ off $J$ strictly to $t'_j$ with sum still less than $K$. Choose $h_0$ so large that for $h_0\le h<2h_0$ imposing $\lceil ht'_j\rceil$ off $J$ and vanishing at all of $J$ still leaves degree at least $2g+1$. In the stable direct image of the full log power take the coherent kernel imposing the orders off $J$. Its map to $\mathcal O^b$ by the leading coefficients is surjective on the smooth family by duality. The cokernel is coherent and supported on the boundary, hence locally annihilated by a finite power of $\delta$. Each coordinate vector multiplied by that power has a holomorphic lift after shrinking the chart. Use a common finite cover for this finite list. For $k=u'h_0+h$, $h_0\le h<2h_0$, multiply $u'$ copies of the degree-$h_0$ lift and the degree-$h$ lift of the same vector. The strict margins ensure the required orders for large $k$. The exponents add and the fixed finite list gives the exponential bound. This uses no surjectivity on a singular curve.

In each such chart over $B$ put

$$
 u_i=\kappa_k^{-1}\log(k+I(\widetilde s_i))-C_2\tau,
 \qquad C_2\ge\max(1,Cc_*) .
$$

By (S2) and the logarithm of a sum,

$$
 dd^c u_i\ge-(C_2/c_*)H+(C_2/c_*-C)\Lambda .
$$

We have the pointwise comparisons

$$
 \lambda_i-C_4 L-C_5\le u_i\le\lambda_i+C_5 . \tag{S16}
$$

Indeed $I(\widetilde s_i)\le C(k+1+L+W_{i,k})$: the collars cost $O(1+L)$, a log coefficient vanishing at a mark costs $O(k)$ there, and the target disk costs at most $C(W_{i,k}+k)$. For the reverse bound use $|\delta|^{2e_{i,k}/k}W_{i,k}\le I(\widetilde s_i)+Ck$ from the nonconstant part on that disk. Here the bounds on the coefficients to power $2/k$ are uniform. Taking logarithms, using $-\log|\delta|^2=L+O(1)$ near the boundary and subtracting $C_2\tau$ gives (S16), also for the chosen disk values up to bounded errors.

At fixed $k$, $\|\widetilde s_i\|\le C_k'$ by the smooth ambient norm and the holomorphic extension. Thus (S1) gives $u_i\le C_k''(1+\tau)=o(L)$ at the boundary. After adding a fixed local smooth potential for the lower curvature bound, add $\epsilon\log|\delta|^2$, $\epsilon>0$. The result extends plurisubharmonically across the boundary by removability. On a normal crossings polydisk centered at a boundary point the distinguished boundary at fixed radii avoids the divisor. The one-variable maximum principle in succession gives an upper bound from this torus independent of small $\epsilon$. Letting $\epsilon\downarrow0$ proves local upper boundedness at this level, hence removability also without the logarithmic addition. A bound merely by a positive multiple of $L$ would not give this conclusion.

Take $a>C_4$. By (S16) and the preceding upper bounds on a finite cover, $M_i^*<\infty$. In every chart $u_i-M_i^*\le aL+C$. Choose $x\in B$ with $\lambda_i(x)-aL(x)\ge M_i^*-1$. At this point we also have

$$
 u_i(x)-M_i^*\ge(a-C_4)L(x)-C .
$$

The submean inequality after extension on a ball of uniform radius centered at $x$ gives $u_i(x)-M_i^*\le C'$ by local integrability of $L$ and the margins in the finite atlas. Hence $x$ itself lies in a fixed compact subset of $B$.

On interior compact sets this gives uniform $L^1$ bounds for $u_i-M_i^*$. In detail the upper bound controls the positive part; submean from the point just found bounds the negative part on an interior ball. Join the starting compact to any prescribed interior compact by finite chains of overlapping smaller balls in the connected base, leaving room for enlarged balls. In an overlap of fixed positive volume the integral bound gives a point where $u_i\ge M_i^*-C$; changing charts costs a bounded amount there by (S16). Submean centered at that point on a ball containing the next small ball continues the estimate. A finite net on the starting compact and a finite cover of the target suffice. For each of finitely many boundary balls with room for a fourfold enlargement, fix an interior subball of positive volume in it. The interior estimate supplies such a point in the subball. Submean on a ball of twice the original radius centered there, using the extension and the upper bound $aL+C$ for the positive part, bounds the negative part throughout the boundary ball. Now (S16) and integrability of $L$ prove (S14). On a smaller interior chart approximate $u_i$ by convolution to uniform error at most one, adding a fixed local potential before convolution and subtracting it afterwards to preserve a uniform lower curvature bound. The scale can depend on $k$ since $u_i$ is continuous there. This proves (S15); on a quotient chart one may average over the finite group.

#### Comparison on an interior test chart

Return to $\kappa_k=1$. Choose $\epsilon_k\downarrow0$, $\epsilon_k\ge1/k$, and $S=S_k\to\infty$, $S\le\sqrt k$, so slowly that $w_k\ge1-\epsilon_k$ on the support of the factor of $I_S$. For fixed $S$ this support is compact in the stable family off the selected sections, so a diagonal choice is possible. Use $T$ from (S12). From $w_k\le1$ where the factor of $I_T$ is one and (S5) on the remaining tails starting at $T-O(1)$ we have on all of $B$

$$
 (1-\epsilon_k)I_S\le I\le(1+\delta_k)I_T+\sum_{i\in J}W_{i,k}|a_i|^{p_0},
 \qquad 0\le\delta_k\le Cke^{-2T/k} . \tag{S17}
$$

For large $T$ the tails lie in the disks chosen for (S4), by the uniform margins of the finite atlas. Thus one can use those very integrals in (S17).

Fix a relatively compact test chart $U$ for (S15). Choose a smooth nonnegative base function $\theta$ zero on $U$ and equal to $L$ near the boundary, with $|dd^c\theta|_H\le C_U$ on $B$. Set

$$
 \begin{aligned}
 I_{\rm lo}&=(1-2\epsilon_k)I_{S} + \sum_{i\in J}e^{M_i^*-\sqrt k}|a_i|^{p_0},\\
 I_{\rm hi}&=(1+\delta_k)I_T+C'_U\sum_{i\in J}e^{M_i^*}|a_i|^{p_0},\\
 I^\sharp&=\max\{I_{\rm lo},e^{-a\theta}I\} .
 \end{aligned} \tag{S18}
$$

For $C'_U\ge1$ sufficiently large, $I_{\rm lo}\le I^\sharp\le I_{\rm hi}$ **globally**. Indeed $e^{-a\theta}W_{i,k}\le C'_U e^{M_i^*}$ by the definition of $M_i^*$ and boundedness of $L-\theta$. The three logarithms have semipositive curvature after a common shift, possibly depending on $U$, by the logarithm of a sum and the maximum of shifted potentials. All have bounded differences from $\log I_S$ at each level and satisfy (S1). We need no global bounded-difference hypothesis on $u$ itself.

Although the ratio of the coefficients of $|a_i|^{p_0}$ in (S18) is $C'_U\exp(\sqrt k)$, the energy from $\log I_{\rm lo}$ to $\log I_{\rm hi}$ tends to zero for every control $\Theta$ above. Restore the coefficient of $I_S$ to one at cost $O(\epsilon_k)$, double to $T$ by (S12), increase each log coefficient by $\sqrt k+\log C'_U$ using (S10), then increase the coefficient of $I_T$ at cost $O(\delta_k)$. By monotonicity the comparison from $\log I^\sharp$ to $\log I_{\rm hi}$ costs at most this much. Divide $I_{\rm hi}$ by $1+\delta_k$ **before** matching its leading coefficients by (S13). The resulting reference area $I_{\mathbf R'}$ has logarithm differing from $\log I_{\rm hi}$ by $o(1)$ uniformly. Thus (S9) gives an $o(1)$ difference between $\log I^\sharp$ and the reference in the shifted pushforward pairings, even for varying tests with the indicated $dd^c$ controls. This is a comparison of pairings, not a bound on the absolute difference of the two weights by their energy.

The comparison holds also for any smaller fixed shift $c$ for which we want the pairings on $U$. Indeed for a larger shift $c'$ expand

$$
 M_d^c(v)=\sum_{j=0}^d\binom{m+d}{d-j}\left(\frac{c-c'}{k}\right)^{d-j}
 M_j^{c'}(v)\Lambda^{d-j} . \tag{S19}
$$

The coefficients are bounded, and one uses the same comparison in the lower degrees with tests multiplied by $\Lambda^{d-j}$. This expansion is on $B$ only.

In $U$ we have $I^\sharp=I$ wherever all $\rho_{i,k}\ge M_i^*-\sqrt k/2$. Indeed (S5) bounds the leading sum in $I_{\rm lo}$ there by $Ck e^{-\sqrt k/2} I$, less than the margin left by $(1-2\epsilon_k)I_S\le(1-2\epsilon_k)I/(1-\epsilon_k)$. We next arrange equality on an open neighborhood of the support of a modified test, without asserting continuity of $\rho_{i,k}$.

#### Removing the exceptional sets

For a smooth test $\eta$ supported compactly in $U$ use (S15) and put

$$
 z_i=(v_{i,k}-M_i^*-C_U)/\sqrt k\le0,\qquad \sigma_i=F(z_i),\qquad
 \sigma=\prod_{i\in J}\sigma_i .
$$

Choose $F$ smooth, nondecreasing and convex, zero up to $-1/3$, with $F(0)=1$ and $(F')^2\le C F''$ on $[-1/3,0]$. For example integrate twice a bounded increasing function flat at $-1/3$, zero to its left and positive to its right, and normalize. By (S14)–(S15) and the bounded derivative on the negative half-line,

$$
 0\le\sigma\le1,\qquad \|1-\sigma\|_{L^1(U,H^D)}=O_U(k^{-1/2}).
$$

The support of $\sigma\eta$ lies where all $z_i\ge-1/3$. On the larger open set where all $z_i>-5/12$, (S15) implies the preceding inequalities for the $\rho_{i,k}$ for large $k$. Thus the two weights agree on a neighborhood of the support.

Take $\zeta\in C_c^\infty(U,\mathbb R)$ equal to one near $\operatorname{supp}\eta$, and extend $\psi_i=\zeta^2\sigma_i$ by zero. With a sufficiently large fixed chart constant,

$$
 B_i=C_U\Lambda+dd^c\psi_i\ge0,\qquad
 \mathrm i\partial\sigma_i\wedge\bar\partial\sigma_i\le C_U B_i\quad\text{where }\zeta\equiv1 .
$$

Indeed the cross terms in the first inequality are absorbed by the positive $\zeta^2 F''$ term in the chain rule using $(F')^2\le C F''$, leaving an error bounded by a constant times the squared first derivatives of $\zeta$. The lower bound in (S15) handles the $F'$ term. The same calculation gives the second inequality. With $p'=D-d+1$, on each complex $p'$-plane in a $\Lambda$-orthonormal frame the absolute top coefficient of $dd^c(\sigma\eta)$ is bounded by $C(1+\sum_i\operatorname{tr} B_i)$ with the traces restricted to the plane. In fact the $(1,1)$ Hessians $dd^c\sigma_i$ are controlled there by $B_i$ and $\Lambda$, and all first-derivative products by sums of squares. This gives the two-sided weakly positive control by $C(\Lambda+\sum_i B_i)\Lambda^{p'-1}$ required in (S9). Use invariant cutoffs on quotient charts, and treat real and imaginary parts separately.

Fix the shift $c$ large enough for the original sequence and the reference, independent of the test chart. By locality of the products, the comparison just proved using (S19), and the local $L^1$ convergence for the reference,

$$
 \langle M_d^c(u),\sigma\eta\rangle
 =\langle M_d^c(\log I^\sharp),\sigma\eta\rangle
 =\langle M_{d,\infty}^c,\eta\rangle+o(1) . \tag{S20}
$$

In the last step the multipliers are bounded and tend to one in measure; no derivative convergence is needed there.

For nonnegative strongly positive tests, (S20) gives a lower bound on every cluster current in the interior since $\sigma\le1$. The same argument applies to $M_d^c(u)\Lambda^{v'}$ for $0\le v'\le D-d$, by incorporating the smooth interior factor in the test. These positive currents, extended by zero, are weakly precompact on $X$ by their trace bounds in (S6). Each cluster current dominates the zero extension of $M_{d,\infty}^c\Lambda^{v'}$: the difference is positive on $B$, and on the boundary only the positive cluster can have mass. By (S6)–(S7) their total traces against $H^{D-d-v'}$ agree. The positive difference therefore vanishes. Positive trace controls all coefficients, so this proves convergence on continuous tests. Apply (S19) with left shift zero and multiply by $(-1)^d$ to obtain (S3). We have taken the limits of the individual products with $\Lambda^{v'}$, never multiplied a boundary limit by a singular form.

For the ceiling orders on a compact angle set in $V>0$ this convergence is uniform for each fixed continuous test if the hypotheses hold along every sequence of varying angles with fixed nonempty actual zero set, with a uniform curvature bound, and we take $w_k=1$ for the empty set. Otherwise take a contrary subsequence with angles converging and the actual zero set fixed. Section 2 gives continuity of $U_d$ in coefficient $L^1$, and (S3) or the finite-area result there gives a contradiction. This is not uniformity on the unit ball of tests.

#### Weak convergence need not be convergence in variation

Suppose $D\ge1$. Take an interior coordinate box with trivial effective stabilizer, $x$ the real part of its first complex coordinate, and a nonnegative smooth compactly supported function $g_0$ equal to one on a smaller box. Multiply the product of rational factors of Section 2 at increasing constant depths tending to infinity by $e^{-f_k}$ pulled back from the base, where

$$
 f_k=4^{-k}g_0(2+\cos(2^k x)) .
$$

The weights are still positive off the sections and nondecreasing to one, since $f_{k+1}\le3 f_k/4$. They satisfy (S1) and (S2) with $\kappa_k=1$ since $dd^c f_k$ is uniformly bounded. By expansion and vertical mass one the change in $T_{k,1}$ is exactly $(m+1)dd^c f_k/k$. On the smaller box $dd^c f_k=-\cos(2^k x)\,dx\wedge d^c x$, with variation bounded away from zero although the distributional limit is zero. Since the reference converges in coefficient $L^1$, the new sequence does not converge in variation to $U_1(t)$. The perturbation does not converge in $C^2$ off the sections. This example neither contradicts Section 2 nor asserts the same failure under smooth convergence off the sections and a uniform one-sided bound.

### 11. Sharp curvature budgets

Take the literal orders $m_i=\lceil kt_i\rceil$ at fixed angles with $V>0$ and $J=\{i:t_i=0\}\ne\varnothing$. Let $\kappa_k\ge1$ be any sequence of finite numbers, not necessarily monotone. A budget $\kappa_k$ means (S2) with one finite $C$ for the sequence, together with the factor, continuity and growth hypotheses of Section 10. In particular (S1) has its own unrestricted level constants. Fix $0\le d\le D$ and a smooth complex $(D-d,D-d)$ test $\eta$ on $X$.

**Convergence for every sequence.** Every sequence in this class satisfies $\langle T^w_{k,d},\eta\rangle\to\int_B U_d(t)\wedge\eta$ if and only if at least one of the following holds:

$$
 dd^c\eta=0;\qquad
 d=1\ \text{and}\ \kappa_k=o(k);\qquad
 2\le d\le D\ \text{and}\ \sup_k\kappa_k<\infty . \tag{D1}
$$

**Uniqueness among convergent scalar pairings.** Any two sequences in the class for which the pairings on $\eta$ converge to finite limits give the same limit if and only if at least one of the following holds:

$$
 dd^c\eta=0;\qquad
 d=1\ \text{and}\ \liminf_k\kappa_k/k=0;\qquad
 2\le d\le D\ \text{and}\ \liminf_k\kappa_k<\infty . \tag{D2}
$$

The same criteria hold on restricting to the positive monotone exhaustions of Section 7 with this budget, including smooth convergence off the sections and the ordinary-stratum interpretation. They also hold if one requires the fixed-level disk suprema of Section 10 to be finite. The counterexamples below meet all these additional conditions. They may depend on $d$ and $\eta$. The criteria concern guarantees for a class, not necessary conditions on any one sequence.

If $dd^c\eta=0$, including $d=0$, the proof of (T) applies with a sufficiently large shift at each level. It uses (S1), shifted positivity and the continuous-product rule, not monotonicity or an ordinary-locus formula. Comparison with the rational cuts of Section 2 proves convergence. A bounded budget gives (S3). Once the remaining sufficiency in (D1) is proved, sufficiency in (D2) follows by passing to a subsequence satisfying the corresponding bound in (D1): the proofs apply along arbitrary increasing levels. The rational cuts always realize the target limit.

#### A formula for one sequence in degree one

Suppose $D\ge1$. With the Borel choices of (S4) define the total logarithmic depth

$$
 D_k=\frac1k\sum_{i\in J}\log b_{i,k} .
$$

It changes by $O(1/k)$ under another such choice. At each level it is integrable for $H^D$ by (S14), even if the disk integrals are unbounded over $B$. Regard it as an almost everywhere defined function on $X$. Use as reference the area $I_T$ of Section 10 with $k^2\le T<2k^2$ from the doubling procedure; this cut converges by Section 2. For **any** budget we have, as distributions on $X$,

$$
 T^w_{k,1}-T^{\rm ref}_{k,1}=-dd^c_X(D_k+e_k),\qquad
 \|e_k\|_{L^1(X,H^D)}=o(1). \tag{D3}
$$

In particular convergence to the degree-one target on all smooth tests is equivalent for this sequence to $dd^c_X D_k\to0$ in distributions. On a single test it is equivalent to $\int_B D_k\,dd^c\eta\to0$.

For the proof use the fiber energy of (C8), with no division by the dimension plus one:

$$
 \mathcal E_M(U,B')=\sum_{a=0}^M\int_{\mathbb P^M}(U-B')(dd^c U)^a(dd^c B')^{M-a},\qquad
 v_k=k^{-2}\mathcal E_m(k\log I,k\log I_T) .
$$

Both fiber weights have hyperplane curvature class and are semipositive there. On $B$ the left side of (D3) is $-dd^c v_k$ by telescoping and fiber integration. Indeed on local product charts convolve the potentials after a common base shift. On smaller charts they converge uniformly on the slices, and local mixed masses on those slices are bounded by the cutoff estimates before (6.4), uniformly over compact base subsets at fixed level. Fubini and the continuous-product rule give the fiber energy in the limit, with the base shift dropping out on each fiber.

The compact fiber mixed masses are one. Consequently

$$
 |v_k|\le\frac{m+1}{k}\sup_{P_x}|\log(I/I_T)|=O_k(1+\tau(x))
$$

at $x\in B$ by (S1). The pushforwards have finite variation at each level by (C24) with a level-dependent shift, expanding as in (S19). Test first with $\chi_s\eta$ as in Section 10. The terms with derivatives of $\chi_s$ after moving $dd^c$ are bounded in absolute integral by $C_{k,\eta}\int_{\tau\ge s}\Lambda^D\to0$: the $O(1/s)$ derivative bound cancels the growth on the band. The term with $\chi_s dd^c\eta$ passes to the limit by integrability for smooth volume. Thus the difference of the **zero extensions** equals $-dd^c_X v_k$ with no omitted boundary term.

We compute this energy one fiber at a time. Use the lifts in (S16) divided by $\delta^{e_{i,k}}$, calling them $s_i$, and write

$$
 q=q_++\sum_i y_i s_i,\qquad y_i=a_i(q),\qquad q_+\in E_+ .
$$

For either area $I^\bullet=I,I_T$ let $b_i^\bullet$ denote its numbers in (S4), respectively $b_{i,k}$ and $b_i^{\rm ref}$. We have

$$
 b_i^\bullet |y_i|^{p_0}\le Ck I^\bullet(q),\qquad
 I^\bullet(s_i)\le C_x b_i^\bullet,\qquad C_x=\exp(C(1+L(x))) . \tag{D4}
$$

The first inequality is (S5), and the second follows from the upper estimate for the undivided lift in the proof of (S16) since $e_{i,k}=O(k)$. The same lifts and the same $C_x$ are used for both areas. By subadditivity the split weight

$$
 U^\bullet=k\log\left(I^\bullet(q_+)+C_x\sum_i b_i^\bullet |y_i|^{p_0}\right)
$$

dominates $k\log I^\bullet(q)$. Here $I^\bullet(q_+)$ is the restriction of the same cut area, extended by zero at $q_+=0$. The split weight is a continuous semipositive fiber weight by the logarithm of a sum and continuous extension over the coordinate subspaces. In the coordinates $Y_i=(b_i^\bullet)^{k/2}y_i$ we have $k\log I^\bullet\ge\log|Y_i|^2-k\log(Ck)$ by (D4), also on every intermediate subspace retaining that coordinate. Apply (C9) in succession, with normal coefficient $C_x$ and lower-bound loss $k\log(Ck)$ **independent** of $b_i^\bullet$. The weights agree on the final kernel and the harmonic sums are $O(\log k)$. This gives

$$
 0\le\mathcal E_m(U^\bullet,k\log I^\bullet)\le Ck(1+L+\log k) . \tag{D5}
$$

For two split weights, changing one log coefficient costs exactly $k$ times its increment in signed energy. Changing only the kernel weight gives exactly its energy on the kernel. To see both facts, remove one normal coordinate in dimension $M$ as in (C9). For $U=k\log(e^{U_H/k}+c|y|^{2/k})$ let $x'$ be the share of the normal term. The joint law of the projection to the hyperplane and $x'$ under $(dd^c U)^M$ is

$$
 (dd^c U_H)^{M-1}\otimes M(1-x')^{M-1}dx' .
$$

This is the radial calculation in (C9), keeping the projected point. A log coefficient derivative gives $kx'$, with $(M+1)\mathbb E x'=1$. A derivative of $U_H$ is multiplied by $1-x'$, with $(M+1)\mathbb E(1-x')=M$. These are the energy derivative factors by (C8) and additivity, or by taking difference quotients in the compact fiber energy. Integrate along log coefficient intervals or kernel weight segments; the calculation for smooth kernel weights passes by uniform unitary approximation and the continuous-product rule. Iterating leaves no dimension ratio. In particular the signed difference of the split weights in energy is

$$
 k\sum_i\log\frac{b_{i,k}}{b_i^{\rm ref}}
 +\mathcal E_{m_+}\big(k\log I|_{E_+},k\log I_T|_{E_+}\big) . \tag{D6}
$$

The last energy divided by $k^2$ is $o(1)$ **uniformly over the fibers**. Indeed (S17) holds without any uniform curvature assumption, and on the kernel all its leading terms vanish. Compare $I_S$ to $I_T$ there by the doubling proof of (S12) on that projective fiber alone. For clarity, with energy $k^{-2}\mathcal E_{m_+}(kv,ku)$ the derivative factor against the fiber probability is $(m_++1)/k$. The trace argument in (S10) has numerator $h$ and denominator $m_+$, with no base directions or cutoff at infinity. Use the local Taylor coefficients directly. A jet identically zero on the kernel is omitted; the others are nonzero on its own ordinary stratum, since at the raised mark the first-order coefficient is then nonzero. Estimate (S11) and the Taylor remainder are uniform on the stable charts. Thus (S12) holds with this normalization. The scalar errors from (S17) are $O(\epsilon_k+\delta_k)$ by the fiber mass, proving the assertion by monotonicity.

Since $b_i^{\rm ref}\asymp k^2$, additivity, (D5) and (D6) give

$$
 |v_k-D_k|\le o(1)+C(1+L+\log k)/k ,
$$

where the first error is uniform over $B$. Taking $e_k=v_k-D_k$ proves (D3) since $L$ is integrable for smooth volume. Additive constants do not affect the distributional derivatives, but the small norm here uses the specified representative.

Finally (S14) gives

$$
 \left\|D_k-\frac{\kappa_k}{k}\sum_i M_i^*\right\|_{L^1(X,H^D)}\le C\kappa_k/k . \tag{D7}
$$

The constants $M_i^*$ in this formula were obtained **after** dividing the log depths by $\kappa_k$. For $\kappa_k=o(k)$, (D7) gives $dd^cD_k\to0$ on smooth tests, proving the remaining sufficiency in (D1) by (D3).

#### A linear budget in degree one

Suppose $dd^c\eta\ne0$. Take a real $f\in C_c^\infty(B)$ with $\int_B f\,dd^c\eta\ne0$, using a nonzero real or imaginary part, and a number $A_0>\|f\|_\infty+1$. If $\kappa_k/k$ does not tend to zero, select infinitely many levels with $\kappa_k\ge c k$ for some $c>0$. At one cusp on those levels replace its constant rational factor by

$$
 w_R+e^{k(f-A_0)}(w_{R'}-w_R),\qquad
 w_L=\frac{r_i^2}{r_i^2+e^{-2L}},\qquad R'=R e^{2A_0 k} . \tag{D8}
$$

Take depth $R$ at every other cusp and at all cusps on unselected levels, multiplying the factors. At each level take $R\ge k^2$ larger than all preceding depths, including $R'$ when used. The new factor lies between $w_R$ and $w_{R'}$, so the products are positive off the sections, at most one and nondecreasing. They tend smoothly to one on compact sets off the sections, including at nodes; each fixed number of derivatives of $e^{k(f-A_0)}$ is exponentially small there. The tails in the marked disks and their base derivatives at fixed level are $O_k(e^{-2l})$. This gives finite disk suprema, continuity and ordinary-locus smoothness as in Section 4, hence also (S1).

The difference of rational factors is

$$
 \frac{r_i^2(e^{-2R}-e^{-2R'})}{(r_i^2+e^{-2R})(r_i^2+e^{-2R'})} .
$$

Its logarithm has uniformly bounded base Levi form at fixed $z$ by the smooth log unit of $r_i^2$, and the same bound holds on the thick part with the lifts of (9.1). The factors are constant on the node collars apart from base dependence in (D8), with $f$ supported in the interior. The logarithm of the sum in (D8) has lower Levi bound $-C(1+k)\Lambda$ in those directions, since the variance term for a logarithmic sum is nonnegative. The variance formula of Section 4, equivalently (C4), transfers this bound to $dd^c\log I$ by averaging the **logarithmic** Levi form against a probability and using the bounded Beltrami term. This costs $O(k)$, not $O(k^2)$. Off the selected levels the cost is bounded. Hence (S2) holds.

The cylinder integral of the one rational factor at depth $L$ is $2\pi L+O(1)$, by the bounded log unit. The factors from other disks are between $1/2$ and one on this disk for large $k$. Thus on the selected levels $b_{i,k}\asymp R e^{k(A_0+f)}$ at the changed cusp and $b_{j,k}\asymp R$ elsewhere, with uniform comparison constants. Consequently $D_k=b\log R/k+A_0+f+O(1/k)$ there. On the other levels $D_k=b\log R/k+O(1/k)$. The spatial constants disappear under $dd^c_X$. By (D3) the change from the target tends to $-\int_B f\,dd^c\eta$ on the selected levels and to zero on any remaining infinite subsequence. If $\liminf_k\kappa_k/k>0$, take every sufficiently large level, obtaining a different finite limit for the whole sequence.

#### Higher degrees: placing the oscillation on a cusp annulus

Let $2\le d\le D$, put $r=d-1$ in this construction, and suppose $dd^c\eta\ne0$. For comparison, Baer–Jerison, Proposition 4.1, use oscillations in all but one direction for the distributional Hessian determinant, and Tu–Chen, Theorem 1.2 and Section 4, give related constructions for distributional Hessian operators formed from sums of principal minors. Here we need the change to be visible on the prescribed test after fiber averaging, while the factors increase to one and converge smoothly off the sections. We will vary the factor only on an annulus moving out along one cusp.

Take a relatively compact interior coordinate box with trivial effective stabilizer. Choose complex linear coordinates $s_a$ so that, for $x_a=\operatorname{Re}s_a$, $1\le a\le r$,

$$
 \Xi=\bigwedge_{a=1}^r(dx_a\wedge d^c x_a),\qquad \Xi\wedge dd^c\eta
$$

has a real or imaginary part of fixed strict sign in the box. Indeed a nonzero real component of the $(D-r,D-r)$ form has nonzero restriction to some complex $(D-r)$-plane. Otherwise evaluation on the columns of an arbitrary complex matrix and their conjugates gives the zero polynomial; comparing coefficients forces all its components to vanish. Use a complementary coordinate system at such a point and shrink the box. Take $g_0\ge0$ smooth, nonzero and compactly supported in it.

Use a product disk $z$ at one selected cusp over a larger box, $l=\log(r_0/|z|)$. An ineffective finite group fixes the base and the marked center; averaging the fiber coordinate with the inverse tangent character gives a coordinate in which it acts by rotations. Thus the radial perturbations below descend. We may choose the defining norm proportional to $|z|$ in a smaller product disk there, keeping the fixed defining norms equal to one outside disjoint neighborhoods. Let $0\le\chi\le1$ be smooth, compactly supported in $(1,2)$ and not identically zero. For increasing $L_j\to\infty$ set $\chi_j=\chi(l/L_j)$ in the disk and zero elsewhere on the fiber. For the hyperbolic probability $\mu$,

$$
 L_j\int_C\chi_j\,d\mu\longrightarrow a_*:=V^{-1}\int_1^2\chi(u)u^{-2}\,du>0 \tag{D9}
$$

uniformly on the closed smaller box. Indeed the limiting cusp barriers at (6.2) give the area density $(1+O(1/l))\,dl\,d\theta/l^2$ there before division by $2\pi V$. Equivalently, the two cylindrical barriers with denominators $(l+C)^2$ and $(l-C)^2$ can be fixed on a common inner rim using upper and positive lower density bounds there, then compared on each end by the maximum principle and the cusp asymptotic.

On the $2\pi$-periodic real $r$-torus put

$$
 H_0(y)=r+2+\sum_{a=1}^r\cos y_a+\cos(y_1+\cdots+y_r)>0 .
$$

Choose

$$
 h_j=L_j^{-4d^2},\qquad n_j=\left\lceil(L_j/h_j)^{d/(2r)}\right\rceil,
 \qquad F_j=h_j g_0 H_0(n_j x),\qquad A_j=h_j n_j^2 . \tag{D10}
$$

In particular $A_j\asymp L_j^{(4d^2+d)/r}\to\infty$ and $h_j A_j^r/L_j^d\to1$. At a level using index $j$, start with the product $w_R^0$ of the rational factors at common constant depth $R>3L_j$. For $0\le\lambda\le1$ set

$$
 w_\lambda=w_R^0\exp(-\lambda F_j\chi_j),\qquad
 I_\lambda(q)=\int_C w_\lambda |q|^{p_0} . \tag{D11}
$$

Extend the exponent by zero outside the product chart. Its support projects into the fixed compact support of $g_0$; in the disk it lies strictly inside $L_j<l<2L_j$. At a fixed level the positive rational tails and the smooth perturbation give continuity, ordinary-locus smoothness and the finite disk bounds implying (S1). Since $F_j\ge0$, $0<w_\lambda\le w_R^0\le1$ off the sections. At fixed $z$ on the support, the change in the logarithmic Levi form of the factor in base directions is $-\lambda\chi_j dd^c F_j$. Use product lifts there and the lifts of (9.1) elsewhere. The same variance calculation as for (D8) gives

$$
 dd^c\log I_\lambda\ge-C(1+A_j)\Lambda . \tag{D12}
$$

The constant is independent of $j,R,k,\lambda$. We will choose $R$ and the levels for each $j$ so that the following estimates hold, without assuming a rate in Section 2.

#### Sampling on the annulus

Let $\nu_\lambda=w_\lambda|q|^{p_0}/I_\lambda$, $P_\lambda=\int_C\chi_j\,d\nu_\lambda$, and write $\mathbb E_\lambda$ for the projective fiber probability with curvature power $(k\,dd^c\log I_\lambda)^m$ restricted to the fiber. We claim that uniformly on the box and for $0\le\lambda\le1$,

$$
 \mathbb E_\lambda\left|P_\lambda^d-\left(\int_C\chi_j\,d\mu\right)^d\right|=o(L_j^{-d}) . \tag{D13}
$$

More precisely, for each fixed large $j$ we may choose separate lower bounds for $R$ and $k$ such that the left side is at most $C\sqrt{h_j}$ for **all** larger $R,k$. Here $C$ is independent of $j$.

To prove this use the comparison in the proof of (C11) on the compact family. Write $u_\lambda=k\log I_\lambda$. At a fixed auxiliary thickness parameter $L'$ truncate at **all** marks to $K_{L'}=\{l\le L'\text{ on the marked disks}\}$. Let $\sigma_{L'}$ be the probability obtained by restricting to $K_{L'}$ and renormalizing the hyperbolic probability for the raised ratios $m_i^+/k$, $m_i^+=m_i+\mathbf1_{i\in J}$. Set $c_{R,L'}=\inf_{K_{L'}} w_R^0$ over this compact family. Use the comparison weight

$$
 B_{L'}=k\int_{K_{L'}}\log\frac{|q|^{p_0}}{d\sigma_{L'}}\,d\sigma_{L'}+k\log c_{R,L'},\qquad
 B'=\max\{B_{L'},k\log(k^{-3}Y)\}
$$

from that proof. Here $Y$ is the sum of the $p_0$ powers of the normal coordinates rescaled as in (C10) for $w_R^0$; in particular $Y\le Ck I_0$ and $I_0(q)\le I_0(q_+)+CkY$ uniformly in large $R$. One can use the disk masses $1+\int w_R^0 dl\,d\theta\asymp R$ at the center of the chart for the rescaling. The density ratio in $B_{L'}$ is between area elements. Jensen and (C10) give $B'\le u_0$.

Let $a_+^1$ be $k$ times the log of uncut kernel area, and $B_{L',1}^+$ the kernel restriction of the Jensen weight with constant one. Applying (C9) successively as in (C11), and using $I_0(q_+)\le\int|q_+|^{p_0}$, gives

$$
 0\le\frac{\mathcal E_m(u_0,B')}{k(m+1)}
 \le C\frac{\mathcal E_{m_+}(a_+^1,B_{L',1}^+)}{k^2}
       +|\log c_{R,L'}|+C\frac{\log k}{k} . \tag{D14}
$$

Indeed the normal-coordinate loss is $O(k\log k)$ in energy, and the constant shift of the kernel Jensen weight costs $k(m_++1)|\log c_{R,L'}|$. The first term on the right is independent of $R$ and has iterated upper limit zero by (C11): increasing the Jensen constant to one only decreases the nonnegative energy. The same independence of $R$ holds for $\sigma_{L'}$. By (6.2) and (C11) first choose $L'$ sufficiently large for this $j$, then lower bounds for $R$ and $k$, so that the right side of (D14) and $\|\sigma_{L'}-\mu\|_{\rm TV}$ are both at most $h_j$. Here $c_{R,L'}\to1$ as $R\to\infty$ for fixed $L'$. We have not used (C11) along a prescribed varying truncation.

By (D11), $B''=B'-Ck h_j\le u_\lambda\le u_0$ for a fixed sufficiently large $C$. Monotonicity and (C8) imply

$$
 \mathbb E_\lambda[(u_\lambda-B'')/k]
 \le\frac{\mathcal E_m(u_\lambda,B'')}{k(m+1)}\le(1+C)h_j .
$$

On the branch $B'=B_{L'}$, the relative entropy $D(\sigma_{L'}\Vert\nu_\lambda)$ is at most $(u_\lambda-B'')/k$ since $w_\lambda\ge e^{-C h_j}c_{R,L'}$ on $K_{L'}$. On the other branch $(u_\lambda-B'')/k\ge\log k$ eventually by $Y\le Ck I_0$. Markov's inequality on that branch and Pinsker's inequality on the first give $\mathbb E_\lambda\|\nu_\lambda-\mu\|_{\rm TV}\le C\sqrt{h_j}$. The function $x'\mapsto(x')^d$ is $d$-Lipschitz on $[0,1]$ and $\sqrt{h_j}=o(L_j^{-d})$, proving (D13).

#### The horizontal block

On the ordinary locus let $B_\lambda$ denote the horizontal block of $dd^c\log I_\lambda$, that is, the Schur complement of its positive vertical block. In the form normalization of this proof,

$$
 B_\lambda=-\lambda P_\lambda\,dd^c F_j+E_\lambda,\qquad
 \mathbb E_\lambda\|E_\lambda\|^p\le C_p(1+h_j^2 n_j^2)^p \quad(1\le p<\infty\text{ fixed}). \tag{D15}
$$

Use (C4) at a base point $s^0$ in the box. Freeze $\lambda F_j$ to $\lambda F_j(s^0)$, multiplied by a fixed smooth base cutoff supported in the larger box and identically one on a neighborhood of the closed smaller box. Keep $\chi_j$ and the rational factors unchanged. At $s^0$ the fiber functions, $\nu_\lambda$, the vertical probability and the feasible set in the minimum of (C4) are identical before and after freezing. The frozen factors satisfy the uniform hypotheses of (C1) along any sequence of these choices with $j\to\infty$. Indeed the base derivatives of the frozen log perturbation are bounded on the disks, also under chart changes since the base derivatives of the change of $l$ are bounded. Off the sections it eventually vanishes on each compact set. The rational tails give fixed-level domination. Thus the frozen horizontal block $B^{\rm f}$ has all fixed moments bounded by (C13), uniformly in the choice of the points and parameters along the levels. A contrary subsequence would itself give a sequence of frozen cuts to which (C13) applies.

For a unit base direction and its chosen lift $X_0$ write $P=X_0\log w_\lambda$ and $Q(P)=\min_F\|F+P\|_{L^2(\nu_\lambda)}^2$ in the notation of (C4), and use $P^{\rm f}$ after freezing. The frozen logarithmic Levi and Beltrami contributions are bounded. Hence

$$
 Q(P^{\rm f})\le C(1+\|B^{\rm f}\|),\qquad
 0\le Q(P)\le2Q(P^{\rm f})+C h_j^2 n_j^2 .
$$

The latter follows by using the frozen minimizer since $|P-P^{\rm f}|\le C h_j n_j$. In the actual Levi average the change from freezing is exactly $-\lambda P_\lambda dd^c F_j$ as a form, because the lift fixes $z$ on the annulus. The Beltrami term is unchanged. Applied in every direction, (C4) thus bounds $\|E_\lambda\|$ by $C(1+\|B^{\rm f}\|+h_j^2 n_j^2)$, proving (D15). No uniform (C1) estimate on the oscillating factors was assumed.

#### Evaluation of the change on the test

Write $\alpha_\lambda=k\,dd^c\log I_\lambda$ and $T^\lambda_{k,d}=(-k^2)^{-d}p_*\alpha_\lambda^{m+d}$. Since $\dot u_\lambda=-k F_j P_\lambda$, differentiation and fiber integration give

$$
 \begin{aligned}
 \langle T^1_{k,d}-T^0_{k,d},\eta\rangle
 &=(-1)^{d+1}\frac{m+d}{k^d}\binom{m+d-1}{r}\\
 &\quad\cdot\int_0^1\int_B F_j\,\mathbb E_\lambda[P_\lambda B_\lambda^r]\wedge dd^c\eta\,d\lambda .
 \end{aligned} \tag{D16}
$$

Indeed the derivative of the power is $(m+d)dd^c(\dot u_\lambda\alpha_\lambda^{m+d-1})$. This follows at fixed level by telescoping a difference quotient: the weight quotients converge uniformly to the continuous derivative on the compact projective bundle over the support, and the mixed products converge after a common local shift. The variation has compact base support so $dd^c$ moves to the test without a boundary term. The products give no mass to the nonordinary analytic set. Taking full vertical degree $m$ gives the probability, with the remaining $r$ factors equal to $k B_\lambda$ in the horizontal block. Together with $-k$ from the derivative this gives the coefficient in (D16).

Inserting (D15), the main term has positive overall sign since $(-1)^{d+1+r}=1$. By Hölder and the moment bounds all terms with an $E_\lambda$ have total absolute contribution at most

$$
 C h_j A_j^r(A_j^{-1}+h_j)=o(1) .
$$

Indeed $\|dd^c F_j\|\le C A_j$, $h_j^2 n_j^2=h_j A_j$, and $L_j^d(A_j^{-1}+h_j)\to0$ by (D10). In the main term (D9) and (D13) replace $\mathbb E_\lambda P_\lambda^d$ by $a_*^d/L_j^d$ with error $o(L_j^{-d})$, sufficient since $h_j A_j^r=O(L_j^d)$. Terms with a derivative on $g_0$ in $dd^c F_j$ are $O(A_j/n_j)$ and now cost $o(1)$. The remaining form and its $r$-th power are

$$
 A_j g_0\sum_{a,b'=1}^r(H_0)_{ab'}(n_j x)\,dx_a\wedge d^c x_{b'},\qquad
 (A_j g_0)^r r!\det H_0''(n_j x)\,\Xi .
$$

Here $H_0''$ is the real Hessian. The unsigned prefactor in (D16) tends to $V^d/r!$, and $\int_0^1\lambda^r d\lambda=1/d$. By periodic averaging in the $x$ coordinates the change tends to

$$
 \frac{(V a_*)^d}{d}\,\operatorname{avg}(H_0\det H_0'')
 \int_B g_0^d\,\Xi\wedge dd^c\eta . \tag{D17}
$$

The compact support of $g_0$ allows the local integrand to be extended by zero. The average is with normalized torus measure. For $r\ge2$ the Hessian is a sum of $r+1$ rank-one terms in the coordinate directions and the all-ones direction, each multiplied by minus its cosine. Any $r$ of the directions have squared determinant one. In the Cauchy–Binet expansion each product of $r$ cosines has independent uniform phases, so only multiplication by the omitted cosine in $H_0$ has nonzero average. The product of all $r+1$ cosines has average $2^{-r}$ by its exponential expansion. The result is $(-1)^r(r+1)2^{-r}$. For $r=1$ use $H_0=3+2\cos y$ directly to get $-2$. Thus (D17) is nonzero by the choice of coordinates and support, regardless of the rank of $\omega_t$.

#### Choosing the levels and preserving monotonicity

Choose successively $L_j>10R_{j-1}$ tending to infinity, then $h_j,n_j,A_j$ by (D10), then $R_j>3L_j$ meeting the depth threshold in (D13). Record the corresponding level threshold, valid for every larger $k$ at this fixed $R_j$. Start with a positive finite depth $R_0$ and take $L_1$ sufficiently large. We compare the perturbed endpoint of (D11) at depth $R_j$ with the unperturbed product at that same depth.

If $\kappa_k\to\infty$, take strictly increasing integers $k_j$ so large that **every** $k\ge k_j$ satisfies both the level threshold for $j$ and $\kappa_k\ge1+A_j$. Use the very same perturbed factor on all of $[k_j,k_{j+1})$. If $\kappa_k$ is only unbounded, choose strictly increasing $k_j$ beyond the respective thresholds with $\kappa_{k_j}\ge1+A_j$. Perturb only at $k_j$, and use the unperturbed product of depth $R_j$ for $k_j<k<k_{j+1}$. In both cases the initial finite levels can use the product at $R_0$. By (D12) these sequences satisfy the prescribed budget. There is no requirement that $R_j$ grow further with $k$ inside a block.

To check monotonicity, on the new perturbation support the preceding product is at most $C e^{-2(L_j-R_{j-1})}$ by the rational factor at the chosen cusp; a preceding perturbation only decreases it. There the new product has a uniform positive lower bound since $l<2L_j$, $R_j>3L_j$ and $F_j=O(h_j)$. Elsewhere the new factor is the unperturbed product at a larger depth, hence no smaller than the old one. Within a block the factor either stays fixed or increases when the perturbation is removed. Every compact set off the selected sections, including in node charts, eventually sees only unperturbed factors, which converge smoothly to one. The reference sequence in either arrangement converges by Section 2 since its minimum depth tends to infinity.

Thus an unbounded budget suffices to produce the nonzero change (D17) along a subsequence, disproving universal convergence in (D1) in these degrees. When $\kappa_k\to\infty$ the change holds along the entire sequence and gives a second finite limit, as needed for (D2). Together with (D8) and the sufficiency arguments, this proves both criteria. Failure of a guarantee for every sequence need not imply two distinct limits of convergent scalar pairings.

### 12. Removing constant-depth cutoffs at fixed order

Section 5 bounds the mass that can reach the stable boundary. We now compute the boundary part itself. Equal logarithmic depths give a well-defined current at each sufficiently large order. The choice of equal depths matters: even two fixed positive ratios can give different currents in degree two.

#### The limits and the boundary formula

Keep $B=\mathcal M_{g,n}$, $X=\overline{\mathcal M}_{g,n}$, $D=\dim X$ and $V=2g-2+n-\sum_i t_i>0$. Take $t_i\ge0$, $m_i=\lceil kt_i\rceil$, $J=\{i:m_i=0\}$ and $b=|J|>0$. Fix a sufficiently large $k$, in particular

$$
 k\ge2,\qquad N=k(2g-2+n)-\sum_i m_i,\qquad N-b\ge2g+1,\qquad m=N-g .
$$

Use $p_0=2/k$, $d^c=\mathrm i(\bar\partial-\partial)/(4\pi)$ and $dd^c=\mathrm i\partial\bar\partial/(2\pi)$. The full bundle $E=\pi_*\omega_{\log}^k(-\sum_i m_i x_i)$ on $B$ has rank $m+1$. By Section 3 the leading coefficients $a_j$ in the frames $(dz/z)^k$ at $j\in J$ map it onto $\mathcal O^b$ with kernel $E_+$ of rank $m-b+1$. Write $p:P=\mathbb P E\to B$ for the projection of lines, $i:Z=\mathbb P E_+\hookrightarrow P$ and $p_+=p\circ i$.

Use the fixed defining norms of Section 2, with $0<r_j^2\le1$ off the section and $r_j^2=1$ outside small disjoint marked neighborhoods separated from the node collars in stable charts. In a product disk $r_j^2=|z|^2 e^{u_j}$ with $u_j$ smooth. At each $j\in J$ take either factor

$$
 w_j=(r_j^2)^{1/(2R_j)}\qquad\text{or}\qquad
 w_j=\frac{r_j^2}{r_j^2+e^{-2R_j}},\qquad R_j\ge1 .
$$

The effective depths $R_j$ are **numbers**, not functions on the base. In the notation of Section 4 take $c_j=1$. Write $R=(R_j)_{j\in J}$ and let $\min_j R_j\to\infty$. With $I_R=\int_C(\prod_j w_j)|q|^{p_0}$, $\alpha_R=k\,dd^c\log I_R$ and $\alpha_+=k\,dd^c\log I_+$ for the uncut area on $E_+$, use the order of operations of Section 5:

$$
 T^R_{k,d}=(-k^2)^{-d}[p_*\alpha_R^{m+d}]_0,\qquad
 T^+_{k,d}=(-k^2)^{-d}[(p_+)_*\alpha_+^{m-b+d}]_0,\qquad 0\le d\le D .
$$

The subscript $0$ means extension by zero. Thus we take powers and integrate along the projective fibers over $B$ before extending, and only then remove the cutoffs.

Take the common smooth projective modification $f:Y\to X$ of Section 5, isomorphic over $B$. The common flag in Section 7 of the boundary theorem (K4) gives subbundles $E^+\subset E^0\subset f^*\mathcal H_k$ extending $E_+\subset E$, where $\mathcal H_k=\pi_*\omega_{\log}^k$ on the stable family. Put

$$
 M=\mathbb P E^0,\qquad \rho:M\longrightarrow Y\xrightarrow{f}X,\qquad
 M^\circ=\rho^{-1}B=P,\qquad F=M\setminus M^\circ,\qquad n_M=m+D .
$$

**Fixed-order assertion.** Along any path $R_j=R_j(L)$ of one real variable definable with parameters in $\mathbb R_{\mathrm{an},\exp}$, with $\min_j R_j(L)\to\infty$ as $L\to\infty$, every $[\alpha_R^h]_0$, $0\le h\le n_M$, has a weak limit on $M$. This includes all rays $R_j=\lambda_j L$ with fixed $\lambda_j>0$. Changing the factors or the fixed defining norms, or multiplying the individual depths by $1+o(1)$, preserves any existing limit. Without definability, every sequence with $\min_j R_j\to\infty$ has a subsequence giving weak limits and the formulas below simultaneously for all powers and tests.

Write $k^h\mathcal B_h$ for the part on $F$ of the limit in degree $h$. These are order-zero currents. For $b\le h\le n_M$ we have

$$
 \lim [\alpha_R^h]_0=[i_*\alpha_+^{h-b}]_0+k^h\mathcal B_h . \tag{B1}
$$

In particular on every smooth complementary test $\eta$ on $X$,

$$
 \lim\langle T^R_{k,d},\eta\rangle
 =\langle T^+_{k,d},\eta\rangle+(-1)^d k^{m-d}\mathcal B_{m+d}(\rho^*\eta). \tag{B2}
$$

Formulas (B8)–(B11) below compute $\mathcal B_h$ by integration on bounded real graphs and a finite recursion. They include concentrations over intersections and exceptional fibers, without subtracting the interior mass from a total or assuming $dd^c\eta=0$. The formula is analytic; it does not require the answer to be a sum of algebraic cycles.

In degree zero the result is always $1$. For $D\ge1$ let $A:E^0/E^+\to\mathcal O_Y^b$ be induced by the leading coefficients and $D_A=\operatorname{div}(\det A)$. In degree one there is a single limit for **all** independent rates:

$$
 \lim_{\min_j R_j\to\infty}T^R_{k,1}=T^+_{k,1}-k^{-2}f_*[D_A]. \tag{B3}
$$

We prove the general formula first, then the determinant identity and the failure of rate independence on the five-pointed sphere. We finish by taking the large-order limit.

#### Separating the divergent terms in the area

Work on a finite cover of $M$ by relatively compact coordinate boxes with slightly larger charts available. On orbifolds work on local covers and divide integrals by the group orders. In a box with coordinate $z$ choose a nonvanishing holomorphic representative $q$ of the tautological line. Its coefficients in relative log frames are holomorphic on the pulled-back stable family. Use the smoothing parameters $s_e$ of the nodes in the corresponding stable chart and $l_e=-\log|s_e|^2>1$ on the open part. Pullbacks are implicit. Multiply each rational factor by $1+e^{-2R_j}$, a constant that does not affect curvature. We use this normalization in $I_R$ from now on, so every factor is exactly one off its marked neighborhood.

There are holomorphic functions $h_e$ and a continuous real function $A_0(z)$ on the box, independent of the depths, such that

$$
 \begin{aligned}
 W_j&=2\pi R_j|a_j|^{p_0},\qquad W_e=\pi l_e|h_e|^{p_0},\\
 I_R&=A_0+\sum_j W_j+\sum_e W_e
       +o(1)+O\Big(\sum_j|a_j|^{p_0}\Big).
 \end{aligned} \tag{B4}
$$

The errors are uniform on the intersection of a smaller closed box with $M^\circ$, with no condition on relative rates, including the rates of the nodes. The finite part $A_0$ need not be positive. Here is a construction.

At a cusp, in a curve coordinate $\zeta$, subtract $|a_j|^{p_0}$ from $|a_j+\zeta g|^{p_0}$. The difference is bounded in absolute value by $C|\zeta|^{p_0}$, integrable for $d\log|\zeta|\,d\theta$. Its unweighted integral goes into $A_0$; removing the factor there costs $o(1)$ by uniform domination and convergence away from the center. The cut logarithmic area multiplying the constant is $2\pi R_j+O(1)$, by integrating the exponential for the power factor and bounding $r_j^2$ between two constant multiples of $|\zeta|^2$ for the rational one. The transition outside the disk costs $o(1)$. At the positive orders the log coefficient vanishes at least to order one, also at the boundary by closure of the jet conditions.

In a node box $xy=s_e$ use the frame $(dx/x)^k$. Lift the coefficient locally to a holomorphic function of $x,y,z$ and expand. The diagonal terms $x^\nu y^\nu=s_e^\nu$ sum to $h_e(z)$, the Laurent constant on the annulus. The rest has the form $xg_1+yg_2$ with bounded coefficients after shrinking. For end radii $r_0$ the constant contributes $2\pi\log(r_0^2/|s_e|)|h_e|^{p_0}$; after removing $W_e$ put the bounded constant multiple of $|h_e|^{p_0}$ into $A_0$. The difference of the area densities in the log frame is bounded by $C(|x|^{p_0}+|y|^{p_0})$. Integrate in $x$ on $|x|\ge|y|$ and in $y$ on the other half. Domination at the two ends gives a continuous integral up to $s_e=0$. The collars are disjoint. The remaining thick pieces, with the disk and collar rims trivialized in smooth families, give ordinary continuous integrals. This proves (B4).

There is also a uniform lower bound $I_R\ge c>0$ on smaller boxes. A nonzero stable vector is nonzero on a thick open set of at least one component, where the factors have a uniform positive lower bound. Use continuity there and compactness. In what follows $i$ as a summation index ranges over the disjoint sets of cusp and node terms. Set

$$
 u=\log\Big(1+\sum_i W_i\Big),\qquad x_0=e^{-u},\qquad \xi_i=x_0 W_i,\qquad
 \phi=\log I_R,\qquad B_0=dd^c u,\qquad B_1=dd^c\phi=\alpha_R/k .
$$

All depend on $R$. By (B4) and the lower bound, $c\le x_0 I_R\le C$ after adjusting constants, and $x_0\sum_j|a_j|^{p_0}\le C/\min_j R_j$. Thus for sufficiently small fixed $c_0>0$,

$$
 \phi-u=g_0(z,x_0)+o(1),\qquad
 g_0(z,x)=\log\max\{c_0,1+(A_0(z)-1)x\},\qquad 0\le x\le1 . \tag{B5}
$$

This is a uniform approximation of the **difference of potentials**. We need no approximation of its derivatives. All the area data not in the $W_i$ now enter through a fixed continuous multiplier.

#### Uniform mixed masses on the modification

Take $H,\tau,\Lambda=H-c_*dd^c\tau$ as in Section 5 and K4 (9.1). On $M^\circ$ use

$$
 \Theta=\Omega_M+\rho^*\Lambda
$$

with $\Omega_M$ a smooth Kähler form on $M$. In particular $\tau=\sum_e\log l_e+O(1)$ near the boundary and $|d\tau|_\Theta+|dd^c\tau|_\Theta\le C$. The smooth summand controls the exceptional directions as well. If the boundary is empty we can take $\tau=1$.

Put $B_2=dd^c\log(1+e^u)$. On each smaller box, $B_i+C\Theta\ge0$ for $i=0,1,2$, and every mixed product of these positive currents and $\Theta$ of total power $n_M$ has bounded mass on the open part of the box, uniformly in the depths. Constants in this local assertion may depend on $k$ and the boxes.

Indeed the lower bound for $B_1$ is (C6) of K4, as used for the two types of factors in Section 5. For $B_0,B_2$ use the nonnegative variance in the Hessian of a log sum and $dd^c\log l_e\ge-C\Lambda$, then removability across the analytic zero sets by continuity on $M^\circ$. We use the continuous-potential products of the smooth-family theorem (D2, before (6.4)), after adding smooth local shifts on this open set.

For the mass bound we globalize the two auxiliary weights. Both $u$ and $\log(1+e^u)$ differ from $\phi$ by uniformly bounded amounts on a larger box. In the same local frame add to each a fixed smooth function, constant on the smaller box, making the resulting weight larger than $\phi$ there and smaller than $\phi$ near the rim of the larger box. Take the maximum with $\phi$ and use $\phi$ outside. These are global continuous weights on $M^\circ$ with the transition rule of $k^{-1}\log\|q\|^2$, and the lower bounds persist after increasing $C$. On a stabilizer chart one can work in an invariant neighborhood and average the resulting weights over its finite group. After the shift the average dominates the desired positive branch divided by the group order, with positive difference, which suffices also in mixed products.

Write $\widetilde B_i$ for the global versions and $B_*=k^{-1}dd^c\log\|q\|^2$ for a smooth comparison curvature on $M$. Set

$$
 W=\sum_{i=0}^2(\widetilde B_i+C\Theta)+\Theta,\qquad
 V_*=3B_*+(3C+1)(\Omega_M+\rho^*H).
$$

Increase $C$ so $V_*$ is strictly positive. We have $W=V_*+dd^c v$ with $|v|=O_R(1+\tau)$ at each **fixed** depth vector, by (B4), the thick-part bound and the gluing. For a smooth norm of the reduced boundary divisor put $L_\partial=-\log\|s_{\partial X}\|^2$. Then $1+\tau=o(L_\partial)$ and $dd^c L_\partial$ on the open set is the restriction of a smooth curvature $\Theta_\partial$. For small $\epsilon>0$ the smooth form $V_\epsilon=V_*+\epsilon\Theta_\partial$ is positive, and $\epsilon L_\partial-v\to+\infty$ off compact subsets of $M^\circ$.

The one-sided comparison used for K4 (9.5) gives $\int_{M^\circ}W^{n_M}\le\int_M V_\epsilon^{n_M}$. Indeed $V_*+dd^c\max\{v,\epsilon L_\partial-T\}$ is positive, equals $V_\epsilon$ off a compact set and equals $W$ on any prescribed compact set for $T$ large enough. Its top integral equals that of $V_\epsilon$ by telescoping and Stokes for the compactly supported potential difference. Exhaust the open set. Without boundary use compact Stokes directly. Only $T$, not the resulting bound, need depend on the depths. Expanding the positive top power proves the assertion. The same argument works with any fixed finite number of actual cutoff weights, with the uncut weight on $\mathbb P E^+$, or with just $\Theta_Y=\Omega_Y+f^*\Lambda$ on $f^{-1}B$ for a smooth Kähler form $\Omega_Y$ on $Y$.

#### A test algebra and integration by parts

Use symbols $x,U,V_1,B_0$ which evaluate to $x_0,du,d^c u,dd^c u$, respectively. Let $Q$ be a finite sum of monomials

$$
 \theta\wedge B_0^s\,x^a U^\epsilon\wedge V_1^\delta,\qquad
 s,a\in\mathbb Z_{\ge0},\quad \epsilon,\delta\in\{0,1\},\qquad
 a\ge1\ \text{if }\epsilon+\delta>0 . \tag{B6}
$$

Here $\theta$ is a smooth compactly supported form on the entire box, possibly meeting $F$. Omit zeroth powers. Use the graded Leibniz rules with

$$
 dx=-xU,\quad d^cx=-xV_1,\quad dV_1=B_0,\quad d^cU=-B_0,\quad
 dU=d^cV_1=dB_0=d^cB_0=0 .
$$

In particular $dQ,d^cQ,dd^cQ$ stay in the algebra. We also allow an outside continuous multiplier $G(z,x)$ on the closed box times $[0,1]$. We never differentiate it.

Write $Q_R$ for the evaluated expression. For $2h+\deg Q=2n_M$ the integrals

$$
 \int_{M^\circ} B_1^h\wedge Q_R\,G(z,x_0)
$$

are uniformly bounded in absolute variation, by $C\|\theta\|_\infty\|G\|_\infty$ for each monomial. With no first derivatives this follows by expanding in the positive shifted factors. For first derivatives use

$$
 B_2=w B_0+w(1-w)du\wedge d^c u,\qquad
 w=(1+x_0)^{-1},\qquad w(1-w)\ge x_0/4 .
$$

Thus $x_0du\wedge d^c u\le4(B_2+C\Theta)$. With just one derivative use Cauchy–Schwarz against each remaining positive mixed product: $x_0\le\sqrt{x_0}$, and the two squared terms cost respectively $x_0du\wedge d^c u$ and one additional $\Theta$. The estimates apply as well to test factors of bounded $\Theta$-norm.

For $h\ge1$ we claim that, integrating over the open part,

$$
 \int B_1^h\wedge Q_R
 =\int B_1^{h-1}\wedge(B_0 Q)_R
 +\int (\phi-u)B_1^{h-1}\wedge(dd^c Q)_R . \tag{B7}
$$

First take support compact in $M^\circ$ and use $B_1-B_0=dd^c(\phi-u)$. To justify this across zeros of the holomorphic coefficients, omit identically zero terms and replace each $|f_i|^{p_0}$ in $u$ by $(|f_i|^2+\varepsilon)^{1/k}$, where $f_i=a_j$ or $h_e$. Make the corresponding replacements in the auxiliary forms, in $x_0$ and in the potential difference. The tests are now smooth and $B_1$ only needs continuous potentials. At fixed depths the auxiliary potentials converge uniformly on interior compact sets with common lower curvature bounds. Their shifted mixed products with the actual factors converge weakly, and the limiting positive products give no mass to the analytic zero sets. The estimates for first derivatives hold also for the regularizations. Hence their dominating measures give arbitrarily small limiting mass in sufficiently small closed neighborhoods of these sets; outside the neighborhoods the auxiliary factors converge smoothly. This proves (B7) there and justifies computing on the common ordinary locus.

Take $\chi_T=\chi(\tau/T)$ with $\chi$ smooth, equal to one up to $1$ and zero from $2$ on, and extend $\chi_T$ by zero near $F$. Its first derivatives and $dd^c\chi_T$ have $\Theta$-norm $O(1/T)$. Apply the identity to $\chi_T Q$. Derivatives falling on $\chi_T$ cost altogether $O_Q(1/T)$, uniformly in the depths, by the estimates just proved for $Q,dQ,d^cQ$ and the boundedness of $\phi-u$. Sending $T$ to infinity proves (B7) on the whole box. By subtraction, **inserting $1-\chi_T$ in all three integrals** also gives (B7) up to a uniform $O_Q(1/T)$. This last estimate will allow the recursion to be restricted to the boundary.

#### Initial integrals on bounded real graphs

For $h=0$ the integrals contain no actual curvature factors. Take $2n_M$ oriented real coordinates $z$ on the box. Delete $F$ and the zero sets of the nonidentically zero $f_i$; omit identically zero terms and their phases throughout. On the remainder use the graph

$$
 \mathcal Y_R(z)=\big(z,x_0,(\xi_i)_i,(\lambda_e=1/l_e)_e,
       (\sigma_f=f/|f|)_{f\in\{f_i,s_e\}}\big). \tag{B8}
$$

Keep the smoothing parameters' phases even when a node coefficient is omitted. Use real and imaginary parts for the circle coordinates and put $d\arg\sigma=v\,dw-w\,dv$ for $\sigma=(v,w)$. The graph lies in a fixed bounded box. The following identities are pullbacks from its ambient coordinates:

$$
 \begin{aligned}
 L_e&=d^c l_e=-\tfrac1{2\pi}d\arg\sigma_{s_e},\\
 P_i&=d^c\log W_i=\tfrac{p_0}{4\pi}d\arg\sigma_{f_i}
                 +\sum_e\mathbf 1_{\{i=e\}}\lambda_e L_e,\\
 V_1&=\sum_i\xi_i P_i,\qquad x^a U=-x^{a-1}dx\quad(a\ge1),\\
 B_0&=\sum_i d\xi_i\wedge P_i+\sum_e\xi_e\,d\lambda_e\wedge L_e .
 \end{aligned} \tag{B9}
$$

In particular no unbounded coefficient remains. The last term records $dd^c\log l_e$; treating a collar length as constant would lose it. The condition on $a$ in (B6) prevents an unweighted $U$.

For a top-degree $GQ$ expand by (B9) as $\sum_I c_I(y)\,dy_I$ in the ambient real coordinates $y$, with $I$ increasing of length $2n_M$ and $c_I$ continuous on the relevant compact box. For a value $v$ of the coordinate projection $z\mapsto\mathcal Y_{R,I}(z)$ enumerate all its **regular** inverse images in lexicographic order. Write $y_{I\nu}(R,v)$ for the full graph points and $\epsilon_{I\nu}(R,v)$ for the signs of the real Jacobians. Pad missing entries with a fixed dummy point and sign zero. Denote the limits of these bounded data along the path by $y^*_{I\nu}(v),\epsilon^*_{I\nu}(v)$, and the original box coordinate of a graph point by $z(y)$. The boundary initial value is

$$
 \mathcal L_0^\partial(GQ)=\sum_{I,\nu}\int
 \mathbf 1_{\{z(y^*_{I\nu}(v))\in F\}}\,
 \epsilon^*_{I\nu}(v)c_I(y^*_{I\nu}(v))\,dv . \tag{B10}
$$

Integrate over the corresponding fixed bounded real boxes. Dropping the indicator defines $\mathcal L_0$. The indicator is applied **after** taking limits. The projected limit may be on a higher-codimension center of degeneration of the leading map, not just at a general point of a boundary divisor.

For o-minimality of $\mathbb R_{\mathrm{an},\exp}$ we use van den Dries–Macintyre–Marker, Corollary 5.13. They credit an earlier proof to van den Dries–Miller. For one-variable monotonicity, cell decomposition and uniform finiteness we use Forey, Theorem 4.1, Corollary 4.2 and Theorem 4.12. On the smaller boxes the holomorphic data are restricted real analytic, and logarithm is the inverse of exponential. Thus (B8), its domain, the Jacobians and the regular inverse-image relations are definable in a single family with free parameters $R_j\ge1$. This does not require definability of an area integral, a defining norm or a test.

Each regular fiber is discrete and hence finite by cell decomposition. Uniform finiteness for a single real fiber coordinate applied to the successive coordinate projections gives a bound independent of $R,v$. The padded enumeration is definable. The real change of variables formula with absolute Jacobian first gives integrability by this bound; restoring orientation gives the exact finite-depth integral by (B10) without the indicator and with the finite-depth data. Critical points contribute zero to the corresponding pulled-back top form, even at a value also having regular preimages. Along a definable path, for each fixed $v$ all padded coordinates and signs have limits by boundedness and one-variable monotonicity. Bounded convergence gives $\mathcal L_0$ and, by varying $G$, weak convergence of the coefficient measures lifted to $(z,x_0)$. Restricting these limit measures to $z\in F$ gives exactly (B10). Compact support in the box removes contributions at its rim.

For an arbitrary sequence of depth vectors a single subsequence suffices for almost everywhere convergence of all these inverse data. Indeed, view each padded coordinate and sign as a bounded function of $v$. Fixing all but one coordinate of $v$, the number of monotone intervals and exceptional points is uniformly bounded. To see this, separate the definable open sets of points of local continuous strict increase, local continuous strict decrease and local constancy along the axis. Their complement on each line is finite by monotonicity, uniformly so by uniform finiteness. Each complementary interval to this finite set has just one of the three behaviors. Thus the variation along each axis is uniformly bounded. On a rectangular grid of mesh at most $\delta$, interval averaging in one coordinate costs $O(\delta)$ in $L^1$, by summing interval lengths times variations and integrating in the other variables. Successive averaging operators are $L^1$ contractions, so the grid averages have the same error bound. At each fixed mesh they form a bounded finite-dimensional family. This proves $L^1$ precompactness and hence allows almost everywhere subsequential convergence. There are only finitely many boxes, projections and entries. The common extraction is independent of the tests and can also be made inside any already convergent current subsequence.

#### Boundary recursion and gluing

For $1\le h\le n_M$, $\deg Q=2(n_M-h)$, use the recursion and assembly rule

$$
 \begin{aligned}
 \mathcal L_h^\partial(Q)&=\mathcal L_{h-1}^\partial(B_0 Q)
           +\mathcal L_{h-1}^\partial\big(g_0(z,x)\,dd^cQ\big),\\
 \mathcal B_h(\zeta)&=\sum_{\text{boxes }U}\mathcal L_{h,U}^\partial(\zeta_U) .
 \end{aligned} \tag{B11}
$$

Here $\zeta_U$ are the pieces of a smooth test on $M$ under a partition of unity, with the orbifold integration convention. The assembly rule applies also at $h=0$. Use the same recursion without $\partial$ for $\mathcal L_h$. At each level first use (B6), then extend in the sup norm of the coefficient of each monomial to allow $G$. In particular the second term uses the continuous extension at the **preceding** level.

We verify these rules by induction along the path or the extracted subsequence. For the full measures we prove

$$
 \mathcal L_h(GQ)=\lim\int B_1^h\wedge Q_R\,G(z,x_0).
$$

The case $h=0$ was just proved. On (B6) substitute (B5) into (B7); the integrated error is $o(1)$ by the variation estimates. The two terms on the right now have limits at level $h-1$. This gives the recursion for $\mathcal L_h$ and inherits the order-zero bound from the left side of (B7). Uniform approximation by polynomials in $x$ with smooth $z$ coefficients proves the claimed extension and convergence of the coefficient measures on $(z,x_0)$. No bounds on derivatives of the approximations are needed.

To restrict these measures to $z\in F$, insert $1-\chi_T$ in (B7). At fixed $T$ take the depth limit using the full measure convergence, with error $O_Q(1/T)$. Now send $T$ to infinity. The multiplier tends pointwise to $\mathbf 1_F$ and the limiting measures have finite variation. Bounded convergence gives the first line of (B11), and restriction preserves the bounds needed for continuous extension. A general integration by parts identity could not simply be restricted to a closed set. Here the uniform estimates for derivatives of $\chi_T$ are essential; no product of a boundary current with $\Lambda$ is used.

Taking $Q=\zeta_U$ proves convergence of $[B_1^h]_0$ and identifies its boundary part. The zero extensions are closed: test closedness on the open part using $\chi_T$; the terms with $d\chi_T$ cost $O(1/T)$ by the mixed mass bound. The same proof, first passing to the limit for fixed $T$, gives closedness of the zero extension of the interior limit. For $h\ge b$ that interior limit for $\alpha_R^h$ is $i_*\alpha_+^{h-b}$ by (R1). In Section 4 the exceptional source term supported over $q_+=0$ drops out in this range because its restricted weight for constant depths comes from $\mathbb P^{b-1}$. We do not drop such a term by a support argument for $h<b$; the full recursion works in those degrees too.

Multiplying back by $k^h$ proves (B1). Since $\rho$ is proper and $\rho^{-1}(X\setminus B)=F$, the two parts push forward separately. Taking $h=m+d$ gives (B2), with $(-k^2)^{-d}k^{m+d}=(-1)^d k^{m-d}$. In particular no condition $m-b\ge D$ is needed for this application of (R1). On the same model the answer is independent of local representatives, boxes and partitions. Further common modifications do not change the pushforward, since at finite depths the currents agree over $B$ and their zero extensions push forward to the same current.

#### Stability under changes of cutoff

For two sets of choices with $R'_j/R_j\to1$ at every cusp, use the same small disks and collars in (B4). The change in the leading cusp sum divided by $1+\sum_i W_i$ is at most $\max_j|R'_j/R_j-1|$. The two finite parts can be taken identical: on common disks subtract the same constants, and on the remaining marked annuli use the unweighted limit. The other errors tend to zero after division, by the estimate preceding (B5). Thus $\|\phi'-\phi\|_\infty=o(1)$ on $M^\circ$, also for changes of type and fixed defining norm. Here the rational normalizing constants avoid relative errors from other disks. If a defining norm is not already one off the smaller marked neighborhoods, compare first with one that is. Outside the common disks the factors have ratio $1+o(1)$ uniformly, so the error there is $o(1)$ times the comparison area, not necessarily an absolute $o(1)$ on a long collar. This gives the same log estimate.

Telescope the two powers, writing their difference as $dd^c$ of the potential difference times the mixed sum. Insert $\chi_T$, integrate by parts and let $T\to\infty$. The mixed bound for the two weights gives, for every fixed smooth $\zeta$,

$$
 \left|\int_{M^\circ}\big((B'_1)^h-B_1^h\big)\wedge\zeta\right|
 \le C_{h,\zeta}\|\phi'-\phi\|_\infty .
$$

This proves the stability assertion. In particular, if $R_j/L\to\lambda_j>0$ for all $j$, the fixed ray suffices for the computation even if the actual path is not definable.

#### The determinant in degree one

Suppose $D\ge1$. We prove (B3) directly, without any hypothesis on the path. The leading coefficients on the stable family vanish on $E^+$ by closure. Thus $A$ is a holomorphic map between bundles of rank $b$, invertible over $B$ but not assumed invertible on the boundary. Split $E^0$ locally on $Y$ and use holomorphic frames so a vector has coordinates $(q_+,z')$ and its leading coefficients are $Az'$.

For continuous weights semipositive on the projective $m$-dimensional fiber use the energy

$$
 \mathcal E_m(a,b')=\sum_{j=0}^m\int_{\mathbb P^m}
 (a-b')(dd^c a)^j(dd^c b')^{m-j} .
$$

Take $b'=\log\|(q_+,z')\|^2$ in the Euclidean norm of these coordinates, $a=k\log I_R$ and $v_R=\mathcal E_m(a,b')$. The energy is additive in successive changes and bounded in absolute value by $(m+1)\|a-b'\|_\infty$, by fiberwise integration by parts and the fact that every mixed top power has mass one. Telescoping the two curvature powers on the total space and pushing forward gives $dd^c v_R=p_*\alpha_R^{m+1}$ over $B$, since $(dd^c b')^{m+1}=0$ in this trivialization. These are the continuous-weight identities used in D2 (7.1), (7.3).

The same identity holds on the chart of $Y$ with the locally integrable extension of $v_R$ and the zero extension of the right side. Indeed $|v_R|\le C_R(1+\tau)$ by the area bounds at fixed depths. The right side has finite variation by the mixed mass bound. The function $\tau$ is locally integrable for smooth volume, being bounded by a constant plus the absolute log of a local holomorphic boundary equation. In integration by parts for $dd^c$ insert $\chi_T$ on $Y$. Its differentiated terms have $\Theta_Y$-norm $O(1/T)$ on $T\le\tau\le2T$, canceling the growth $O_R(T)$ of $v_R$ there. The remaining bound is a constant at that level times the tail integral of $\Theta_Y^D$, which tends to zero. This argument will also apply to an energy with bound $O(1+\tau)$ and the uncut pushforward on $\mathbb P E^+$.

For $G\in\mathrm{GL}_{m+1}(\mathbb C)$ we have $\mathcal E_m(G^*b',b')=\log|\det G|^2$. Additivity and change of variables make the left side a continuous homomorphism to $\mathbb R$. It vanishes on unitary matrices; on positive diagonal matrices permutation symmetry and the value on scalars determine it, giving the identity by singular value decomposition. Now put

$$
 L=\operatorname{diag}\big((2\pi R_j)^{k/2}\big)_{j\in J},\qquad
 G(q_+,z')=(q_+,LAz'),\qquad \widetilde a_R=a\circ G^{-1} .
$$

Since $a=G^*\widetilde a_R$, over $B$ we obtain

$$
 v_R-k\sum_j\log(2\pi R_j)
 =\log|\det A|^2+\mathcal E_m(\widetilde a_R,b'). \tag{B12}
$$

In the new Euclidean coordinates $(q_+,y)$ with $y=LAz'$, the last term tends locally uniformly over $B$ to

$$
 v_0=\mathcal E_m\left(k\log\Big(I_+(q_+)+\sum_j |y_j|^{p_0}\Big),b'\right)
$$

by the rescaling in Section 4. On a whole smaller chart of $Y$ the absolute value of that energy term in (B12) is bounded by

$$
 C\big(1+\tau+\big|\log|\det A|\big|\big).
$$

In fact, on $\|(q_+,y)\|=1$, the two-sided comparison following (B4), extended by homogeneity, bounds the rescaled area below by $c(\|q_+\|^{p_0}+\sum_j |y_j|^{p_0})$. The upper bound is $C(1+\sum_e l_e)(1+\|A^{-1}\|^{p_0})$; use the cofactor formula and take logarithms. This gives a locally integrable majorant, so (B12) converges in $L^1_{\mathrm{loc}}(Y)$ after the indicated subtraction. The limit energy itself satisfies the better bound $|v_0|\le C(1+\tau)$ by the thick-part lower bound and the collar upper bound on the kernel bundle alone, without $A^{-1}$.

By (R1) and (B12), $dd^c v_0=(p_+)_*\alpha_+^{m-b+1}$ over $B$, since $\det A$ is nonvanishing there. The better bound on $v_0$ gives the zero extension of this identity on $Y$ by the preceding cutoff argument. Thus the only additional term after taking $dd^c$ in (B12) is $[D_A]$ by Poincaré–Lelong. Pushing by $f$ and multiplying by $-k^{-2}$ proves (B3). In degree zero the fiber hyperplane mass one gives the assertion directly.

#### Two orders of vanishing on a five-pointed sphere

We now compute the degree-two defect on an open boundary chart. Take $g=0,n=5$ and

$$
 (t_1,t_2,t_3,t_4,t_5)=(0,0,9/4,1/8,1/8),\qquad
 a=m_3-2k,\qquad m=N=3k-m_3-m_4-m_5 .
$$

Here $V=1/2$, $D=b=2$, and $0<a<k$, $m\ge3$ for every sufficiently large fixed $k$. Near $\Delta_{123}$ put the five marks at

$$
 0,\quad s,\quad cs,\quad 1,\quad\infty
$$

with $s$ near zero and $c$ near $1/2$. These are stable coordinates: in $w=z/s$ the tail has marks $0,1,c$ and node $\infty$, and the main component has its three special points fixed. The node parameters $x=z,y=s/z$ satisfy $xy=s$. There is no stabilizer factor. Take the two cutoff neighborhoods in the thick part of the tail, away from the main component.

Using $P$ here for a polynomial, the full bundle is given by

$$
 q_P=P(z)\frac{(z-cs)^{m_3-k}(z-1)^{m_4-k}}{z^k(z-s)^k}(dz)^k,
 \qquad \deg P\le m . \tag{B13}
$$

Indeed the order at infinity is $2k-m_3-m_4-\deg P$, so its required lower bound is exactly the degree constraint. The log coefficient in the node frame $(dx/x)^k$ is

$$
 x^a P(x)(1-cy)^{m_3-k}(x-1)^{m_4-k}(1-y)^{-k}. \tag{B14}
$$

On the tail the differential is

$$
 s^a P(sw)\frac{(w-c)^{m_3-k}(sw-1)^{m_4-k}}{w^k(w-1)^k}(dw)^k .
$$

Thus (B13) extends holomorphically in the stable log bundle. At $s=0$ it vanishes on the tail but the $m+1$ vectors are still independent on the main component, giving the extended subbundle on this chart.

Write $P_i$ for polynomial coefficients and take the invertible holomorphic coordinates

$$
 u=P(0),\qquad v=(P(s)-P(0))/s,\qquad w'=(P_2,\ldots,P_m),
$$

using the extended difference quotient $v=P_1+\sum_{i=2}^m P_i s^{i-1}$. The leading coefficients are

$$
 a_1=s^a A_1(c)u,\qquad a_2=s^a A_2(s,c)(u+s v), \tag{B15}
$$

where

$$
 A_1(c)=(-c)^{m_3-k}(-1)^{m_4-k}(-1)^{-k},\qquad
 A_2(s,c)=(1-c)^{m_3-k}(s-1)^{m_4-k}
$$

are units. The extended kernel is $u=v=0$. After the common factor $s^a$ is removed the rows still coincide up to units at $s=0$; the second independent direction appears at order $a+1$. In particular the determinant has order $2a+1$.

#### A continuous shift on this chart

Let $I_0(P)$ be the finite area on the central main component of $P(z)z^{a-k}(z-1)^{m_4-k}(dz)^k$. It is positive on nonzero vectors and independent of $c$. By (B14) the collar area in $|x|<r$ is at most $C\|P\|^{p_0}r^{ap_0}$. Thus we may keep the entire collar integral in the continuous finite part instead of separating a node term. Denote by $J_0(s,c,P)$ the finite part subtracting constants only in the two cusp disks as in (B4). It is absolutely homogeneous of degree $p_0$ and $J_0(0,c,P)=I_0(P)$. Shrink the base chart so $J_0\ge c_1\|P\|^{p_0}$. At each finite depth the normalized area also extends continuously to $s=0$ with value $I_0(P)$: the thick tail has the area factor $|s|^{ap_0}$, its marked integrals are finite at these depths, and the collar satisfies the preceding estimate.

In this chart we have a continuous shift independent of the depths:

$$
 \psi=C\big(|s|^{a/k}+|s|^2+|c|^2\big),\qquad \alpha_R+dd^c\psi\ge0 . \tag{B16}
$$

Indeed the log-area variation in Section 4 and K4 (C4) bounds the negative part for any vertical variation by the expectation of the squared Beltrami coefficient and the negative part of the log cutoff Levi form, with respect to normalized cut area and up to the fixed factor $k$. Lift at fixed $x$ on the main component and fixed $w$ on the tail, using product lifts at the marks. Interpolate by a fixed smooth profile on $|x|\asymp |s|^{1/2}$. For $s$ variation the fixed-$w$ lift has vertical component $x/s$ in the $x$ coordinate. The spatial derivative of the profile is $O(1/|x|)$, so the Beltrami coefficient there is $O(|\dot s|/|s|)$. Elsewhere on the collar the lifts are holomorphic in the fiber. Adjustments on the thick pieces, including for the $c$ variation, have bounded cost.

The interpolation annulus has bounded logarithmic width, no cutoff factor and probability at most $C|s|^{a/k}$ by (B14) and the thick-part lower bound. Both log factors have uniform Levi lower bounds in the marked product lifts, and the transitions on the thick pieces are bounded. The negative part therefore costs at most

$$
 C\big((1+|s|^{-2+a/k})|\dot s|^2+|\dot c|^2\big).
$$

Since $\partial_s\partial_{\bar s}|s|^{a/k}=(a/(2k))^2|s|^{-2+a/k}$ off zero, this proves (B16) on the ordinary open set and then by continuity and removability across the nonordinary locus and $s=0$. At each finite depth the continuous shifted products, including mixed factors of $dd^c\psi$, give no mass to $s=0$. Expanding to remove the shift thus gives exactly the required zero extensions. The general Poincaré shift alone would not justify this step.

#### The three components of a complex graph

First suppose $R_2/R_1\to\lambda$ with $0\le\lambda<\infty$, still with both depths tending to infinity. Put $L_j=(2\pi R_j)^{k/2}$ and $\mu=L_2/L_1\to\lambda^{k/2}$. In the base chart times $\mathbb P^{m+2}$ with homogeneous coordinates $[P,Y_1,Y_2]$ take the graph $\Gamma_L$ given by $Y_j=L_j a_j$. Use the holomorphic changes

$$
 Y'_1=Y_1/A_1,\qquad Y'_2=Y_2/A_2-\mu Y_1/A_1 .
$$

They and their inverses converge smoothly to invertible changes, even for $\lambda=0$. In these coordinates the equations are

$$
 Y'_1=L_1 s^a u,\qquad Y'_2=L_2 s^{a+1}v,\qquad uY'_2=\mu s vY'_1 .
$$

In the limiting coordinates we claim

$$
 [\Gamma_L]\longrightarrow[\mathcal H]+a[\mathcal I]+(a+1)[\mathcal J],\qquad
 \begin{cases}
 \mathcal H:\ u=v=0,\\
 \mathcal I:\ s=0,\ Y'_2=0,\\
 \mathcal J:\ s=0,\ u=0 .
 \end{cases} \tag{B17}
$$

The graph currents have locally bounded masses. In bounded affine charts project onto each set of $2(m+2)$ real coordinates. The regular inverse counts are uniformly bounded as in (B10), now with the two free parameters $L_j$. Change of variables bounds the absolute integrals of all coordinate volume elements and hence the graph volumes. Any limit is positive and closed. Off $s=0$ solving for $u,v$ gives multiplicity one on $\mathcal H$. On $s=0$ the last equation confines the support to $\mathcal I\cup\mathcal J$. Near a point of $\mathcal I$ with $uY'_1\ne0$ solve

$$
 s^a=Y'_1/(L_1u),\qquad Y'_2=\mu s vY'_1/u .
$$

There are $a$ locally smoothly converging sheets. Near a point of $\mathcal J$ with $vY'_2\ne0$ solve

$$
 s^{a+1}=Y'_2/(L_2 v),\qquad u=\mu s vY'_1/Y'_2 .
$$

There are $a+1$ sheets. After subtracting the three indicated currents a closed order-zero current could remain only on an analytic set of complex dimension less than $m+2$. On a smooth stratum the normal coordinates and their conjugates annihilate it, hence by closedness so do their differentials under exterior multiplication. It acts only on restrictions of tests there, which vanish by dimension. Descending to the lower strata gives zero. This proves (B17).

#### Taking powers on the graph and distinguishing the rays

In the original homogeneous coordinates, $k\log I_R$ on the graph is uniformly approximated in compact local frames by the continuous ambient weight

$$
 \Phi=k\log\big(J_0(s,c,P)+|Y_1|^{p_0}+|Y_2|^{p_0}\big). \tag{B18}
$$

Indeed, on $\|(P,Y)\|=1$ the error in the area by (B4) is at most $o(1)\|P\|^{p_0}+C\sum_j |Y_j|^{p_0}/R_j$, and the argument of the log in (B18) has a uniform positive lower bound. This includes directions tending to $P=0$. Unit representatives serve only for the estimate; use holomorphic representatives to take curvature.

Starting with the graph currents, multiply by the continuous shifted potential $k\log I_R+\psi$ on each graph and apply $dd^c$ recursively. If the previous positive currents converge, their local masses are bounded. By (B18) one may replace the multiplier by $\Phi+\psi$ with vanishing error and then approximate this fixed continuous multiplier by smooth functions. This proves convergence of the products before applying $dd^c$, and thus at the next step. The same holds for mixed factors of $dd^c\psi$. On each smooth component in (B17), the restriction of $\Phi+\psi$ is plurisubharmonic: the first step gives positivity off the other components, and continuity gives removability across the intersections. Thus the limit products are the continuous-potential products on the components with the indicated multiplicities. Expand to remove $dd^c\psi$. No transverse positivity of $\Phi$ on the ambient space was assumed.

Take power $m+2$ and project to the base. The $\mathcal H$ product gives no mass to its subset $s=0$ and its interior contribution is the kernel term by (R1). On $\mathcal J$, in the original coordinates the fiber is the $\mathbb P^{m+1}$ given by $u=0$, and the weight $k\log(I_0(P)+|Y_1|^{p_0}+|Y_2|^{p_0})$ is independent of $c$. Its top power is zero. On $\mathcal I$, with $y'=Y'_1$, the weight is

$$
 b_c=k\log\big(I_0(P)+Q_\lambda(c)|y'|^{p_0}\big),\qquad
 Q_\lambda(c)=|c|^{p_0(m_3-k)}+\lambda|1-c|^{p_0(m_3-k)} .
$$

The top power pushes along $\mathbb P^{m+1}$ to $k\,dd^c\log Q_\lambda$. Indeed let $b_0$ here mean the weight with $Q_\lambda$ replaced by one, and $b'$ the Euclidean weight. On each fiber $b_c=G_c^*b_0$ for $G_c=\operatorname{diag}(\mathrm{Id}_{m+1},Q_\lambda^{k/2})$. By the energy computation for (B12),

$$
 \mathcal E_{m+1}(b_c,b')=\mathcal E_{m+1}(b_0,b')+\log|\det G_c|^2
 =\mathrm{const}+k\log Q_\lambda(c).
$$

Take $dd^c$ on the base. This change of variables was only fiberwise, not a holomorphic change on the total space. In power $m+1$ both boundary components have vertical mass one, with total multiplicity $2a+1$ as predicted by (B3) and (B15). Only the first contributes to the top power.

Consequently for $j_\Delta:c\mapsto(0,c)$ and fixed $0<\lambda<\infty$ we have on this open chart

$$
 \left.\left(\lim_{R\to\infty} T^{(R,\lambda R)}_{k,2}-T^+_{k,2}\right)\right|_{\mathrm{chart}}
 =\frac{a}{k^3}(j_\Delta)_*dd^c\log Q_\lambda . \tag{B19}
$$

The preceding local calculation also applies along any sequence with the given limiting ratio. When the ratio tends to zero the surviving coefficient is $|A_1|^{p_0}$, whose log is pluriharmonic, so the extra density is zero. When it tends to infinity interchange the rows and use $u'=u+s v$, $v'=-v$ in place of $u,v$. The coefficient is now $|A_2(0,c)|^{p_0}$, with the same vanishing conclusion. Both independent directions still have diverging scale factors, so the sheet counts in (B17) are unchanged.

For positive finite $\lambda$ write $\gamma=p_0(m_3-k)$ and $h=\gamma\log|(1-c)/c|$. Then

$$
 dd^c\log Q_\lambda=\frac{\lambda e^h}{(1+\lambda e^h)^2}\,dh\wedge d^c h .
$$

At $c=1/2$ we have $dh\ne0$ and the coefficients for $\lambda=1,2$ are $1/4,2/9$, a difference of $1/36$. Take a nonzero nonnegative smooth function compactly supported in a smaller $c$-disk where the difference is positive. Multiply by a transverse cutoff supported in the chart and equal to one near $s=0$, and extend by zero to $X$. The pairing difference is strictly positive. Both rays have global weak limits by the general result, so these are distinct currents on $X$. The paths $(R,R^2)$ and $(R,R)$ likewise give different global limits. No assertion that (B19) extends without further terms to the ends of the divisor is needed. Contributions there cannot change this pairing, and equality of total intersections would not detect it.

#### Equal-depth normalization and the large-order limit

A prescription retaining the original rank and the original power is therefore to take one common logarithmic depth. Equivalently, with $I_{(R,\ldots,R)}=\int_C(\prod_{j\in J}r_j^{1/R})|q|^{2/k}$, put

$$
 \widehat T_{k,d}=\lim_{R\to\infty}T^{(R,\ldots,R)}_{k,d}
 =\lim_{R\to\infty}(-k^2)^{-d}
 \left[p_*\big(k\,dd^c\log I_{(R,\ldots,R)}\big)^{m+d}\right]_0 . \tag{B20}
$$

This exists at each sufficiently large $k$ without a choice of depths as a function of $k$. It is unchanged by the local parameters, fixed defining norms, auxiliary modification or either type of factor at asymptotically equal effective depths. It includes the boundary term in (B2); it does not define a curvature of infinite uncut area.

More generally, at **each** sufficiently large $k$ choose any weak cluster current $S_{k,d}$ as the independent constant depths tend to infinity, with no ratio condition and with either type of factor at each cusp. With $U_d(t)$ understood by zero extension, we have in coefficient total variation

$$
 \lim_{k\to\infty}S_{k,d}=\lim_{k\to\infty}\widehat T_{k,d}
 =U_d(t)=\frac1{d!}\left(\frac{\omega_t}{4\pi^2}\right)^d . \tag{B21}
$$

Indeed (R3) gives $\|S_{k,d}-T^+_{k,d}\|_{\mathrm{TV}}\le C/k$. The common shift and (R4) there apply to the mixed choices of the two constant-depth factors, and the fixed-level limits are independent of the defining norms. The raised orders give coefficient $L^1$ convergence of $T^+_{k,d}$ by (1.1), so the triangle inequality proves (B21). For every real smooth complementary test the inner upper and lower limits of the pairings over all independent depths also tend to the same pairing with $U_d(t)$, by precompactness and the same bound. The variation assertion concerns the chosen cluster currents, not a bound of order $1/k$ on the variation before clustering. With no zero angle the ordinary finite-area prescription of Section 2 already gives the stated large-order limit.

**References**

- [Question] [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — pp. 1–3, (1)–(2), §1.2, Definition 1.1, (5) and Conjecture 1.2; pp. 4–5, (7), its domain and the orientation convention; §§3.1, 3.3 and 4 for incidence closures and Segre classes. At zero angle the order change and the cutoff are separate modifications.
- [Question] [Chen and Mullane, A tale of two volumes of moduli spaces](https://arxiv.org/abs/2603.07318v1) — (1), (3)–(4), pp. 2–4; §2.8, Problem 2.4(1), pp. 10–11; finite flat area on p. 28. We use the signed top pairing in the normalization specified above.
- [Comparison] [Costantini, Möller and Zachhuber, The area is a good enough metric](https://arxiv.org/abs/1910.14151v3) — p. 4, before (1) and Theorem 1.4: the finite-area construction requires differential orders strictly greater than $-k$.
- [Comparison] [Schumacher and Trapani, Weil–Petersson geometry for families of hyperbolic conical Riemann surfaces](https://arxiv.org/abs/0809.0058v3) — Theorem 5.4, pp. 15–16, for positive subturn angles: proportionality of the fiber square and the Weil–Petersson form.
- [Comparison] [Mondello, Poisson structures on the Teichmüller space of hyperbolic surfaces with conical points](https://arxiv.org/abs/0812.1602v2) — §5, pp. 10–13, for the relative pairing and the subturn comparison. The comparison above computes the tangent pairing directly rather than using the sign of the dual tensor.
- [Result] [Anagnostou and Norbury, Volumes of moduli spaces of hyperbolic surfaces with cone points](https://arxiv.org/abs/2212.13701v4) — (1)–(3), pp. 2–3, and Corollary 1.2, p. 5: length–twist normalization and volume for angles below $\pi$; no continuation of the volume polynomial is used.
- [Comparison] [Andersson, Błocki and Wulcan, On a Monge-Ampère operator for plurisubharmonic functions with analytic singularities](https://arxiv.org/abs/1705.09274v3) — Theorem 1.1, p. 2, and Examples 3.2 and 3.4, pp. 6–7: approximation by convex compositions and dependence on other decreasing approximations.
- [Comparison] [Andersson and Lärkäng, Segre forms of singular metrics on vector bundles and Lelong numbers](https://arxiv.org/abs/2506.15473v2) — (1.1)–(1.4) and Theorem 1.3, pp. 2–3, for regularization by $h+\epsilon h_0$ and the part supported on the degeneracy set; (6.18) and Theorem 6.7, p. 19, for projectivization and action on currents.
- [Result] [van den Dries, Macintyre and Marker, The elementary theory of restricted analytic fields with exponentiation](https://doi.org/10.2307/2118545) — Corollary 5.13, p. 204, for o-minimality in Section 12; p. 184 credits the earlier proof by van den Dries and Miller.
- [Result] [Forey, O-minimality and diophantine applications](https://metaphor.ethz.ch/x/2022/hs/401-4037-72L/notes_o-minimality.pdf) — ETH Zürich notes dated December 19, 2019, Theorems 4.1 and 4.12, pp. 18 and 22: monotonicity, cell decomposition and uniform finiteness for the projections in Section 12.
- [Comparison] [Baer and Jerison, Optimal function spaces for continuity of the Hessian determinant as a distribution](https://arxiv.org/abs/1411.5303v1) — Proposition 4.1, p. 8, for an oscillatory construction with one slow direction in the real Hessian problem.
- [Comparison] [Tu and Chen, Optimal function spaces for the weak continuity of the distributional k-Hessian](https://arxiv.org/abs/1804.00790v1) — Theorem 1.2, p. 3, and Section 4, pp. 9–10, for the corresponding real Hessian minors and product examples.
