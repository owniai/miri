# Proof `R-U9FUZHT0`

<!-- navigation -->
[Statement](../README.md) `R-U9FUZHT0` · [Q-CNQWSUGO](../../../public-questions/strict-entropy-concavity.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** The examples are singular quotients with flat open sets in the prescribed semipositive metric. This does not address smooth Fano manifolds or backgrounds strictly positive everywhere on the regular locus. No assertion is made for all backgrounds on the same variety or for perturbations of the chosen one.

<!-- inputs -->
**Inputs**

- [R-W1JI7YHV](../../disintegration-of-dual-energy/proofs/main.md) — Apply the conditional dual energy inequality and equality for independent laws to combine the restricted pressures and characterize joint optimizers.
- [R-T0TP8NUB](../../rotational-logistic-profile/proofs/main.md) — Adapt the cylindrical reflection argument to a strip of width π/2 and combined area below 8π to prove rotational invariance of every subcritical sphere optimizer.
<!-- /inputs -->

**Argument** We construct a quotient of $\mathbb P^1$ times two toric surfaces. On the sphere a symmetry constraint makes the maximizing law unique up to, but not including, the critical slope $2$. Its energy tends to infinity there. The surfaces let us impose the constraint without divisorial ramification. On the two surfaces we need a unique joint optimizer throughout $[1,2]$ and finite pressure at some $T>2$. This is the $\Gamma$-invariant problem on the cover, equivalently the unrestricted problem on its quotient $Y$. We compare it with the problem for laws with uniform angles. On the quotient, the optimizing energies will cover all positive energies, giving a supporting line at every point of the entropy graph.

**1. Energy, pressure and invariant laws.** We use Berman's fixed data and exact energy shells, (1.8). Section 1.3 of the published paper allows log terminal singularities and semipositive curvature. The extra positivity in Theorem 1.4 concerns uniqueness at $e_c$ when $\operatorname{Aut}(X)^0$ is nontrivial. Normalizing the volume changes entropy only by an additive constant.

Use the notation of the claim in any dimension $n$. Write $\mu f=\int f\,d\mu$ and $\mathrm{MA}_B(u)=\theta_u^n/V$. The potentials in the dual formula have full Monge–Ampère mass and $\int |u|\,\theta_u^n<\infty$. The sign of the primitive matters: in Berman's (4.6) one needs $u-u_\theta$, not the printed $u_\theta-u$, when using §4.1.5. Otherwise adding a constant $c$ to the dual potential would change the measure energy by $-2c$. Here $u_\theta=0$ by semipositivity. The formula in the claim is the normalized primitive of Berman–Boucksom–Guedj–Zeriahi (BBGZ), consistent with $E_B(\mathrm{MA}_B(u))=(I-J)(u)$ and $\inf E_B=0$. In BBGZ's unit-volume convention with $dd^c=i\partial\bar\partial/\pi$, take $r=V^{-1/n}$ and use $(\theta',u')=(r\theta,ru/2)$. Then $\theta'_{u'}=r\theta_u$, so the Monge–Ampère probability is unchanged and the primitive and its dual both scale by $r/2$. The integrability condition defining the energy class is unchanged. By duality $E_B\ge0$, with equality precisely at $\mathrm{MA}_B(0)$.

**Compactness and change of weight.** On a normal projective klt Fano take the root Fubini–Study weight $A$ from a very ample anticanonical multiple and a projective log resolution that is an isomorphism over the regular locus. In a coordinate anticanonical frame the adapted volume is proportional to $e^{-B}$ times coordinate volume. Its lift to the resolution is locally a positive smooth factor times $\prod_i |s_i|^{2a_i}$ for local equations of a simple normal crossings divisor, with $a_i>-1$. Thus it is tame: it charges no proper analytic set and its lift has an $L^{1+\delta}$ density for some $\delta>0$ against smooth volume, not necessarily against $\theta^n$. For a continuous change of weight the additional factor is positive and continuous. The exceptional divisors do not introduce a boundary downstairs; $\operatorname{Ric}\nu_B=\theta$ is an equality on the regular locus.

For $B=A+v$ continuous semipositive, the energy cocycle and $\nu_B=e^{-v}\nu_A/\nu_A(e^{-v})$ give

$$
E_B(\mu)=E_A(\mu)+\mu v-\mathcal E_A(v),\qquad
D_B(\mu)=D_A(\mu)+\mu v+\log\nu_A(e^{-v}).
$$

Here $D_B(\mu)=\int f\log f\,d\nu_B$ if $\mu=f\nu_B$, and $+\infty$ otherwise. By Berman–Boucksom–Eyssidieux–Guedj–Zeriahi (BBEGZ) applied at $A$, and these bounded continuous shifts, there are constants $a>0,C$ with $aE_B\le D_B+C$. Entropy sublevels are weakly compact and energy is continuous on them. Each finite-entropy law has a unique dual potential up to constants, characterized by $\mathrm{MA}_B(u)=\mu$.

Let $G$ be a compact group of automorphisms preserving the data. Denote by $p_B^G(t)$ the supremum of $\Psi_t=tE_B-D_B$ over $G$-invariant finite-entropy laws. We omit $G$ if unrestricted and sometimes use the space as subscript. For an invariant law the dual potential normalized by $\sup u=0$ is invariant by uniqueness. Decreasing truncation $\max(u,-k)\downarrow u$ shows that bounded invariant potentials suffice for the dual supremum. If $p(s)<\infty$ in the same class and $0<t<s$, then

$$
\Psi_t\le (t/s)p(s)-(1-t/s)D_B. \tag{1}
$$

This bounds entropy on maximizing sequences, so compactness and lower semicontinuity of entropy give attainment. For $t>0$, interchanging the two suprema and using the Gibbs variational formula gives

$$
\begin{aligned}
p_B^G(t)&=\sup_u\{t\mathcal E_B(u)+\log\nu_B(e^{-tu})\},\\
\mu&=\mathrm{MA}_B(u)=\frac{e^{-tu}\nu_B}{\nu_B(e^{-tu})}\quad\text{at every maximizing law}.
\end{aligned} \tag{2}
$$

The supremum is over bounded invariant $\theta$-plurisubharmonic potentials. For the second line fix the maximizing law's untruncated dual potential. By BBEGZ, $e^{-(u+v)}$ has all finite positive moments against $\nu_A$, since $u+v$ has full mass. Hence the Gibbs law in (2) is invariant and has finite entropy. Any other law at that fixed potential loses its relative entropy with respect to the Gibbs law, strictly if the laws differ. This argument does not average competing laws at positive $t$.

**Regularity in (2).** For the smooth weights used here the potential is bounded and smooth on the regular locus. Indeed, for $\phi=u+v$ the right side is proportional to $e^{-t\phi+(t-1)v}\nu_A$. On the resolution it has an $L^p$ density for some $p>1$ by Hölder's inequality and the exponential integrability of full-mass potentials. BBEGZ Lemma 1.5 gives continuity. To apply their Theorem 10.1 as in the proof of Lemma 3.6, write the lifted density relative to smooth volume as $e^{\psi^+-\psi^-}$. Put the terms $a_i\log|s_i|^2$ for $a_i>0$ in $\psi^+$ and the terms $|a_i|\log|s_i|^2$ for $a_i<0$, together with $t\phi$, in $\psi^-$. Use smooth divisor metrics and absorb smooth terms into either function. Both are quasi-plurisubharmonic, and $e^{-\psi^-}\in L^p$ for some $p>1$ by boundedness of $\phi$, normal crossings and $a_i>-1$. The inverse image of the regular locus lies in the ample locus of the pullback class. There the trace bound controls the positive complex Hessian of the total weight $W$, hence its real Laplacian. Local Poisson estimates give $W\in W^{2,p}_{\rm loc}$ for every finite $p$, in particular local $C^{1,\alpha}$ regularity. On smaller balls the complex Hessians of local mollifications are uniformly bounded and converge almost everywhere. Their determinants converge to the prescribed density in the sense of measures by Bedford–Taylor continuity, so the determinant equation holds almost everywhere. The positive lower bound for that density then gives $mI\le W_{z\bar z}\le MI$ locally for some $0<m<M$.

Write $\mathcal H(N)$ for the complex Hessian associated with a real Hessian $N$. On this range $\log\det\mathcal H(N)$ agrees with the concave extension

$$
\inf_{mI\le A'\le MI}\left\{\log\det A'+\operatorname{tr}\big((A')^{-1}(\mathcal H(N)-A')\big)\right\}.
$$

It is uniformly elliptic on all real symmetric matrices: positive increments project to positive increments with one quarter the real trace. The log density is locally Hölder. Taking $p>2n$, the strong solution is a viscosity solution, so interior Evans–Krylov regularity and Schauder bootstrapping give smoothness. These bounds need not be uniform in $j$.

**Disintegration.** Use the dual energy inequality under disintegration on two normal projective klt Fanos with the sum of their ample rational anticanonical polarizations, continuous semipositive product metric and product adapted probability. For a finite-entropy law $\rho(dx\,dy)=\alpha(dx)\rho_x(dy)$ it gives, together with the entropy chain rule,

$$
\begin{aligned}
E_{12}(\rho)&\le E_1(\alpha)+\int E_2(\rho_x)\,d\alpha(x),\\
D_{12}(\rho)&=D_1(\alpha)+\int D_2(\rho_x)\,d\alpha(x).
\end{aligned} \tag{3}
$$

The first line is an equality for products. The second line and $aE\le D+C$ ensure integrability. At $t>0$, if the marginal and almost all conditional laws belong to specified classes, the joint objective is at most the sum of their two pressures. When both are finite, the joint deficit from this sum dominates the marginal deficit plus the mean conditional deficit. Thus equality forces the marginal and almost all conditional laws to optimize in their respective classes. Uniqueness in the second class then forces independence.

**2. A sphere with finite critical pressure and diverging optimizing energy.** On $\mathbb P^1$ let $K=\langle z\mapsto-z,\ z\mapsto1/z\rangle\simeq(\mathbb Z/2)^2$. Write $x=\log|z|^2$, $\vartheta=\arg z$. In the frame $z\partial_z$ take a smooth even convex weight $b(x)$ constant for $|x|\le a/3$ and equal to $|x|$ for $|x|\ge a$, where $a=1/100$. For instance convolve $\max(|x|,2a/3)$ with a smooth even probability kernel supported in $[-a/4,a/4]$. In ordinary tangent frames the weight is constant near the poles. It is also constant in the logarithmic frame near the other nonfree points $\pm1,\pm i$. We have $\nu_b\propto e^{-b}dx\,d\vartheta$.

**Subcritical pressure.** The round weight $k=2\log(2\cosh(x/2))$ has curvature $2\sigma$, where $\sigma=\nu_k$. Let $L(z,w)$ be minus the logarithm of squared chordal distance, with maximum distance one. Then $dd_z^c L=\sigma-\delta_w$. For a finite-entropy law $\mu$, the potential $-2L*\mu$ is bounded by entropy duality since $\sup_w\sigma(e^{cL(\cdot,w)})<\infty$ for $0<c<1$ by the logarithmic singularity and round symmetry. The curve energy formula gives

$$
E_k(\mu)=\tfrac12\int(-2L*\mu)(d\sigma-d\mu)=\mu^{\otimes2}L-\sigma^{\otimes2}L.
$$

Average $L(z,w)$ over the four images of $w$ under $K$, obtaining $L_K$. A sufficiently small ball contains at most two images counted with multiplicity, uniformly in $w$: otherwise a limit would have a stabilizer of order at least three. The distant terms are bounded. For two nearby images the exponential of their contribution to $sL_K$ is the geometric mean of the two exponentials with exponent $sL/2$; bound it by their arithmetic mean. The same bound with a constant covers fewer images. Thus $\sup_w\sigma(e^{sL_K(\cdot,w)})<\infty$ for $0<s<2$. Apply entropy duality for each $w$ and integrate in $w$ against $\mu$. For $K$-invariant $\mu$ this gives $sE_k-D_k\le C_s$. Changing to $b$ costs a bounded amount, so (1) gives optimizers for $1\le t<2$.

**Reflection on the cylinder.** Fix such a $t$ and any optimizer. Write $p$ for its density against $dy\,d\vartheta$, where $y=\log|z|=x/2$ and the angle has unnormalized length $2\pi$. Let $U=b+u$ be its total weight. Since $dd^c U=(\Delta U/4\pi)dy\,d\vartheta$ and the anticanonical degree is two, $\Delta U=8\pi p$. By (2),

$$
w=\log(8\pi t p),\qquad \Delta w+e^w=(t-1)\partial_y^2[b(2y)]\ge0.
$$

We use the cylindrical reflection argument from the proof of rotational symmetry for the logistic profile, here with period $\pi$. Reflect $w$ about any meridian to get $v$. On the adjacent strip of width $\pi/2$, $v=w$ on both sides by periodicity, and $v-w\to0$ uniformly at both ends by smooth positivity of the spherical density in pole coordinates. The strip and its reflection form one period. Thus the sum of the $e^w$ and $e^v$ areas of the strip is $4\pi t<8\pi$.

Here is the level-set calculation. For $r>0$ let $A(r),B(r)$ be the integrals of $e^w,e^v$ respectively on $\{d>r\}$ in the strip, where $d=v-w$. At a regular level the superlevel set is relatively compact in a simply connected bounded rectangle of $e^w$ area below $8\pi$. Bol's inequality applies there without assuming the superlevel set simply connected. Since $\Delta d=e^w-e^v$, the flux is $\int_{d=r}|\nabla d|\,d\ell=B-A$. The squared $e^{w/2}$-boundary length is at least $A(8\pi-A)/2$. Cauchy–Schwarz and coarea therefore give

$$
A(8\pi-A)\le-2A'(B-A),\qquad B'=e^rA',\qquad
\big[e^rA(8\pi-A)-B(8\pi-B)\big]'\le0.
$$

The area functions are locally absolutely continuous for $r>0$: on $\{d>0\}$ the Laplacian of $d$ is strictly negative, so near each critical point some first derivative has a regular zero set containing the critical set. The critical set thus has zero area and coarea integrates the derivatives. The bracket vanishes above the maximum and is consequently nonnegative at $0+$. A nonempty positive region would give $B(0+)>A(0+)$ and hence $A(0+)+B(0+)\ge8\pi$, impossible. Interchanging the two functions proves equality. All meridian reflections preserve the law. By (2) and inversion symmetry $U$ is radial and even in $x$.

**Uniqueness and escape.** The normalized Monge–Ampère density in $x$ is $U''/2$. Thus on $[0,\infty)$, $F=U'$ is the distribution function of $|x|$, with $F(0)=0$, $F(\infty)=1$. Also $F'(\infty)=0$ by (2) and $U=b+O(1)$. Taking the logarithmic derivative of $F'$ and then integrating the resulting equation gives

$$
F''=((t-1)b'-tF)F',\qquad
A=F'(0)=1-t/2+(t-1)\int_0^a(1-b')F'\,dx.
$$

Since $0\le b'\le1$ on this half-line, $F'\le Ae^x$ and

$$
1-t/2\le A\le\frac{1-t/2}{1-ae^a}. \tag{4}
$$

For two solutions let $M=\sup_{[0,a]}|F_1'-F_2'|$. Then $|A_1-A_2|\le aM$ and $|F_1-F_2|\le aM$ on this interval. Integrate the difference equation using $|(t-1)b'-tF_1|\le3$ and $\int_0^a F_2'\le1$. This gives $M\le(a+3a+2a)M$, hence $M=0$. Initial value uniqueness extends the equality, proving uniqueness of the law. As $t\uparrow2$, (4) and $F'\le Ae^x$ make the mass of each compact cylinder band tend to zero. Inversion symmetry gives the weak limit $(\delta_0+\delta_\infty)/2$. Testing first with $\min(L,N)$ and then letting $N\to\infty$ proves $E_k\to\infty$ and consequently $E_b\to\infty$.

**The endpoint bound.** For any rotation- and inversion-invariant finite-entropy law, let $R=|x|$ have density $f$ and let $R'$ be an independent copy. The exponential tail of the reference gives $\mathbb E R<\infty$ by entropy duality. The angular average of $\log|z-z'|^2$ is $\max(x,x')$; averaging also over the two independent signs gives $\tfrac12\max(R,R')$. Substitute this in

$$
L=\log(1+e^x)+\log(1+e^{x'})-\log|z-z'|^2.
$$

Using $\log(1+e^x)=\max(x,0)+O(1)$, the bounded change of weight and the reference density proportional to $e^{-b(r)}$ for $R$, we obtain with uniform errors

$$
2E_b=\mathbb E R-\tfrac12\mathbb E|R-R'|+O(1),\qquad
D_b=\mathbb E R-\mathsf H(f)+O(1),\qquad \mathsf H(f)=-\int f\log f.
$$

Extend $f$ by zero to the line and compare it to $e^{-|r-m|/2}/4$, where $m$ is a median. Nonnegativity of relative entropy and the minimizing property of a median give

$$
\mathsf H(f)\le\log4+\tfrac12\mathbb E|R-m|\le\log4+\tfrac12\mathbb E|R-R'|.
$$

In particular $tE_b-D_b\le2E_b-D_b\le C$ on all the subcritical optimizers just found. Since $E_b\ge0$, taking the supremum first in $1\le t<2$ and then over all finite-entropy $K$-invariant laws, or in the reverse order, gives $p_b^K(2)=\sup_{1\le t<2}p_b^K(t)<\infty$. No reflection argument or attainment at $2$ is needed.

**3. The surfaces and the quotient.** Let $W$ be the order-eight group of signed permutation matrices in the plane, with chamber $\mathcal C=\{x_1\ge x_2\ge0\}$. The actual anticanonical polytopes will be small, to control angular variation. After dilation their limiting support function will be linear on each chamber, to control the real variables.

Put $M=M_j=2j$, let $k$ be the nearest integer to $M/\sqrt2$, and set

$$
\mathcal N_j=W(M,1)\cup W(k,k-1),\qquad
P_j=\{p:n\cdot p\le M\text{ for all }n\in\mathcal N_j\}.
$$

Here $Wv$ denotes the orbit of $v$. The vectors $n/M$ tend in clusters to the axial and diagonal unit vectors. Hence the polygons converge in Hausdorff distance to

$$
P_0=\{p:\|p\|_\infty\le1,\ |p_1|+|p_2|\le\sqrt2\}.
$$

Write $h_P(x)=\max_{p\in P}x\cdot p$ and $h_j=h_{P_j}$, including $j=0$. For large $j$, $M>k$ and $2k-1>M+1$. Projection onto the first axis exposes just the pair $(M,\pm1)$ in the convex hull of $\mathcal N_j$, and projection onto the positive diagonal exposes just $(k,k-1),(k-1,k)$. By symmetry all the normals are vertices of that hull. They are primitive. Take the projective toric surface $Z=Z_j$ of the inward normal fan of $P_j/M$. All primitive facet constants of this last polygon are one, so it is the polytope of the ample $\mathbb Q$-Cartier divisor $-K_Z$. The surface cones are simplicial, giving only quotient singularities. In particular $Z$ is klt.

**A weight near the boundary and the reflection axes.** On the open torus let $x_{\mathrm{old}}=\log|z|^2$ coordinatewise and $x=x_{\mathrm{old}}/M$. In the logarithmic anticanonical frame $s=z_1\partial_{z_1}\wedge z_2\partial_{z_2}$ take the weight $B_j(x)$ obtained by convolving $\max(h_j,1/j)$ with a smooth radial probability kernel of radius $\rho_j<j^{-2}$. It is smooth, convex and $W$-invariant, with $\|B_j-h_j\|_\infty\le1/j+C\rho_j$ by the uniform slope bound. For each $j$ choose the radius small enough that the weight is constant near zero and locally depends only on the coordinate along the axis at every point of every reflection axis.

To see that this is possible, no facet normal is on a reflection axis. Each open half-axis lies inside a vertex normal cone for maximization, and its unique maximizing vertex is fixed by the reflection. After truncation from below, the closed regions where slopes other than zero and the two axial maximizing vertices are active have positive distance from the axis. Indeed a ball about zero has constant weight, on bounded sets one uses compactness, and at infinity the half-axis directions are separated from the other closed cones. There are only finitely many slopes and axes. A radius smaller than half the relevant distances and the radius of the constant ball suffices, even across the transition to the constant piece.

For a vertex $v\in P_j$ choose $m$ clearing denominators so $mP_j/M$ is a lattice polygon. On its vertex chart use the frame $s^m\chi^{mv/M}$ of $-mK_Z$, with $\chi^p$ the character of exponent $p$. Per unit power this subtracts $v\cdot x$ from the weight. Near the zero-dimensional orbit, the ratios $\chi^{m(v'-v)/M}$ for the other vertices $v'$ and for $v'=0$ tend to zero. Translation by the convolution window multiplies their moduli by bounded factors. Thus throughout the window the maximizing term is $v$, and the corrected weight is zero by symmetry of the kernel. Near a point of a one-dimensional orbit, only the two endpoints of the corresponding edge can contribute. After subtracting one endpoint's linear function the result is a smooth convex function of the log squared modulus of the ratio character for the other endpoint. That character is holomorphic and invertible near the point. These descriptions give a smooth semipositive weight on the compactification.

**Actions free in codimension one.** The torus translation $\tau=(-1,-1)$ commutes with $W$ and has no fixed points on the open torus. Each primitive fan ray has one odd and one even coordinate. The nonidentity point of order two on the corresponding stabilizer subtorus is therefore not $\tau$. No nonidentity element of $W$ preserves a fan ray, since none is on a reflection axis. Consequently a point of a one-dimensional orbit has trivial stabilizer under $W\times\langle\tau\rangle$.

Set $d(g)=0$ if $\det g=1$ and $d(g)=1$ otherwise. Let $\Gamma=W^2$ act on $Z^2$ by the first rule below and $K$ by the second, writing $a_1,a_2\in\mathbb Z/2$ for the exponents of sign change and inversion on the sphere:

$$
\begin{aligned}
(g_1,g_2)&\longmapsto(g_1\tau^{d(g_2)},g_2\tau^{d(g_1)}),\\
(a_1,a_2)&\longmapsto(\tau^{a_1},\tau^{a_2}).
\end{aligned}
$$

These are commuting actions since $d$ is additive modulo two and $\tau$ is central. Let $\Gamma$ act trivially on the sphere and put

$$
Y=Z^2/\Gamma,\qquad X=X_j=(\mathbb P^1\times Z^2)/(\Gamma\times K)=(\mathbb P^1\times Y)/K.
$$

We check each of the three quotient maps used here.

- For $Z^2\to Y$, if both lattice parts are nonidentity, each factor contributes at least one to the codimension of the fixed locus. A single nonidentity rotation has no eigenvalue one, so its fixed locus on the torus is finite and there is no boundary curve of fixed points. For a single reflection the other factor has the pure translation $\tau$, giving the required extra codimension.
- For the full quotient of $\mathbb P^1\times Z^2$, a nonzero $K$ component contributes codimension one on the sphere. The two surface actions cannot both be identity: compare first the lattice parts and then the translations.
- For $\mathbb P^1\times Y\to X$, the residual $K$ acts faithfully on $Y$. Otherwise $Z^2$ would be covered by the finitely many closed loci on which a fixed nonidentity translation pair agrees with some element of $\Gamma$. Irreducibility would force global agreement with one element, which the lattice parts and translations exclude. Thus the diagonal action is free in codimension one.

In contrast, $Y\to Y/K$ alone has a fixed divisor: on the subtorus $z_1=z_2$ of the first surface times the second surface, $(0,1)\in K$ acts as the element of $\Gamma$ with first part the coordinate swap and second part the identity. The image of its closure is a divisor in $Y$.

For the three maps used in the construction there is no divisorial ramification correction to the canonical class. Indeed, take a Cartier power of the upstairs anticanonical bundle killing all stabilizer characters on the fibres. A local frame nonzero at a point can be averaged over its stabilizer and transported along the orbit to give a descended frame. The descended bundle agrees on the free smooth locus with the corresponding anticanonical power and hence everywhere by normality and codimension two. Ampleness descends under a finite surjection. For any divisor over the quotient, normalize its model in the covering function field. At a divisor above it with ramification index $e$, the discrete valuation ring ramification coefficient $e-1$ gives upstairs log discrepancy $e$ times the downstairs log discrepancy. Hence the normal projective quotients $Y,X$ are klt Fanos with zero boundary. They are singular: the cone with adjacent rays $-(M,1),-(M,-1)$ has determinant of absolute value $2M$. At its fixed point only the identity and an axial reflection can preserve the cone in $W$. With a general point on the other surface the reflection is excluded by the cross translation, and a general sphere point excludes nonidentity $K$. Thus this singularity occurs even on the free locus of the covering action.

**Smooth descent of the metrics.** Invariance by itself would not imply smoothness on a quotient. Consider the projections of the stabilizer of a covering point to the individual factors; no factors are permuted. At nonfree points of the sphere and at toric zero-dimensional orbits we have constant weights in the frames described above. At one-dimensional orbits the projected stabilizer is trivial. On an open torus, a lift of a nonidentity rotation fixing the point forces its real logarithm to be zero, where the weight is locally constant. A nontrivial pure translation has no fixed point. In the remaining nontrivial case the projected stabilizer is generated by one reflection lift: distinct reflections multiply to a nonidentity rotation, and two lifts of the same reflection differ by a translation. In local coordinates $\log(z/z_0)$ at a fixed point $z_0$ this lift acts by the linear reflection. The weight locally depends only on the real part of the invariant holomorphic linear coordinate along its fixed direction.

The logarithmic frames, ordinary pole frames and corrected vertex frames at stabilized vertices transform under the stabilizer by constant roots of unity. After a common power these particular frames are invariant. Thus in descended frames the product weight $b+B_j+B_j$ on $X$ (just $B_j+B_j$ on $Y$) is a sum of constants, weights on factors with trivial projected action, and smooth convex functions of real parts of invariant holomorphic coordinates. The coordinates descend. This proves smooth semipositivity, also after pullback to any resolution. Denote the resulting weight on $X$ by $B$. On the free smooth locus above a flat open patch of the sphere its top curvature power vanishes, while the adapted volume is positive. Since $V>0$, the exclusion of the proportional case on p. 218 of Berman is satisfied.

**Optimization on the quotient.** On the free smooth locus the adapted probabilities correspond by anticanonical change of variables, the upstairs ones being products. For a degree-$d$ quotient map $\pi$ the normalized probabilities satisfy $\pi^*\nu_{\rm down}=d\nu_{\rm up}$ there. Every finite-entropy law $f\nu_{\rm down}$ lifts uniformly on the free fibres to the unique invariant lift $(f\circ\pi)\nu_{\rm up}$, with unchanged entropy. Conversely invariant finite-entropy laws arise this way. For the dual energy, averaging bounded test potentials upstairs under the finite group does not decrease the objective by concavity and invariance of the law. Invariant bounded potentials descend on the free smooth locus and extend on a resolution by removability for locally bounded plurisubharmonic functions in local frames. Pullback works the same way in reverse. Mixed Monge–Ampère products do not charge the omitted analytic sets, and both the numerator in the primitive and the volume multiply by the degree. Thus energy is unchanged as well, including for the intermediate quotient with singular covering space.

**4. Uniform angles for small polytopes.** In this step use the original lattice coordinates $x=\log|z|^2$ and normalized angular Haar measure $d\vartheta$. Consider a $d$-dimensional projective klt toric Fano with anticanonical polytope $0\in P^\circ$, $P\subset\{|p|\le\epsilon\}$, and a smooth semipositive torus-invariant background $B$. We may impose invariance under a finite group preserving the background and normalizing the compact torus. For fixed $d,T>0$ and $\epsilon$ sufficiently small depending only on $d,T$, we show for each $0<t\le T$ that finiteness of pressure with the additional restriction of torus invariance implies finiteness without it, and that every optimizer without that restriction has uniform conditional angles.

**Real Monge–Ampère measures and a mixed energy identity.** For any bounded potential the total weight $U=B+u$ satisfies $U=h_P+O(1)$ in the logarithmic frame. Here $\nu_B\propto e^{-B}dx\,d\vartheta$. By the toric correspondence of Berman–Berndtsson, angle-independent total weights are convex with slopes in $P$, and the normalized Monge–Ampère measure is

$$
q_U=\frac{\det D^2 U}{|P|}\,dx\,d\vartheta
$$

in the smooth case, with the real Monge–Ampère measure understood in the Alexandrov sense in general. For a coercive convex solution with density locally bounded above and away from zero, surround any point by a bounded sublevel domain $\{U<c\}$. The function $U-c$ has zero boundary values and the density bounds hold on the closure. Caffarelli's interior theorem as stated in Berman–Berndtsson, Theorem 2.24, gives strict convexity and local $C^{1,\alpha}$ regularity, and smoothness if the density is smooth. This applies in particular in real dimension four.

For two total weights $U,V$ from bounded potentials put $F=U-V$, $\omega_U=dd^cU$, $q_U=\omega_U^d/V_\theta$, where $V_\theta=\int\theta^d$. By BBEGZ (1.4),

$$
\int(-F)(dq_U-dq_V)=\frac1{V_\theta}\sum_{k=0}^{d-1}\int dF\wedge d^cF\wedge\omega_U^k\wedge\omega_V^{d-1-k}. \tag{5}
$$

All terms are nonnegative. When both weights are smooth on the open torus, $V$ is angle-independent and $H=D^2 V>0$, the $k=0$ term is

$$
\frac1d\int\left(|\nabla_x F|_{H^{-1}}^2+\tfrac14|\nabla_\vartheta F|_{H^{-1}}^2\right)dq_V,\qquad |v|_A^2=v^TAv. \tag{6}
$$

Indeed $\partial_{\log z_i}=\partial_{x_i}-(i/2)\partial_{\vartheta_i}$, and the real symmetric inverse Hessian cancels the imaginary cross terms. There is no missing boundary mass. Locally on a resolution shift the two bounded plurisubharmonic weights by the same constant to make them nonnegative. Then $F^2=2U^2+2V^2-(U+V)^2$, so $dF\wedge d^cF=dd^c(F^2/2)-Fdd^cF$, wedged with the mixed powers, is controlled by Bedford–Taylor products of bounded plurisubharmonic functions, which do not charge analytic sets.

**Two angular moment bounds.** Write a bar for angular averaging and $h=U-\bar U$; $U$ need not be convex in the real variables. For almost every $x$ we claim, with constants depending only on $d,T$,

$$
\overline{e^{T|h|}}\le C,\qquad \overline{h^2e^{T|h|}}\le C\overline{h^2}. \tag{7}
$$

Fix all but one complex coordinate. On the cylinder $y=\log|z_i|$, $\vartheta_i\bmod 2\pi$, let $\lambda=\Delta U\ge0$, using ordinary angular length for this Laplacian. The circular mean is convex in $y$ and its slopes are in $[-2\epsilon,2\epsilon]$ by the growth at both ends. Thus $\lambda$ has total mass at most $8\pi\epsilon$. Subtracting this circular mean from $U$ gives

$$
\frac1{2\pi}\int\log\left|1-e^{-|y-y'|+i(\vartheta_i-\vartheta_i')}\right|\,d\lambda(y',\vartheta_i').
$$

Indeed for nonzero Fourier mode $k$ the fundamental solution is $-e^{-|k||y|}/(2|k|)$, and at most linear growth at both ends excludes homogeneous terms. The kernel has uniformly bounded angular $L^1$ norm, so the distributional identity holds on almost every slice.

The kernel $\log|1-re^{i\vartheta}|$, $0\le r\le1$, also has uniformly bounded mean oscillation on arcs. For $r\le1/2$ it is bounded; otherwise the modulus is comparable to $1-r+\operatorname{dist}(\vartheta,0)$ in circular distance. On an arc $I$ at distance at least $|I|$ from zero the ratio of these quantities is bounded. Otherwise subtract $\log(1-r+|I|)$ and scale by $|I|$; the positive part is bounded and the negative part is bounded by a constant plus $|\log|s||$ in the scaled distance $s$ from zero. This gives single-angle mean oscillation $O(\epsilon)$. On product cubes telescope successive coordinate averages, using their $L^1$ contraction. By Fubini and countability of dyadic cubes, for almost every fixed $x$ the mean oscillation of $h$ on every dyadic cube is at most $b_*=C_d\epsilon$.

From any dyadic root $Q$ stop at the first subcubes where the average of $|h-h_Q|$ exceeds $2b_*$, with $h_Q$ the mean on $Q$. Their total fraction is at most $1/2$, and the means jump by at most $2^{d+1}b_*$ by the parent bound. Iterate inside the stopped cubes. After $k$ generations the remaining fraction is at most $2^{-k}$, and outside it the deviation from $h_Q$ is at most $2b_*+k2^{d+1}b_*$ almost everywhere by differentiation. Take $b_*<1$ with $\exp((2T+1)2^{d+1}b_*)<3/2$. Summing the geometric bound gives a uniform exponential moment of order $2T+1$ about the mean on every root. The full angular mean is zero, proving the first bound in (7).

To retain the relative factor in the second bound, stop instead where the average of $|h|$ first exceeds one, starting at the full cube whose average of $|h|$ is at most $b_*$. The stopped cubes are disjoint and their total fraction is at most $\overline{h^2}$ by Jensen. Their means have modulus at most $2^d$. Hence the preceding exponential estimate bounds the average of $h^2e^{T|h|}$ on each by a constant. Outside them $|h|\le1$ almost everywhere, proving (7).

The finite group normalizes the torus, so angular averaging preserves its invariance condition. The Haar average $\bar u$ of a bounded test potential is again a bounded test potential by upper semicontinuity and the local submean inequality. For each rotation $a$ the supporting-plane inequality gives

$$
\mathcal E_B(u)=\mathcal E_B(a^*u)\le\mathcal E_B(\bar u)+\int(a^*u-\bar u)\,d\mathrm{MA}_B(\bar u).
$$

The last integral averages to zero by boundedness and Fubini. Hence $\mathcal E_B(u)\le\mathcal E_B(\bar u)$, and (7) gives $\nu_B(e^{-tu})\le C\nu_B(e^{-t\bar u})$. Thus by (2) removing torus invariance increases pressure by at most $\log C$. This proves finiteness, but not yet invariance of optimizers.

**Using both gradients.** For an optimizer $q=q_U$, (2) gives

$$
dq=m e^{-th}dx\,d\vartheta,\qquad m=Z^{-1}e^{-t\bar U+(t-1)B},
$$

where $Z$ normalizes $q$. By Jensen and (7) the angularly averaged law $\bar q$ has density between $m$ and $Cm$. Both $\bar U$ and $B$ have slopes in $P$, so $|\nabla\log m|\le C_T\epsilon$. Take an angle-independent weight $V$ with $q_V=\bar q$. Indeed $u$ is bounded by step 1, so $\bar q$ is comparable to the tame adapted probability. BBEGZ Lemma 1.5 and uniqueness give a bounded invariant potential. Thus $V=h_P+O(1)$ is coercive, and the smooth positive density on the open torus gives a smooth positive definite $H=D^2V$ by the sublevel argument above.

Omitting $dx\,d\vartheta$ in the integrals, set

$$
N=\int h^2m,\qquad D_*=\int\left(|\nabla_xh|_{H^{-1}}^2+|\nabla_\vartheta h|_{H^{-1}}^2\right)m,\qquad K_*=\int h^2\operatorname{tr}(H)m.
$$

The left side of (5) is exactly $-\int h\,dq=\int h(1-e^{-th})m\le CN$ by the second estimate in (7), since $q$ and $\bar q$ have the same real marginal. On the right retain (6). Subtracting the angular mean from the $x$-gradient only decreases the squared integral there, and $dq_V\ge m\,dx\,d\vartheta$. Hence $D_*\le CN$.

For $g(s)=s|s|$ one has $|a-b|^2\le2|g(a)-g(b)|$. At fixed $x$ the mean squared difference of $h$ at two independent angles is $2\overline{h^2}$. Apply the angular $L^1$ Poincaré inequality to $g(h)$ to get $\overline{h^2}\le C_d\overline{|h||\nabla_\vartheta h|}$. Using $|v|^2\le\operatorname{tr}(H)|v|_{H^{-1}}^2$ and Cauchy–Schwarz gives the first of the bounds

$$
N^2\le C D_*K_*,\qquad K_*\le C_T\epsilon^2N+C\epsilon\sqrt{K_*D_*}. \tag{8}
$$

For the second, insert a smooth radial cutoff $0\le\chi_R\le1$, equal to one up to radius $R$ and zero beyond $2R$, in $K_*$ to obtain $K_R$. Integrate $\Delta V$ by parts in $x$. Since $|\nabla V|\le\epsilon$, the terms differentiating $\chi_R,m,h^2$ are bounded respectively by $C\epsilon N/R$, $C_T\epsilon^2N$ and $2\epsilon\sqrt{K_R D_*}$. Absorb half of $K_R$ and use Fatou to get $K_*\le C\epsilon^2(N+D_*)$; we can now remove the cutoff to get (8). Thus $N^2\le C\epsilon^2D_*(N+D_*)$, giving $N\le C\epsilon D_*$ for $\epsilon\le1$. Together with $D_*\le CN$ this forces $N=0$ for sufficiently small $\epsilon$. Equation (2) then gives uniform conditional angles for every optimizer. The smallness condition is independent of the volume of $P$ and the bound on the potential.

**5. The joint real problem for the two surfaces.** Restrict on $Z_j^2$ to $\Gamma$-invariant laws with uniform conditional angles. The compact torus and $\Gamma$ generate a compact group, and the cross translations disappear under angular averaging. Thus the real symmetry is exactly $W^2$. Now take $x=x_{\mathrm{old}}/M$, $p=Mp_{\mathrm{old}}$, preserving the pairing, and write

$$
P=P_j\times P_j,\quad h=h_P,\quad B(x)=B_j(x^{(1)})+B_j(x^{(2)}),\quad \pi=\frac{dp}{|P|}\ \text{on }P.
$$

Here $h$ is the sum of the two copies of $h_j$ and $\|B-h\|_\infty=o(1)$. Write $U^*(p)=\sup_x(p\cdot x-U(x))$. The angle-independent bounded potentials correspond exactly to convex total weights $U=h+O(1)$: the converse uses extension in local frames from the open torus by bounded plurisubharmonic removability. The normalized primitive is $\pi(B^*-U^*)$ by Berman–Berndtsson (2.11), dividing the real energy by $4!|P|$. Indeed the volume in the original lattice coordinates is $4!|P|/M^4$, and $dp_{\mathrm{old}}=M^{-4}dp$ gives the same normalized polytope integral. The factor $M^4$ from $dx_{\mathrm{old}}$ cancels in probability ratios. For $t>0$, by (2) the restricted pressure, less the constant $t\pi B^*-\log\int e^{-B}dx$, is

$$
\sup_U\{\log Z(U)-t\pi U^*\},\qquad
Z(U)=\int_{\mathbb R^4}e^{-tU+(t-1)B}\,dx, \tag{9}
$$

with $U$ as above and $W^2$-invariant. The bounded dual potential of every restricted optimizer gives a maximizing weight in (9), with real probability density

$$
q=Z(U)^{-1}e^{-tU+(t-1)B}. \tag{10}
$$

**Uniform growth.** Normalize $U(0)=0$. Symmetry and the slope bound give $0\le U\le h$. Let $c_j$ be the centroid of $P_j\cap\mathcal C$. The limiting chamber polygon has successive vertices

$$
0,\quad (1,0),\quad (1,\sqrt2-1),\quad (1/\sqrt2,1/\sqrt2).
$$

The diagonal from zero to the third vertex divides it into triangles of equal area. Averaging their centroids gives $x\cdot c_0/h_0(x)=(3+1/\sqrt2)/6$ on both extreme rays of $\mathcal C$. Since $h_0$ is linear on this chamber, convergence of the centroids and uniform convergence of the support functions on unit vectors give $x\cdot c_j\ge0.56h_j(x)$ on $\mathcal C$ for all large $j$. For $x\in\mathcal C^2$ average $U(x)+U^*(p)\ge x\cdot p$ over $P\cap\mathcal C^2$. The average of $U^*$ is $\pi U^*$ by symmetry. Adding the two block estimates and reflecting gives

$$
U(x)+\pi U^*\ge0.56h(x)\qquad(x\in\mathbb R^4).
$$

Set $T=2.1$. For $1\le t\le T$ the integrand of $e^{-t\pi U^*}Z(U)$ is at most $C e^{-(1-0.44t)h}$, with $1-0.44t\ge0.076$. Since $h$ is uniformly comparable to $|x|$, the restricted pressure is finite at $T$ and (1) gives attainment on $[1,2]$. The trial $U=h$ gives a uniform lower bound for (9), as $h^*=0$ on $P$. For an optimizer the integral of the combined integrand over a fixed sufficiently large ball is therefore bounded below by a positive constant. On that ball the integrand is at most $C e^{-t\pi U^*}$, since $U\ge0$. Thus $0\le\pi U^*\le C$.

For each fixed $0<\eta<1$, every point of $(1-\eta)P$ is the centre of a ball in $P$ of radius bounded below independently of $j$, since the polytopes contain a common ball about zero. Convexity, averaging over that ball and $U^*\ge0$ give $U^*\le C_\eta$ on $(1-\eta)P$. Taking conjugates shows that

$$
(1-\eta)h-C_\eta\le U\le h. \tag{11}
$$

The same bounds hold after taking a convex combination of two optimizing conjugates and conjugating back. Such combinations remain nonnegative and vanish at $p=0$, so the normalization at $x=0$ is preserved as well.

**A strict variance inequality.** Fix the whole family of constants $C_\eta$ just obtained. Consider any smooth $W^2$-invariant convex $U$ with $U(0)=0$, $H=D^2U>0$ and (11) for these constants. Define $q$ by (10); we do not require it to be the Monge–Ampère density of $U$. There exist $\kappa>0$ and $j_0$ such that for every $j\ge j_0$, every $1\le t\le2$, all these $U$ and all smooth invariant $f\in L^2(q)$,

$$
(t+\kappa)\operatorname{Var}_q f\le\int |\nabla f|_{H^{-1}}^2 q\,dx. \tag{12}
$$

Suppose otherwise. Take a sequence $j\to\infty$, $t_j\to t\in[1,2]$, with weights $U_j$, Hessians $H_j$, densities $q_j$ and invariant $f_j$ of mean zero and norm one in $L^2(q_j)$ such that $G_j=|\nabla f_j|_{H_j^{-1}}^2$ satisfies $\int G_j q_j\,dx\le t_j+o(1)$. Write $h,B$ for the varying support and background in (9). By (11) with $\eta<1/2$, the normalizing integrals have uniform positive upper and lower bounds, $q_j\le Ce^{-c|x|}$, and $q_j$ is uniformly bounded away from zero on compact sets. The upper bound $U_j\le h$ and convexity bound the slopes in $P$. Passing to a subsequence, $U_j$ converges locally uniformly, and $q_j$ converges locally uniformly to a positive probability density $q$. Gradients of convex functions converge at differentiability points of the limit under local uniform convergence. Applied to $U_j$ and $B$, this shows that $\nabla\log q_j$ are uniformly bounded and converge almost everywhere to $\nabla\log q$.

**Tightness and local compactness.** For a unit vector $\xi$, radial secant slopes and (11) give

$$
0\le h(\xi)-\partial_r U_j(r\xi)\le\eta h(\xi)+C_\eta/r.
$$

First choosing $\eta$ small and then $R$ large gives $\int_R^\infty \xi^TH_j(r\xi)\xi\,dr\le\alpha_R\downarrow0$ uniformly in $j,\xi$, with the same bound for the slope deficit at $R$. Put $w(r)=r^3q_j(r\xi)$. Since $\partial_r B(r\xi)\le h(\xi)$, at sufficiently large radii

$$
(\log w)'\le3/r-h(\xi)+t_j\alpha_r\le-c<0.
$$

For $R/2\le s\le R\le r$, matrix Cauchy–Schwarz along the ray gives

$$
|f_j(r\xi)|^2\le2|f_j(s\xi)|^2+2\alpha_{R/2}\int_s^r G_j(u\xi)\,du.
$$

Integrate against $w(r)$ for $r\ge R$. After exchanging integrals use $\int_{\max(R,u)}^\infty w(r)\,dr\le w(u)/c$ for $u\ge s$, also taking $u=s$ for the first term. Average uniformly in $s\in[R/2,R]$ and integrate in directions. This gives $\int_{|x|>R}f_j^2q_j\,dx\le C/R+C\alpha_{R/2}$.

On a segment $I$ parallel to coordinate $k$, $\int_I\partial_{kk}U_j\le2\sup|\nabla U_j|\le C$. Thus the squared difference of endpoint values of $f_j$ is at most $C\int_I G_j$. Join two points of a cube $Q$ of side $\delta$ by four successive coordinate segments. Integrating over $Q\times Q$ bounds the integral of their squared difference by $C\delta^5\int_Q G_j$. Dividing by $2|Q|$ gives

$$
\int_Q |f_j-(f_j)_Q|^2\,dx\le C\delta\int_Q G_j\,dx
$$

with $(f_j)_Q$ the Lebesgue mean. On each compact box the densities have a common positive lower bound, so the $f_j$ admit uniform $L^2$ approximation by functions constant on grid cubes. Finite-dimensional compactness and a diagonal subsequence give strong local $L^2$ convergence to an invariant $f$. By the tail estimate, $\int f^2q\,dx=1$ and $\int f q\,dx=0$.

**Passing to the limit on tests.** Write $L_j=\Delta+\nabla\log q_j\cdot\nabla$, and $L$ for the analogous operator for $q$. For smooth compactly supported invariant $g$, $L_jg\to Lg$ strongly in $L^2$ on its support. Integration by parts and matrix Cauchy–Schwarz give

$$
|\langle f_j,L_jg\rangle_{q_j}|^2\le(t_j+o(1))\int|\nabla g|_{H_j}^2q_j\,dx.
$$

The integrated weighted Bochner identity, using $-D^2\log q_j=t_jH_j-(t_j-1)D^2B$, gives

$$
t_j\int|\nabla g|_{H_j}^2q_j\,dx
=\|L_jg\|_{q_j}^2-\|D^2g\|_{q_j}^2+(t_j-1)\int|\nabla g|_{D^2 B}^2q_j\,dx,
$$

where the Hessian norm uses the sum of squared entries. The last term tends to zero. Indeed the positive matrix measures $D^2B$ converge distributionally to the Hessian of the sum of the two copies of $h_0$. Their local trace masses are uniformly bounded by the slope bound, by testing the trace against a cutoff. Thus we may pair them with the locally uniformly converging compactly supported coefficients $q_j\nabla g\otimes\nabla g$. Integration by parts on each chamber shows that the limiting Hessian is supported on walls, with rank-one density in the normal direction there: the gradient jumps only in that direction. Intersections of walls carry no additional mass. Reflection invariance makes the normal derivative of $g$ vanish on every wall. We conclude that

$$
|\langle f,Lg\rangle_q|^2\le\|Lg\|_q^2-\|D^2g\|_q^2.
$$

Such $Lg$ are dense in the mean-zero invariant subspace of $L^2(q)$. They have zero mean since $qLg=\operatorname{div}(q\nabla g)$. If an invariant $v\in L^2(q)$ is orthogonal to them, averaging arbitrary tests over the group gives $\Delta(qv)=\operatorname{div}(v\nabla q)$ in distributions. The density is positive and locally Lipschitz, so the right side is the divergence of a locally $L^2$ vector field. Interior Poisson estimates give $qv\in H^1_{\mathrm{loc}}$, hence also $v\in H^1_{\mathrm{loc}}$. Now $\operatorname{div}(q\nabla v)=0$. Testing with $\chi_R^2v$ gives $\int_{|x|\le R}|\nabla v|^2q\,dx\le CR^{-2}\|v\|_q^2$, so $v$ is constant.

Choose tests with $Lg_k\to f$ in $L^2(q)$. Since $\|f\|_q=1$, the limiting inequality forces $\|D^2g_k\|_q\to0$. The mean of $\nabla g_k$ on each ball centred at zero vanishes by symmetry. Local Poincaré, the local two-sided density bounds and bounded drift then imply $Lg_k\to0$ locally in $L^2$, contradicting $\|f\|_q=1$. This proves (12) uniformly on the entire interval, including sequences tending to either endpoint.

**Strict concavity along a segment of conjugates.** Suppose at the same $t\in[1,2]$ there are two different restricted maximizing laws, with normalized total weights $U_0,U_1$. By (2) and the real Monge–Ampère formula these are smooth with positive definite Hessians on $\mathbb R^4$, since $\det D^2U_i=|P|q_i>0$. Because $U_i=h+O_j(1)$, each $U_i(x)-p\cdot x$ is coercive for $p\in P^\circ$. Thus $\nabla U_i$ is a diffeomorphism onto $P^\circ$: its image is open in $\mathbb R^4$, contained in $P$, and contains every interior slope. For $0<s<1$ put

$$
U_s=\big((1-s)U_0^*+sU_1^*\big)^*.
$$

The conjugates are bounded on $P$, infinite off it, and smooth with positive definite Hessians in its interior. Their convex combination is closed convex, so is exactly $U_s^*$. Its gradient is a diffeomorphism onto $\mathbb R^4$. Indeed as $p$ approaches the boundary, $x_i=\nabla U_i^*(p)$ satisfy $|x_i|\to\infty$, and Fenchel equality gives

$$
p\cdot x_i=U_i(x_i)+U_i^*(p)\ge c|x_i|-O_j(1).
$$

This prevents cancellation in the combined gradient. It is therefore proper, injective by strict convexity and locally invertible, so its image is open and closed. Consequently $U_s$ is jointly smooth in $s,x$ by the inverse function theorem, has positive definite Hessian, and satisfies (11) with the fixed constants. It belongs to the class in (9). Differentiating at $p=\nabla U_s(x)$ gives

$$
\dot U_s=(U_0^*-U_1^*)(p),\qquad
\ddot U_s=|\nabla\dot U_s|_{(D^2U_s)^{-1}}^2.
$$

For these fixed endpoints put $D=\sup_P|U_0^*-U_1^*|<\infty$. Since $|\dot U_s|\le D$ and $\ddot U_s\ge0$, on any compact subinterval $I\subset(0,1)$ we have $\int_I\ddot U_s(x)\,ds\le2D$ uniformly in $x$. Multiplication by the common integrable exponential bound from (11) justifies two distributional differentiations of the integral by Fubini. Thus $Z(U_s),\log Z(U_s)\in W^{2,1}_{\mathrm{loc}}(0,1)$. With $q_s$ defined by (10), (12) applied to the bounded invariant $\dot U_s$ gives almost everywhere

$$
\frac{d^2}{ds^2}\log Z(U_s)
=t^2\operatorname{Var}_{q_s}\dot U_s-t\int\ddot U_s q_s\,dx
\le-t\kappa\operatorname{Var}_{q_s}\dot U_s<0.
$$

Indeed if $\dot U_s$ were constant, surjectivity onto $P^\circ$ would make the conjugates differ by a constant there. Each original weight attains its conjugate supremum at an interior slope, so they too would differ by a constant, giving the same law by (10). The other term in (9) is affine in $s$, and uniform variation of the conjugates on $P$ gives continuity up to the endpoints. Strict concavity would make interior values greater than the two maximizing endpoint values, a contradiction. This proves uniqueness for all $t\in[1,2]$ for the same sufficiently large $j$.

In fact the unique joint law is a product. With uniform angles the two real blocks are separately $W$-invariant. Conditioning on the first block thus gives almost surely a second-block law with uniform angles and $W$-invariant real part. By (3) and independent products, the joint restricted pressure is twice the single-block pressure with these restrictions. The latter is finite at $T$ and attained on $[1,2]$ by (1). The square of any single-block optimizer must be the unique joint optimizer, proving single-block uniqueness as well.

**6. From a fixed quotient to every energy shell.** Fix any sufficiently large finite $j$ so that step 5 holds and the actual polytope $(P_j/M_j)\times(P_j/M_j)$, of radius $O(1/M_j)$, meets step 4 with $d=4$, $T=2.1$. All weights were chosen before optimizing. Step 5 gives finite pressure at $T$ in the angle-independent $\Gamma$-invariant class. Steps 4 and 3 therefore give $p_Y(T)<\infty$. By (1) there are optimizers on $Y$ for $1\le t\le2$. Every such optimizer lifts to a law with uniform angles by step 4, hence is unique by step 5. In particular it is preserved by the residual $K$ action. We use only finiteness at $T$, not uniqueness there, and have proved uniqueness of maximizers, not of arbitrary stationary laws.

**Pressure on $X$.** On $\mathbb P^1\times Y$ impose only diagonal $K$-invariance. The sphere marginal must be $K$-invariant, but the conditional laws on $Y$ given the sphere point need not be invariant. Apply (3) with the unrestricted pressure on $Y$. Conversely the product of any invariant sphere competitor with the optimizing law on $Y$ descends. Consequently

$$
p_X(t)=p_b^K(t)+p_Y(t)\qquad(1\le t\le2).
$$

Thus $p_X(2)<\infty$. For $1\le t<2$ the equality conditions in (3) give the unique optimizer $\mu_t$ among all finite-entropy laws on $X$. Its lift is the product of the two optimizers. By additivity on products, nonnegativity and step 2, $e(t)=E_B(\mu_t)\to\infty$ as $t\uparrow2$. If $\mu_*$ optimized at $2$, adding the two optimality inequalities at $t$ and $2$ would give $(2-t)(E_B(\mu_*)-e(t))\ge0$, an impossibility. For $s>2$,

$$
p_X(s)\ge p_X(t)+(s-t)e(t),\qquad p_X(t)\ge0
$$

by testing $\mu_t$ and $\nu_B$, respectively. Hence $p_X(s)=+\infty$. The same slope comparisons give nonattainment at $2$ and infinite pressure above $2$ for $p_b^K$ as well.

**Kähler–Einstein metric and automorphisms.** At $t=1$, (2) is the Kähler–Einstein equation. The resulting weak Kähler–Einstein metric on the klt Fano $X$ implies K-polystability by Liu–Xu–Zhuang, Theorem 5.2, with zero boundary. By BBEGZ, Definition 4.2 and Theorem 4.8, every Kähler–Einstein probability minimizes $D_B-E_B$: changing from $A$ to $B$ adds only a constant. Hence $\mu_1$ is the unique such probability. Every automorphism preserves it, thus also the anticanonical metric that it induces on the regular locus and the resulting $L^2$ inner product on the sections of a very ample anticanonical multiple. The inner product is finite by continuity of the metric and positive definite by positivity of the volume on the regular locus. In the complete very ample embedding the automorphism group is a closed complex algebraic subgroup of the projective linear group and is contained in a projective unitary group. Its complex Lie algebra is therefore zero, so it is finite.

Berman's (1.13) now gives $e_c=e(1)$. The background is not Kähler–Einstein, so $\nu_B\ne\mathrm{MA}_B(0)$ and $e_0=E_B(\nu_B)>0$. Also $\mu_1\ne\nu_B$, since otherwise (2) would force a constant potential. Comparing with $\nu_B$ at $t=1$ gives $e_c\ge e_0+D_B(\mu_1)>e_0$.

**The other slopes and continuity.** For $0<t<1$, (1) gives attainment and (2) gives Aubin's equation $\operatorname{Ric}\omega=t\omega+(1-t)\theta$. Berman's Theorem 6.1 applies to this Fano background with $\operatorname{Ric}\nu_B=\theta\ge0$ and $\beta=-t\in(-1,0)$, giving uniqueness. For $t\le0$, convexity and nonnegativity of $E_B$ and strict convexity of $D_B$ make the objective strictly concave and bound it above by $-D_B$. Entropies on maximizing sequences are bounded, so again a unique optimizer exists. In particular $\mu_0=\nu_B$ and $e(0)=e_0$.

The zero-energy law $\lambda=\mathrm{MA}_B(0)$ has finite entropy. On a resolution it has bounded smooth nonnegative density against smooth volume, $a\log a$ extends continuously to zero, and the logarithms of the divisor factors in the adapted density are locally integrable against smooth volume. Comparing with $\lambda$ gives

$$
|t|e(t)+D_B(\mu_t)\le D_B(\lambda)\qquad(t\le0),
$$

so $e(t)\to0$ as $t\to-\infty$. Near any fixed $t<2$, the optimizing entropies are uniformly bounded: use (1) with a larger positive slope of finite pressure on the positive side and the preceding estimate on the nonpositive side. If $t_i\to t$, compactness, energy continuity on entropy sublevels and lower semicontinuity of entropy allow passage to the optimizing inequalities against every fixed finite-entropy competitor. Every weak cluster point therefore optimizes at $t$. Uniqueness implies $e(t_i)\to e(t)$, including at $0$ and $1$.

**Strict concavity on exact shells.** The two end limits and continuity supply, for each $e>0$, some $t<2$ with $e(t)=e$. Write $I=-S_B$. Directly from the shell definition,

$$
I(s)\ge ts-p_X(t)\quad(s>0),\qquad I(e)=te-p_X(t)=D_B(\mu_t).
$$

Thus every positive shell has a finite minimum entropy cost, attained only by $\mu_t$ since any other minimizer would also optimize at $t$. The affine lower supports touch everywhere, so $I$ is convex. On a nontrivial affine interval a support at an interior point would also touch at different energies in that interval. Their attaining laws would optimize at the same slope $t$, contradicting uniqueness. Hence $S_B$ is strictly concave on $(0,\infty)$.

**References**

- [Question + Result] [R. J. Berman, Beijing J. Pure Appl. Math. 3 (2026), 217–285](https://doi.org/10.4310/BPAM.260420235225) — Question after Corollary 1.5, p. 224. Fixed data, exclusion of proportional volume and compatibility, pp. 218–219; exact shells (1.8), p. 220; semipositive log terminal Fano setting, (1.11), (1.13) and the qualification in Theorem 1.4, pp. 222–223. For the sign in (4.6) and §4.1.5, p. 248, see step 1 and the $I-J$ convention in §4.1.9, p. 251. Sections 4.1.7–8, p. 250, identify the singular setting on a resolution. Theorem 6.1, p. 255, gives uniqueness for $-1<\beta<0$ with compatible semipositive background.
- [Result] [Berman–Boucksom–Guedj–Zeriahi, arXiv:0907.4490v1](https://arxiv.org/abs/0907.4490v1) — For the operator and volume conventions see pp. 7, 12–13. Formula (2.1), Proposition 2.1 and (2.6), p. 13, give the sign, cocycle and translation law of the concave primitive. Theorems 4.1 and 4.7, pp. 25 and 27, characterize dual attainment and finite energy in a big class, here on a resolution with Monge–Ampère mass normalized to one.
- [Result + Method] [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, arXiv:1111.7158v3](https://arxiv.org/abs/1111.7158v3) — For a normal projective variety with an ample reference, (1.1)–(1.2), (1.4), (1.6), (1.8)–(1.9), pp. 9–11, give the energy formulas, mixed gradient identity and duality. Theorem 1.1, Definition 1.3, Proposition 1.4 and Lemma 1.5, pp. 7–8, give full-mass exponential integrability and continuity for tame data. Definition 2.5, p. 15, Theorem 2.17 and Lemma 2.18, pp. 18–19, give compactness, continuity of energy and the entropy bound. Lemma 3.2, p. 21, treats adapted klt measures. Step 1 adapts the regularity argument of Lemma 3.6, pp. 22–23, using Theorem 10.1, p. 44, on the ample locus for a bounded solution with quasi-plurisubharmonic density factors and integrable negative factor of order greater than one. Definitions 3.5 and 4.2 and Theorem 4.8, pp. 22, 24 and 26, identify Kähler–Einstein volumes with Mabuchi minimizers for log Fano pairs.
- [Result] [Gui–Moradifam, arXiv:1605.06481v3](https://arxiv.org/abs/1605.06481v3) — Proposition 2.1, (2.1)–(2.2), p. 7, gives Bol's boundary inequality for relatively compact regular superlevel sets inside a simply connected rectangle with $\Delta w+e^w\ge0$ and $\int e^w\le8\pi$.
- [Result] [Berman–Berndtsson, arXiv:1207.6128v1](https://arxiv.org/abs/1207.6128v1) — Propositions 3.2–3.3 and (3.9)–(3.10), pp. 32–33, identify the zero-boundary toric Fano polytope, bounded toric metrics and adapted volume. Sections 2.2–2.3, pp. 11–12, and Proposition 2.9, (2.11), p. 15, give the real Monge–Ampère normalization and conjugate integral formula for weights of support-function growth. Theorem 2.24, p. 26, states Caffarelli's interior regularity on bounded convex domains with zero boundary values, used on sublevels with density bounded above and away from zero, smooth for the Hessian calculation.
- [Result] [Liu–Xu–Zhuang, arXiv:2102.09405v3](https://arxiv.org/abs/2102.09405v3) — Theorem 5.2, pp. 34–35, implies K-polystability from the existence of a weak Kähler–Einstein metric for the complex log Fano pair $(X,0)$.
