# Proof `R-FZ9T64IA`

<!-- navigation -->
[Statement](../README.md) `R-FZ9T64IA` · [Q-1F9XDH5M](../../../public-questions/two-cone-quantum-sphere.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Lacoin–Rhodes–Vargas use $Q=2/\gamma+\gamma/2$ and $\gamma/2<\alpha<Q$, which holds for all small $\gamma$. Set $W=2-\chi$, $\epsilon=\gamma^2$ and $D=W+\epsilon/2=\gamma(Q-\alpha)$. Their cylinder has angular period $2\pi$. Its radial process consists of independent variance-one Brownian motions with drift $-D/\gamma$ conditioned to stay negative, entering at zero. For independent unconditioned standard motions combined into $B$, $B(0)=0$, set on each half-line with outward coordinate $t\ge0$
$R_D(u)(t)=u(t)-Dt-2\max_{0\le l\le t}(u(l)-Dl)$.
The radial process multiplied by $\gamma$ has law $R_D(\gamma B)$. Indeed use Fan–Tu's variance-two reflection formula at time $t/2$ and drift $-2D/\gamma$. To meet their parameter range choose an auxiliary noise parameter $\delta$ small and take $W'=2D\delta/\gamma+\delta^2/2\in(0,2)$ there. Then $\delta^2<2W'$ and $-W'/\delta+\delta/2=-2D/\gamma$.

Dividing the numerator and denominator of the angular covariance in Lacoin–Rhodes–Vargas by $\max(e^{-s},e^{-t})$ gives $C=-\log|1-e^{-|s-t|+i(\theta-\eta)}|$. By the same cylinder definition the angular field $Y$ is independent and the unit-area law is that of $\xi/Z$ weighted by $Z^p/\mathbb E Z^p$, where
$\xi=e^{R_D(\gamma B)}\,{:}e^{\gamma Y}{:}\,ds\,d\theta$,
$Z=\xi(1)$ and $p=2(Q-\alpha)/\gamma=2W/\epsilon+1$. Colons subtract half the variance of the exponent before taking the regularization limit. This proof adapts the disk strategy of Fan–Tu to the periodic field. The radial variance, the sign of the small drift correction and the mass power all follow from the sphere definition.

Fix $2W<b<4$, $q=b/\epsilon$. On each unit segment the angular Wick mass has $L^q$ norm bounded independently of $\gamma$ small. For the first $M$ Fourier modes let $C_M=\sum_{n\le M}e^{-n|s-t|}\cos(n(\theta-\eta))/n$. This is bounded above by $C_++O(1)$, using the harmonic sum at distances below $1/M$ and summation by parts otherwise. The Wick moment of order $l=\lceil q\rceil$ is an integral of $\exp(\epsilon\sum_{i<j}C_M(x_i,x_j))$. Averaging the sum of the preceding-sample means of the kernel over all orderings gives $2/l$ times the pair sum by symmetry. Jensen thus bounds the integral by an average of ordered integrals using coefficient $\epsilon l/2$ at each step. Integrating backward and using Jensen on each preceding mean costs a bounded factor per row since $\epsilon l/2$ stays below two. Passage to the Wick limit follows by Fatou and $L^2$ convergence, the mixed second moment using the smaller cutoff. The same mixed-kernel argument agrees with smooth regularization. A unit segment has positive mass almost surely since zero mass is a tail event for the independent modes and its expectation is positive.

Put $\|u\|_*=\sup_s |u(s)|/(1+|s|^{3/4})$. Reflection estimates on dyadic intervals give $\mathbb P(\|B\|_*>x)\le Ce^{-cx^2}$ for $x\ge1$. Since $R_D(u)\le\min(0,u-W|s|)$ for $D\ge W$, Minkowski bounds the conditional $L^q$ norm of $Z$ by $C(1+\|\gamma B\|_*)^4$, counting unit segments before exponential decay starts. Thus $\|Z\|_q\le C_b$. The contribution to $\mathbb E Z^p$ from $\log Z>R$ is at most $C_b^q e^{-(q-p)R}$, and the lower tail costs at most $e^{-pR}$.

For finitely many bounded continuous tests including one, the integrals $\xi(f)$ have a large deviation principle with contraction cost at speed $1/\epsilon$ from

$$
I(u,y)=\tfrac12\int|u'|^2ds+\tfrac1{4\pi}\int|\nabla y|^2ds\,d\theta,\qquad
 Z_f(u,y)=\int f e^{R_W(u)+y}ds\,d\theta .
$$

Here $u(0)=0$ and $y$ has zero angular mean. Use the Gaussian small-noise principle on the continuous paths vanishing after division by $1+|s|^{3/4}$ at infinity and the countable product of locally uniform Fourier coefficient paths. Each real mode has covariance $e^{-n|s-t|}/n$, the Green kernel for $(-\partial_s^2+n^2)/2$, giving the displayed cost by Parseval. For fixed spatial and Fourier cutoffs the integrals are continuous, with vanishing deterministic Wick correction.

To control the spatial tail, first restrict $\|\gamma B\|_*\le R$ and use the conditional moment bound on the remaining tail, then send $R$ to infinity. On a bounded segment, Gaussian hypercontractivity bounds the $L^{1+\gamma_0^2/\gamma^2}$ norm of the angular truncation error against any $|h|\le1$ by its $L^2$ norm at fixed sufficiently small $\gamma_0$, since the Ornstein–Uhlenbeck multiplier on chaos degree $j$ is $(\gamma/\gamma_0)^j$. The latter norm squared is bounded by the double integral of $|e^{\gamma_0^2 C}-e^{\gamma_0^2 C_M}|$, tending to zero. Condition on $B$ to use this bound. Markov's inequality now makes both cutoffs exponentially accurate.

On bounded $I$ sets, $|u(s)|\le C\sqrt{|s|}$ and Poincaré in the angular variable bounds the $H^1$ norm of $y$. Moser–Trudinger on unit segments controls every fixed exponential moment. The Fourier tails vanish uniformly in $L^2$ there by the derivative bound. Thus the deterministic contractions converge uniformly on compact rate sublevels. The extended contraction principle gives the asserted cost.

Apply the exponential tilt on $|\log Z|\le R$, using the open interior for the lower bound and the closed strip for the upper bound. Remove the truncation by the two tail bounds. Normalized test vectors therefore have cost obtained from $I-2W\log Z_1$ by contraction and subtraction of its minimum. This has compact sublevels because the moment bound and the local lower bound give $b\log Z_1\le I+C$.

Set $r=-2\log\cosh(Ws/2)$, $g_*=r+W|s|$ and $d\lambda=e^r ds\,d\theta/(8\pi/W)$. Then $R_W(g_*)=r$. For $g=R_W(u)+W|s|$ one has $|u'|^2-|g'|^2=4W M'\ge0$ on each half-line, where $M$ is the running maximum and $u'=W+M'$ almost everywhere on $\{M'>0\}$. With $v=g-g_*+y$, integration by parts gives $I(u,y)-I(g_*,0)\ge 2W\lambda(v)+(4\pi)^{-1}\int|\nabla v|^2$. Spherical Onofri in coordinate $Ws/2$ bounds $2W\log\lambda(e^v)$ by the same expression with the angular coefficient reduced to $W^2/(16\pi)$. The poles are removable for this Sobolev test by logarithmic cutoffs. Since $W<2$, equality forces $y=0$. Radial equality in Onofri makes $R_W(u)$ a translate of $r$ plus a constant. Its maximum zero at the origin fixes both. Equality in the reflection estimate forces $M'=0$, hence $u=g_*$. Push forward by $z=e^{-s-i\theta}$. Since $e^r=4|z|^W/(1+|z|^W)^2$ and $ds\,d\theta=|z|^{-2}d^2z$ as measures, $\lambda$ gives exactly the stated density.

In fact the laws on the space of sphere probabilities have the good rate

$$
J(\mu)=\inf_{T(u,y)=\mu}\{I(u,y)-2W\log Z_1(u,y)\}-\min(I-2W\log Z_1)
$$

at speed $1/\epsilon$, where $T$ pushes forward $e^{R_W(u)+y}ds\,d\theta/Z_1(u,y)$. The map is continuous on bounded Gaussian cost sets by the cutoff estimates, so rate sublevels are compact. Each weak open set contains a basic finite-test neighborhood of each of its members, giving the lower bound. For a closed set and a cost level below its infimum, the two disjoint compact sets are separated by finitely many continuous tests, by compactness of their product. The finite-test upper bound applies to the closed image. The unique zero therefore gives the exponential concentration.

**Notes** The law is the tilted cylinder law on p. 1050, with dilation $\lambda=1$ in (2.31) fixed by the maximum. The conjecture assumes $0<\chi<2$. At $\chi=0$ both the positive moment margin and the strict angular coefficient disappear.

**References**

- [Question + Result] [Lacoin–Rhodes–Vargas, §2.3, pp. 1049–1050, Ann. Fac. Sci. Toulouse (2022)](https://doi.org/10.5802/afst.1713) — The two-marked sphere law on p. 1050 and the conjecture following (2.31).
- [Result + Method] [Fan–Tu, Lemma 3.1 and (3.13)](https://arxiv.org/abs/2610.02436v1) — Pages 13–14 and 19 give drifted reflection for variance two and the sharp spherical inequality with equality cases. The proof adapts the disk strategy to the periodic field.
- [Rhodes–Vargas, §1.1](https://arxiv.org/abs/1710.02096v3) — Page 4, (1.7)–(1.10), specifies variance one, independence and the reflection exponent.
