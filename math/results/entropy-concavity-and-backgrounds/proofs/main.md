# Proof `R-ZXWOD1SB`

<!-- navigation -->
[Statement](../README.md) `R-ZXWOD1SB` · [Q-CNQWSUGO](../../../public-questions/strict-entropy-concavity.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** Existence of a suitable background does not settle the converse for a prescribed background.

<!-- inputs -->
**Inputs**

- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — The abscissa of finiteness of the pressure equals both limiting thresholds on klt Fanos.
- [R-0743C3J7](../../divisorial-basis-limit/proofs/main.md) — Identify the limiting basis threshold with the divisorial stability threshold.
- [R-W1JI7YHV](../../disintegration-of-dual-energy/proofs/main.md) — Conditional dual energy and equality for independent laws.
<!-- /inputs -->

**Argument** **Pressure criterion.** Work on a resolution, identifying finite-entropy laws off the exceptional set. Take a smooth semipositive reference from a very ample multiple. A continuous semipositive change with squared metric multiplier $e^{-\phi}$ gives

$$
E_\phi(\rho)-E(\rho)=\rho\phi-\mathcal E(\phi),\qquad
 D_\phi(\rho)-D(\rho)=\rho\phi+\log\nu(e^{-\phi}).
$$

Here $\mathcal E$ is the potential energy with derivative the normalized Monge–Ampère operator and value zero at the reference. The formulas follow by changing variables in its dual using the cocycle and by changing density. Both differences are bounded by $\operatorname{osc}\phi$. The KE law uniquely maximizes $E-D$ by BBEGZ, since its minimizers for the Mabuchi functional are precisely the KE laws and the connected automorphism group is trivial. The klt volume on a log resolution is tame by local integrability of a power greater than one. Thus entropy sublevels are compact with continuous energy by BBEGZ, also after the bounded continuous shift. They exhaust finite-entropy laws, all of finite energy. The pressure threshold and the divisorial basis limit, with K-stability and its strict threshold by Liu–Xu–Zhuang, give $1<\delta=\sup\{t:p(t)<\infty\}<\infty$.

Energies are unbounded on finite-entropy laws, for example by concentrating the reference on shrinking regular balls. A point mass has infinite energy by BBGZ Lemma 4.4 and energy is lower semicontinuous. Mixtures with the KE law cover every energy above $e_c$ by continuity on entropy sublevels. Thus $I$ is finite there, attained and lower semicontinuous. It is right continuous at $e_c$. Indeed perturb the KE law by densities $1\pm\epsilon h$ relative to itself, with $h$ bounded, nonzero and centered. At least one energy is larger by strict convexity of $E$ (a common maximizing potential would have both Monge–Ampère laws by duality). Both entropy costs converge to the KE cost, and mixtures fill the interval.

For $1\le t<\delta$, optimizers exist and their entropies are locally uniformly bounded. Use $D\ge t'E-p(t')$ at a slightly larger subcritical slope $t'$ to bound the energy of any near optimizer, then its entropy. Every optimizer has energy at least $e_c$ by comparison at one. Its energy is a contact point of the lower support $I(e)\ge te-p(t)$. Two distinct contacts preclude strict convexity, including a contact at $e_c$ by right continuity. If $I$ is convex, all right secant slopes on the tail are at most $\delta$. Otherwise convexity would give a global affine lower bound of slope larger than $\delta$ since $D,E\ge0$ and energies below the secant are bounded. Hence contact at $t=\delta$ forces an affine tail.

Conversely, suppose both conditions hold. The compactness just proved lets us pass to the limit in the optimizing inequalities, so the common optimizing energy depends continuously on $1\le t<\delta$. It tends to infinity at $\delta$, since a bounded subsequence would again bound entropy and yield a critical optimizer. Starting at $e_c$ it therefore covers the entire tail, giving affine supports everywhere. This proves convexity, and any affine interval would give two contacts with a support at its midpoint, contrary to the first condition.

**Products.** The conditional energy inequality is sharp for independent laws. Together with the chain rule for relative entropy this proves $p_{XY}=p_X+p_Y$ at nonnegative slopes, also allowing infinity. In particular the threshold is the minimum. At a positive slope of finite pressure, every optimizer must have optimizing marginal and almost surely optimizing conditional laws, in either order. Thus if one factor has a unique optimizer, every joint optimizer splits off that law.

Products still have KE metrics and finite automorphism group by the product metric and splitting of vector fields on the regular loci (restrict to each slice, then extend by normality). At every positive slope below the minimum threshold, there is just one optimizing energy on the product if and only if this holds on each factor. Indeed the conditional energy inequality must be an equality at every optimizer, and conversely products of optimizers optimize. At the minimum threshold attainment is equivalent to attainment on every tied factor. This proves the converse directions as well as the inheritance assertion.

**Small energies.** Use $dd^c=i\partial\bar\partial/(2\pi)$. For a smooth Kähler metric $\omega$ let $\nu=\omega^n/V$, $V=\int\omega^n$, $\Delta f=n\,dd^cf\wedge\omega^{n-1}/\omega^n$, $\lambda$ the first positive eigenvalue of $-\Delta$, and $Q(f,g)=-\nu(f\Delta g)$. Use the potential energy $\mathcal E$ with derivative $\mathrm{MA}(u)=\omega_u^n/V$ for $\omega_u=\omega+dd^cu$, normalized at zero, and dual energy $E(\rho)=\sup_u(\mathcal E(u)-\rho u)$. For this volume reference $I(e)/e\to\lambda$ as $e\downarrow0$. Indeed take $\rho=\mathrm{MA}(u)$ by finite-energy duality, with $\nu u=0$. Let $J=-\mathcal E(u)$ for potential energy vanishing at zero. Theorem 4.7 of Berman–Boucksom–Guedj–Zeriahi gives $J\le nE$. For bounded normalized potentials, integration by parts in the mixed energy formula gives

$$
(n+1)J=\sum_{j=0}^{n-1}(n-j)V^{-1}\int du\wedge d^cu\wedge\omega_u^j\wedge\omega^{n-1-j}\ge Q(u,u).
$$

The inequality extends by decreasing truncation, convergence of the potential energy and weak lower semicontinuity of the Dirichlet integral, subtracting the means after truncation. Put $t=\sqrt J$. Along any sequence of vanishing positive energies a subsequence of $u/t$ converges weakly in $H^1$ and strongly in $L^2$ to $f$. For smooth $w$ use concavity at $tw$ to get $\mathcal E(u)\le\mathcal E(tw)+\mathrm{MA}(tw)(u-tw)$. Expanding to order two gives $1\ge Q(f,w)-Q(w,w)/2$, hence $Q(f,f)\le2$ and $\limsup\nu(u^2)/J\le2/\lambda$.

By Sobolev, $u/t$ stays bounded in some $L^{2+\epsilon}$. Since $u\to0$ in $L^1$, complex singularity exponent semicontinuity gives bounded integrals of $e^{c|u|}$ for every fixed $c$, using the psh upper bound for the positive part. Hence Taylor with remainder $C_s|u|^{2+\eta}e^{s|u|}$, $0<\eta<\min(1,\epsilon)$, gives $\log\nu(e^{-su})\le(s^2/\lambda+o(1))J$. Entropy duality yields $D_\nu\ge sE+(s-s^2/\lambda-o(1))J$ for every fixed $0<s<\lambda$. Testing $\mathrm{MA}(tf)$ for a first eigenfunction gives $E=t^2\lambda\nu(f^2)/2+O(t^3)$ and $D_\nu=t^2\lambda^2\nu(f^2)/2+O(t^3)$, covering all small positive energies.

The lower bound $\liminf D/E\ge\lambda$ also holds for smooth families of Kähler forms converging smoothly, with their own normalized volumes and the limiting eigenvalue. Indeed the $H^1$ bounds are uniform, the second-order expansion against each fixed $w$ has uniform remainder, and the local psh potentials used in semicontinuity have smoothly converging reference terms. If one restricts to invariant laws for a finite group of holomorphic isometries, all normalized potentials and limits are invariant by uniqueness. One may then use the first invariant eigenvalue.

**An arbitrary smooth factor.** Let $X$ be smooth KE with finite automorphisms and use any smooth semipositive compatible reference given by $\phi$ from the KE metric $\omega$, with KE probability $\nu_0$. The optimizer of $tE_\phi-D_\phi$ is unique for $t$ sufficiently close to one. To see this, solve

$$
\mathrm{MA}_\omega(u_t)=e^{-tu_t+(t-1)\phi}\nu_0,\qquad u_1=0.
$$

The derivative of the logarithmic equation in the potential at one is $\Delta+1$. The integrated Bochner identity in the KE normalization gives $\int|\bar\partial\nabla^{1,0}h|^2d\nu_0=\nu_0((\Delta h)^2)-Q(h,h)$ in curvature units. Indeed integrating the Hessian twice commutes one derivative through the gradient, subtracting the Ricci contraction, here $Q$. Equality at eigenvalue one would give a nonzero holomorphic gradient. Thus $\lambda>1$, and the implicit function theorem on Hölder spaces followed by elliptic regularity gives a smooth local family of Kähler metrics $\omega_t$ of potentials $u_t$. Denote their normalized volumes by $q_t$. The shift formulas and the equation give exactly

$$
(D_\phi-tE_\phi)(\rho)-(D_\phi-tE_\phi)(q_t)
   =D_{q_t}(\rho)-tE_{\omega_t}(\rho).
$$

As $t\to1$, any optimizers converge with bounded entropy to the unique KE optimizer by compactness, hence $E_{\omega_t}(\rho)\to0$ by the shift formula. The uniform small-energy lower bound forces the right side strictly positive for any sequence of such optimizers different from $q_t$, a contradiction. Energy zero singles out the normalized volume by duality.

**Auxiliary factors with a jump.** For an odd prime $l$ let $m=l-1$ and take $Y=\mathbb P^m/G$, where $G$ is generated projectively by the cyclic shift of $l$ coordinates and the diagonal clock with entries $1,\zeta,\ldots,\zeta^{l-1}$ for a primitive $l$-th root. Their commutator is scalar, so $G$ has order $l^2$. Each nonidentity element has simple eigenvalues by diagonality or the single weighted cycle, and its indicated matrix lift has $l$-th power one. The action is free outside a finite set. The finite quotient is normal, with rational Cartier anticanonical divisor pulling back to $\mathcal O(l)$ by absence of divisorial ramification. Indeed a tensor power killing all stabilizer characters descends, as is seen by averaging a local frame nonzero at the orbit with compatible values there. Ampleness descends by the finite map. For a divisor over the quotient, normalize its model in the cover. The DVR ramification coefficient $e-1$ gives upstairs log discrepancy $e$ times the downstairs one, hence the quotient is klt. Vector fields lift off finitely many points and extend there. A traceless matrix commuting with the clock and shift must vanish, so the polarized automorphism group, algebraic of finite type via a very ample multiple, is finite.

The round anticanonical metric descends continuously, with normalized KE probability $\sigma$ the pushforward of round volume. The equation holds off the finite branch image and neither side charges it. For this and any finite quotient of a smooth KE Fano by holomorphic isometries acting freely in codimension one, relative entropy and dual energy agree with those of the invariant lifts, also after compatible continuous semipositive changes downstairs. For the latter, average test potentials upstairs by concavity and invariance. Bounded invariant psh weights descend since they are psh on the free locus and extend by upper limits, equivalently on the resolution by bounded removability. Conversely bounded tests on a resolution give bounded tests upstairs by the same extension. Mixed integrals agree by normalized change of variables off the exceptional sets. Truncation suffices for the dual supremum. The first invariant eigenvalue is at least two. Indeed the circle-invariant round sphere harmonics have bidegrees $(j,j)$ and negative complex Laplacian eigenvalues $j(j+m)/(m+1)$ downstairs on projective space. The radial decomposition of the Euclidean Laplacian gives sphere eigenvalue $2j(2j+2m)$, and the horizontal operator scales by $1/(4l)$, as seen at the coordinate pole with local potential $l\log(1+|z|^2)$. In degree one invariance would require a commuting traceless matrix. Thus $\liminf_{E_Y\downarrow0}D_Y/E_Y\ge2$.

On the other hand $1<\delta_Y\le l^{2/m}$. Indeed $V=(-K_Y)^m=l^m/l^2$. At a regular point of discrepancy $m$ for the blowup, vanishing to order $j$ loses at most $\binom{m+j-1}{m}$ dimensions. In an adapted basis for the vanishing filtration the average order divided by $k$ is the sum of the dimensions of the order-$j$ spaces for $j\ge1$ divided by $kN$. Summing up to $kV^{1/m}$ and using $N\sim Vk^m/m!$ gives lower limit at least $mV^{1/m}/(m+1)$. Testing the basis threshold at the blowup proves the upper bound.

Take $l$ large and put $b=\inf_{E_Y>0}D_Y/E_Y$ over finite-entropy laws. Then $1<b\le\delta_Y<2$. The upper bound follows from the pressure threshold, and the lower bound follows from uniqueness at one. More explicitly, the small-energy estimate excludes ratios tending to one near zero, any fixed slope in $(1,\delta_Y)$ excludes them at infinity, and on a compact positive energy interval such a sequence would limit to a second optimizer at one. Thus $b\to1$ and $p_Y(b)=0$. There is $r>0$ such that all optimizing energies at $b$ are zero or at least $r$, and a sequence of laws of energies $h_i\ge r$ has ratios tending to $b$. This includes the case $b=\delta_Y$ and allows $h_i\to\infty$.

**Strict chord violation.** Fix $X$ and take $l$ sufficiently large that $b<\delta_X$. If $b=\delta_Y$, critical attainment on $Y$ already precludes strict concavity on the product. If $b<\delta_Y$, the trial sequence has bounded energies by a larger subcritical slope, hence bounded entropy. A limit therefore optimizes at an energy at least $r$, so again the product fails strict concavity by two contacts.

To prove a stronger conclusion suppose all optimizing laws on $X$ at $b$ have one common energy $a\ge e_{c,X}$. Write $q$ for any such optimizer. This hypothesis holds whenever the entropy of $X$ is strictly concave on its tail. It also holds for every smooth $X$ with smooth compatible background once $l$ is sufficiently large, by the local uniqueness proved above. Condition on $Y$ in the product argument. At any optimizer at $b$ the conditional $X$ energies are almost surely $a$ and the energy inequality is an equality. Its joint energy is therefore $a$ or at least $a+r$. At $a$ the law $q\otimes\sigma$ attains the lower support $L(e)=be-p_{XY}(b)$. At $a+r/2$ the cost $I$ is strictly above $L$ by shell attainment. Yet the chord from the law at $a$ to the product of $q$ with the $i$-th trial on $Y$ has excess over $L$ at the fixed energy $a+r/2$ equal to $(r/2)(D_{Y,i}/h_i-b)\to0$. Fix one strictly violating chord. If $a=e_{c,XY}$ perturb its first endpoint slightly to a larger energy using right continuity there. Both endpoints now lie strictly in the required range.

This strict violation persists for small uniform perturbations of the metric, even without product structure. The endpoint coordinates and $e_c$ change by at most the oscillation of the perturbation. At the fixed middle energy $e$ the new cost is bounded below by $\inf_{|s-e|\le\epsilon}I(s)-\epsilon$ when the oscillation is at most $\epsilon$. Lower semicontinuity suffices.

For the generic assertion choose any projective embedding by a multiple of $-K_X$, with root Fubini–Study reference. In the Fréchet space of smooth real weights on the ambient projective space take the open set preserving positivity of the root metric. At any of the countably many slopes $1<b<\delta_X$ constructed above, maximizing after a change by $\phi$ amounts to maximizing

$$
bE(\rho)-D(\rho)+(b-1)\rho\phi
$$

up to constants independent of $\rho$. The maximum is finite and locally all maximizing laws have bounded entropy by the larger-slope estimate. For each smooth ambient direction $h$ the spread of $\rho h$ on the maximizing set is upper semicontinuous, by this compactness and passage to limits in the optimizing inequalities. The spread vanishes densely, since on any short line segment parallel to $h$ the maximum is convex and finite, hence differentiable except at countably many points, where we make no assertion. At a differentiability point every optimizing affine function has the same slope $(b-1)\rho h$. Intersect the open dense sets of spread less than $1/j$ for every positive integer $j$, every such $b$, and a countable collection of smooth ambient functions dense upon restriction in $C(X)$. Baire's theorem gives a dense residual set with a unique optimizing law at each such slope.

For clarity the quotient metric can be uniformly approximated by semipositive metrics smooth on a resolution. For any unit vector $z$ take the invariant homogeneous polynomial $\sum_{g\in G}\langle gZ,z\rangle^{lk}$ for multiples $k$ clearing the Cartier index, linear in $Z$ before taking powers. At $z$ stabilizing terms equal one and the others decay to zero. Its norm divided by $l^2$ is at most one on unit vectors. These polynomials descend as anticanonical sections since the chosen lifts have determinant one and scalar ambiguities disappear. For any tolerance, normalized log squared norms divided by $k$ therefore exceed minus that tolerance on neighborhoods covering the quotient. Take a finite subcover, raise the sections to a common sufficiently high multiple and sum squared norms. The extra logarithm of the number of sections divided by the common degree tends to zero. The resulting root Fubini–Study metrics have the required approximation and regularity. One can add a sufficiently small positive multiple of the squared norms of a very ample basis to secure positivity on the regular locus. The strict inequality persists under sufficiently close compatible semipositive perturbations, in particular under smooth positive approximations on $X$ whenever available.

**The spectral test.** Suppose now that $\omega$ is KE on a smooth Fano with finite automorphism group. It suffices to find one finite-entropy trial law with energy $e_B>0$ and entropy cost $D_B<\lambda e_B$. Indeed choose $D_B/e_B<s<\lambda$ and $0<e_M<e_B$ small enough that $I(e)\ge se$ on a neighborhood of $e_M$. The chord from a trial law of sufficiently small positive energy and entropy cost to $(e_B,D_B)$ lies strictly below $se_M$ at $e_M$. The uniform stability of strict chord violations proved above applies.

The trial exists whenever $\delta(-K_X)<\lambda$. Indeed for $\delta<t<\lambda$ infinite pressure gives a finite-entropy law with $D_\nu-tE<0$. A second test only uses a real first eigenfunction $f$. Set $a=\Delta f$, $b=(a^2-|dd^cf|_\omega^2)/2$, using the Hilbert–Schmidt norm of the Hermitian endomorphism. For $\rho_t=\mathrm{MA}(tf)$ one has $d\rho_t/d\nu=1+ta+t^2b+O(t^3)$ and $E'(\rho_t)=-t\rho_t'(f)$ along this path. The cubic coefficients of entropy and energy are $\nu(ab-a^3/6)$ and $-2\nu(fb)/3$, respectively. Thus

$$
(D_\nu-\lambda E)(\rho_t)=\lambda t^3\nu(f|dd^cf|_\omega^2)/6+O(t^4).
$$

A nonzero integral gives a strict trial for one sign.

**Changing the background on the original manifold.** We prove that on every smooth $X$ as above, each smooth neighborhood of the KE metric contains a smooth compatible positive background for which concavity fails. Here $n\ge2$ since the smooth Fano curve has positive-dimensional automorphism group. Use the KE reference $(\omega,\nu)$ and a change $\phi$ with compatible probability as before. All background variations below can be taken centered for $\nu$. If a strict trial exists we are done. Otherwise $D\ge\lambda E$, so $\lambda\le\delta$, and the cubic integral vanishes on the entire first eigenspace. Suppose for a contradiction that all smooth $\phi$ sufficiently close to zero have concavity above their respective KE energies.

Drop the law-independent constant from $tE_\phi-D_\phi$ and introduce the accompanying potential functional, writing

$$
B(\rho)=tE(\rho)-D(\rho)+(t-1)\rho\phi,\qquad
 L(u)=t\mathcal E(u)+\log\nu\big(e^{-tu+(t-1)\phi}\big).
$$

Write $q=e^{-tu+(t-1)\phi}\nu/\nu(e^{-tu+(t-1)\phi})$. For smooth Kähler potentials $u$, Gibbs duality gives $L(u)\le B(q)$, with equality at stationarity $\mathrm{MA}(u)=q$. At stationarity

$$
B(q)-B(\rho)=D_q(\rho)-tE_{\omega_u}(\rho).
$$

Along a smooth stationary branch the derivatives of $B(q)=L(u)$ in $(t,\phi)$ are $E(q)+q\phi$ and $(t-1)q$, as is seen by differentiating at fixed $u$.

Under this neighborhood assumption we first show that for fixed $\phi$ a smooth stationary branch at $1<t<\delta$ with $\lambda_1(\omega_u)>t$ remains uniquely optimizing on a connected interval once it is so anywhere there. By compactness and the uniform small-energy estimate, locally in the parameters each law other than $q$ with $B(\rho)\ge B(q)$ lies outside a fixed weak neighborhood of the branch. Otherwise a sequence approaching $q$ at the base parameter has bounded entropy and $E_{\omega_u}\to0$, contradicting the last identity. This also proves openness of unique optimality.

At a limit of unique optimality within the interval, $q$ still optimizes. Suppose there is a competitor. The branch extends to nearby $(t,\phi)$ by the implicit function theorem, since the Hessian on mean-zero potentials is $t(-Q_{\omega_u}+t\operatorname{Var}_q)$, negative definite with a spectral gap. Call the base parameter $(t_0,\phi_0)$ and vary it by

$$
t=t_0+x+y,\qquad \phi=\phi_0+yh,\qquad h=(u_0-\phi_0)/(t_0-1).
$$

Locally let $H$ be the maximum of $B(\rho)-B(q)$ outside the fixed neighborhood. Near-maximizers have uniformly bounded entropy by the larger-slope bound, and limiting maximizers maximize. Thus $H$ is locally Lipschitz by the uniform derivative bounds for these competitors. At the origin every maximizing competitor gives $y$-derivative $E_{\omega_{u_0}}(\rho)>0$, by the change of reference. Compactness gives a uniform positive lower bound, also for nearby maximizers. Evaluating a maximizer at the left endpoint along a short $y$-interval gives uniform strict increase with a positive lower slope, since for each fixed law the second derivatives of the difference are uniformly bounded. Thus $H=0$ is a Lipschitz graph $y=\eta(x)$.

On this graph $q$ and a competitor both optimize. At least one competitor has the same background energy as $q$. Indeed if the energies differ, convexity of $I$ and the common support give optimizing laws at all intermediate energies, also when one endpoint is the KE energy by right continuity. Taking a limit towards the energy of $q$ gives the assertion by uniform separation. Such a competitor gives zero $x$-derivative of the difference, since energy in the changed background equals $E(\rho)+\rho\phi$ up to a constant. Its difference is nonpositive on the graph with equality at the chosen point. At every differentiability point this forces $\eta'=0$, since the $y$-derivative is positive. Thus $\eta$ is constant. Coexistence then persists at fixed $\phi_0$ on both sides, impossible at a limit of unique optimality. This proves the continuation assertion.

**Stationary branches at the first eigenvalue.** Put $V_1=\ker(\Delta+\lambda)$ in real mean-zero functions and let $W$ be its orthogonal complement there, using $L^2(\nu)$. Denote the projection onto $W$ by $P$. For $z\in V_1$, near $(z,t,\phi)=(0,\lambda,0)$, write $u=z+w$, $w\in W$, and solve

$$
P(m-r)=0,\qquad m=d\mathrm{MA}(u)/d\nu,\qquad r=dq/d\nu.
$$

This defines $w$ smoothly by the implicit function theorem, using $\Delta+\lambda$ on $W$ from $C^{k+2,\alpha}$ to $C^{k,\alpha}$ for fixed $k\ge2$, $0<\alpha<1$. Smooth data give smooth solutions and parameter derivatives by elliptic regularity. Write $G(z,t,\phi)=L(u)$. Stationarity is $G_z=0$. At such a point $G_{zz}<0$ gives $\lambda_1(\omega_u)>t$, because the full Hessian is strictly negative on $W$ by the next spectral gap, and the graph of $u_z$ is Hessian-orthogonal to $W$ by the projected equation.

At $(0,t,0)$ we have $w=w_z=0$ and $G_z=0$, $G_{zz}=t(t-\lambda)\mathrm{Id}$, $G_{z\phi}[f,h]=-t(t-1)\nu(fh)$. Write $\phi=\psi+v$ with $\psi\in W$, $v\in V_1$. Solve

$$
G_z=G_{zt}=0
$$

for $(v,z)$ as functions of $(\psi,t)$. The block diagonal derivatives in this order at the center are $-\lambda(\lambda-1)\mathrm{Id}$ and $\lambda\mathrm{Id}$ with upper right block zero. In particular the Jacobian is invertible since $\lambda>1$. Both solutions vanish at $\psi=0$ and have zero $\psi$ derivative there. In these constraints $G_{zt}$ always means the partial derivative at fixed $(z,\phi)$. The constrained matrix $G_{zz}$ is strictly increasing in $t$ nearby with derivative bounded below by a positive scalar matrix. Its largest eigenvalue vanishes at a unique nearby $t_*(\psi)$ depending continuously on $\psi$.

There are arbitrarily small smooth $\psi$ with $t_*<\delta$, including if $\lambda=\delta$. To see this at equality take a nonzero $f\in V_1$ and differentiate $G_{zz}[f,f]$ at the center in direction $h\in W$. The potential variation $a$ solves $(\Delta+\lambda)a=(\lambda-1)h$, so the density variations agree and equal $\Delta a$. Differentiating the full Hessian on $f$ gives

$$
-\lambda\nu(f\langle dd^ca,dd^cf\rangle_\omega)
 =-\lambda\nu(aT_f),\qquad
 T_f=\lambda^2 f^2-2\lambda|\partial f|_\omega^2+|dd^cf|_\omega^2.
$$

Indeed the variation of the evaluation direction drops out by the kernel equation, and the terms involving $\Delta a$ in the volume and covariance cancel. The last equality follows by symmetry of the third potential energy derivative $\nu(b(\Delta a\Delta f-\langle dd^ca,dd^cf\rangle))$ in $a,b,f$. Thus $T_f$ is centered and pairs with $g\in V_1$ as $\nu(g|dd^cf|^2)$, zero by polarization of the vanishing cubic since this trilinear pairing is symmetric on $V_1$. At a nonzero extremum of $f$ we have $T_f>0$. Choosing $a=-T_f$ makes the derivative positive and moves $t_*$ below $\lambda$.

For every such sufficiently small smooth $\psi$ write $(z_*,t_*,\phi_*)$ for the endpoint. Keep $\phi_*$ fixed and decrease $t$ by $\tau>0$. At $z_*$ the gradient $G_z$ is $o(1)\tau^2$ uniformly for small $\tau$ as $\psi\to0$, by the two constraints and $G_z(0,t,0)=0$. The Hessian is at most $-c\tau\,\mathrm{Id}$ for some $c>0$ by the positive partial $t$ derivative. On $|z-z_*|\le b\tau$ for fixed small $b>0$ it is at most $-c\tau\,\mathrm{Id}/2$. Thus the maximum on the ball is interior, unique and varies smoothly for $\tau>0$. This gives a strictly stable stationary branch back to a fixed $t_0\in(1,\lambda)$ close to $\lambda$, converging there to the KE law as $\psi\to0$.

At the starting point the branch is uniquely optimizing. Indeed $D\ge\lambda E$ gives uniqueness at $(t_0,0)$, and the uniform isolation argument applies to the local branch continuing $(t_0,0)$, which is unique nearby by the implicit function theorem. By continuation it remains optimizing until the endpoint, hence optimizes there by continuity. Therefore $G$ has a local maximum there, since $L\le\sup B$. In particular

$$
G_{zzz}[f,f,f]=0\qquad (f\in\ker G_{zz}).
$$

**Oscillatory variations.** We show that this last identity throughout an open set of parameters $\psi$ is impossible. Among smooth $\psi$ in the open set just obtained choose a point where the kernel has least dimension. This dimension is constant nearby by continuity and minimality. The endpoint depends smoothly on smooth finite-parameter variations there. Indeed impose zero trace of the top cluster of eigenvalues of the constrained matrix, a smooth equation with strictly positive $t$ derivative. Choose a smooth local unit vector $f$ in its kernel by projecting and normalizing a fixed vector onto that cluster. This uses only the matrix $G_{zz}$ and is defined for the entire nearby cluster even before imposing the constraints.

In a real coordinate patch take $h_j=A\cos(j\theta)$ with $A$ smooth compactly supported and $\theta$ any nonconstant real linear phase. Vary $\psi$ in direction $Ph_j$. The removed components decay faster than any power of $1/j$ by integration by parts. The first $\phi$ variations of $G$ and any finite number of its $z,t$ derivatives have the same decay by $G_\phi[h]=(t-1)qh$, since the $w$ variation pairs to zero by the projected equation. So do the first variations of $(z_*,v,t_*,f)$ by the defining equations. Differentiating the cubic identity twice therefore gives at the fixed endpoint

$$
(G_{hh})_{zzz}[f,f,f]+
 \mathcal A\big((G_{hh})_z,(G_{hh})_{zt},(G_{hh})_{zz}\big)
 =O(j^{-N})\quad\text{for every }N.
$$

Here subscripts $h$ mean background derivatives, $G_{hh}=G_{\phi\phi}[h_j,h_j]$ at fixed $(z,t,\phi)$ and $\mathcal A$ is a fixed linear functional independent of phase and amplitude. Indeed the second variations of $(z_*,v,t_*)$ are obtained by inverting the constraint Jacobian on precisely the three indicated arrays, up to rapidly decaying terms. The second variation of the projected vector involves the same arrays. Terms involving a first variation remain negligible since the Hölder norms of $h_j$ grow at most polynomially.

Let $s=|\partial\theta|_{\omega_u}^2$ be the positive principal symbol of $-\Delta_{\omega_u}$ at $d\theta$. Uniformly through three $z,t$ derivatives we have

$$
G_{hh}=\frac{(t-1)^2}{2}\nu(A^2r)
 +\frac{t(t-1)^2}{2j^2}\nu\!\left(\frac{A^2r^2}{ms}\right)+O(j^{-3}).
$$

Indeed $b=w_\phi[h_j]$ solves

$$
P\{m\Delta_{\omega_u} b+tr(b-qb)\}=(t-1)P\{r(h_j-qh_j)\},
$$

and $G_{hh}=(t-1)^2\operatorname{Var}_q h_j-t(t-1)\operatorname{Cov}_q(h_j,b)$. The leading approximation to $b$ is $-(t-1)rh_j/(j^2ms)$. For the error use the real part of $e^{ij\theta}\sum_{d=2}^4 j^{-d}a_d$, with $a_2=-(t-1)rA/(ms)$, projecting onto $W$. The coefficient of $j^{2-d}$ from the new term is $-ms a_d$, so successively cancel both residual orders $j^{-1},j^{-2}$ by division on the patch. All amplitudes are smooth with compact support there. Projections and averages of oscillating terms contribute rapidly decaying errors. The residual is $O(j^{-3})$ in $L^2$, also after parameter derivatives. The negative of the left operator is uniformly coercive on $W$ in $H^1$ by the spectral gap at the center and integration by parts. Its derivatives are bounded from $H^1$ to the dual, so testing the error equation and its successive derivatives gives $O(j^{-3})$ in $H^1$ for the error of the full approximation. Averaging the squared cosine now gives the formula.

In the differentiated identity both the constant and $j^{-2}$ coefficients must vanish. Since $A$ is arbitrary, the latter vanishes pointwise for each nonzero real covector. Clear denominators by $s^4$. All terms are polynomial in the covector and divisible by $s$, except possibly the term $-3t(t-1)^2(r^2/m)(\partial_f s)^3$ from differentiating $1/s$ three times in the $f$ direction. Its coefficient is nonzero since $t>1$. Thus the positive definite quadratic $s$, irreducible over the reals, divides $\partial_f s$. The latter must therefore be a scalar multiple of $s$. Differentiating the inverse metric gives $dd^c(u_z[f])=c(x)\omega_u$ everywhere. Closedness and $n\ge2$ give $dc=0$, and exactness gives $c=0$. This contradicts the nonzero $V_1$ projection $f$ of $u_z[f]$.

This proves the asserted existence. The perturbations can be taken in any prescribed smooth neighborhood by imposing sufficiently many finite derivative bounds and then using smooth variations within the open set. Each violation persists under small uniform compatible perturbations by the strict chord argument.

For the quotient assertion restrict all functions and branches to the invariant subspaces upstairs and use the quotient law identification proved above. The first invariant eigenvalue is greater than one, since the Bochner equality case gives an invariant holomorphic gradient which descends on the free locus and extends across codimension two by normality. Use the downstairs pressure threshold. The eigenfunction test $T_f$ is invariant. For the oscillatory test take a small patch with disjoint translates in the free locus and copy the test to all translates. The local integral simply acquires the order of the group as a factor, giving the same pointwise conclusion on the free locus and hence everywhere by smoothness.

**K-polystability.** By openness of strict chord violations we can choose the smooth positive perturbations off the KE case. Indeed for any smooth KE metric the variation of the logarithm of the ratio of its normalized volume to the compatible probability in a centered direction $h$ is $(\Delta+1)h$, nonconstant for an eigenfunction of sufficiently large eigenvalue. Therefore the hypotheses on the background in Berman's setup can be met arbitrarily close to a smooth KE metric. K-polystability gives KE existence by Liu–Xu–Zhuang. For finite automorphism group the existence direction now follows from the perturbation argument. With positive-dimensional automorphism group, and for the converse on all smooth Fanos, apply Berman's Corollary 1.5.

Under the hypotheses of Berman’s low-energy theorem, the upper-tail criterion tests strict concavity on the entire open positive axis. If $e_c>0$, the two convex pieces of $I$ glue at $e_c$ since both have the support $e-p(1)$ there. Strict convexity on each open piece precludes an affine interval through the junction. If $e_c=0$ only the upper piece occurs.

**Notes** The background quantifier is essential. The perturbation proof uses a strictly subcritical endpoint even at $\lambda=\delta$. It treats multiple eigenvalues by working where the top cluster has locally constant multiplicity. The continuation step uses concavity on a neighborhood of backgrounds, and the oscillatory tests vary the background there. These steps prove existence on each smooth KE Fano with finite automorphisms. For an arbitrary prescribed background it remains to force distinct optimizing energies at an interior slope or critical attainment, or to show that both are absent on some example. Product tests transfer critical attainment across tied thresholds only when every tied factor attains. For a singular factor with multiple optimizing energies at the auxiliary slope the product proof gives failure of strict concavity but need not yield a strict chord violation.

**References**

- [Question + Result] [Berman, Beijing J. Pure Appl. Math. 3 (2026), 217–285](https://doi.org/10.4310/BPAM.260420235225) — Background compatibility, exclusion of the KE reference case and entropy convention (1.8) on pp. 218–220. Theorem 1.4 on p. 223 for the low-energy region. Corollary 1.5 on p. 224 for non-K-polystable Fanos and the converse with nontrivial connected automorphism group. The question follows that corollary.
- [Pan–Trusiani, Theorem 4.5, p. 28](https://arxiv.org/abs/2304.08155v2) — Theorem 4.5 restates semicontinuity of complex singularity exponents for the small-energy estimate.
- [Berman–Boucksom–Guedj–Zeriahi, Lemma 4.4, Theorems 4.1 and 4.7](https://arxiv.org/abs/0907.4490v1) — Proposition 2.1, Lemma 4.4 and Theorems 4.1, 4.7 give the energy cocycle, exclusion of point masses, finite-energy duality and comparison of the potential functional with dual energy.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Theorem 5.2, pp. 34–35, including the first paragraph of the proof. A klt KE Fano is K-polystable, hence K-stable for discrete automorphisms, with stability threshold strictly greater than one.
- [BBEGZ](https://arxiv.org/abs/1111.7158v3) — Definitions 1.3 and 4.2, Proposition 1.4 and Theorems 2.17, 4.8 and 5.1 give entropy compactness, the KE minimizing property and uniqueness for discrete automorphisms.
