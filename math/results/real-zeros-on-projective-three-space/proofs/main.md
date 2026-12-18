# Proof `R-WMUT3DMG`

<!-- navigation -->
[Statement](../README.md) `R-WMUT3DMG` · [Q-3S9ZT1MT](../../../public-questions/zero-exclusion-near-the-real-interval.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Write $s=4\beta_0$, $q=4+s$ and $0<\kappa=-2s-6<2$. Fix

$$
\max(0,(1-\kappa)/4)<w<q/2,\qquad p=8w-14-4s>0.
$$

For a nondegenerate quadratic form $Q$ put $T=|Q(Z)|^2/\|Z\|^4$. Add $(w/q)\log(T+L^{-2})$ to the Fubini–Study weight of $\mathcal O(1)$, then multiply by four. The resulting weight has strictly positive curvature because it retains a positive multiple $1-2w/q$ of the initial hyperplane weight before multiplication, with the rest a positive multiple of a log sum of squares of quadratic sections without common zeros. In unit lifts, with Fubini–Study probability $\nu$, the integral to evaluate is

$$
I_L(s,w)=\int|\det(Z_1,\ldots,Z_4)|^{2s}
             \prod_i (T_i+L^{-2})^{-w}\,d\nu^4.
$$

Indeed for a variable determinant exponent $s'$ the metric and volume give the weight exponent $-w(4+s')/q$. We first continue in $s'$, treating the smooth weight parameter as independent, and only then specialize it. All basis and volume normalizations contribute nonzero factors positive on the real axis. At $w=0$, successive squared projection lengths have beta laws with parameters $(3,1),(2,2),(1,3)$ by the complex Gaussian representation. Their moments give $108/((s+1)(s+2)^2(s+3)^3)>0$. We prove $I_L(s,w)/(L^p\log L)$ has strictly negative limit. Continuity in the weight parameter at a fixed large $L$ then suffices.

*One row of differences.* Cover the fourfold product by finitely many charts with a common tangent hyperplane to the quadric at infinity. The dual quadric spans the dual space, so one can avoid all four points. Use a nonnegative smooth partition with compact supports. In appropriate affine coordinates points are $(1,x_i,y_i,x_i y_i+v_i)$ and $T_i=H_i|v_i|^2$ with $H_i$ smooth positive. Choose a nonzero triangle minor of the four projected points $(x_i,y_i)$ by a nonnegative smooth partition in the projective ratios of all four minors. On each patch relabel so the last projected difference from point one is $a$ times the second difference plus $b$ times the third, with $a,b$ bounded. Write the two spanning differences as columns of

$$
\begin{pmatrix}r&rz\\t&zt+e\end{pmatrix}.
$$

Only the first row is projectivized, using a further smooth partition in its two entries up to scale and interchanging labels two and three if needed. Thus $z,t,e$ are bounded. The partitions pull back smoothly across $r=e=0$ as functions of $a,b,z$ and the original smooth variables. The two changes give real Jacobians $|re|^2$ and $|r|^2$. For $c=(a+b-1,-a,-b,1)$ and $P(z)=(a+bz)^2-a-bz^2$, the determinant up to a unit is

$$
re\left(c\cdot v+r(tP(z)+eP'(z)/2)\right).
$$

This follows by subtracting the affine combination in the last column. All changes are made first for positive real part of the exponent, where discarded sets are null. The last parenthesis can replace $v_4$. Thus the independent complex powers are $|r|^{2s+4}, |e|^{2s+2}$ and the power $2s$ of the last factor. Taylor subtraction after angular averaging gives poles only at negative integral parameters for each complex power $|u|^{2b}$. In particular the entire interval $-4<s<-3$ is regular, including its midpoint.

*Fourier estimate.* Use pairing $\operatorname{Re}(uv)$ and frequency convention $-2\pi i$. The transform of $|u|^{2b}$ is $C(b)|\xi|^{-2b-2}$ with $C(b)=\pi^{-2b-1}\Gamma(1+b)/\Gamma(-b)$, by the Gaussian integral for $-1<\operatorname{Re} b<0$ and distributional continuation. Let $A$ be the Fourier transform in $v$ of the remaining smooth compact amplitude $\Phi\prod_i(H_i|v_i|^2+L^{-2})^{-w}$ at $(-c_i\xi)_i$, where $\Phi$ incorporates all smooth factors and is nonnegative at real $s$. With $R=|\xi|$, $h=s+1$, inversion gives each patch integral as

$$
C(s)\int R^{-2s-2}|r|^{2s+4}|e|^{2h}
 e^{2\pi i\operatorname{Re}(\xi r(tP+eP'/2))} A .
$$

Integration uses plane area in $\xi,r,e,t,z,a,b,x_1,y_1$. At fixed $L$ the amplitude decays rapidly in $\xi$ since $c_4=1$. This formula continues from $-1<\operatorname{Re}s<0$ to the required point, with integrable zero frequency and continued powers in $r,e$.

For $R\ge1$ and any fixed finite number of derivatives in $r,e,t,z$, the amplitude is bounded by a constant times

$$
D=R^{8w-8}(1+R/L)^{-M}\prod_{i=1}^3 |c_i|^{2w-2}
$$

for arbitrary fixed $M$. On dyadic annuli of radius $d_i$ down to the central disk of radius $L^{-1}$, integration by parts gives factors $d_i^{2-2w}(1+d_iR|c_i|)^{-m}$ for arbitrarily large $m$. Each derivative in $v_i$ costs at most $O(d_i^{-1})$ even for the smooth units depending on all variables. Sum the geometric series, retaining extra decay from the fourth variable. The three coefficient lines are pairwise transverse without triple point, so the bound is integrable in $a,b$. For $R\le1$ use the uniform absolute bound before Fourier transformation.

At $R=L\tau$ for fixed $\tau>0$ and nonzero $c_i$, scaling $v_i=u_i/R$ gives the limit of $R^{8-8w}A$ in these derivative norms as

$$
\left.\Phi\prod_{i=1}^4\left[
 \frac{\pi}{H_i\Gamma(w)}
 \int_0^\infty l_i^{w-2}
 e^{-l_i\tau^2-\pi^2|c_i|^2/(H_i l_i)}\,dl_i\right]\right|_{v=0},
$$

where each integral belongs to its own factor. Indeed the rescaled dyadic tails have summable bounds $d^{2-2w}(1+d|c_i|)^{-m}$ for $d\ge1$ and the limit on compact sets is immediate. The formula follows by transforming the Gaussian mixture of $(H_i|u|^2+\tau^2)^{-w}$ at nonzero frequency. Each factor is strictly positive.

*The angular integral.* Put $\alpha=-2h-2=2+\kappa$. Write $J_\lambda(F)$ for the integral over $z,t,e$ of $|e|^{2h}e^{2\pi i\operatorname{Re}(\lambda\theta(tP+eP'/2))}F$ with $|\theta|=1$. For a fixed sufficiently high smooth norm on the common compact support,

$$
|J_\lambda(F)|\le C(1+\lambda)^\kappa\|F\|_{C^m},\qquad
\lambda^{-\kappa}J_\lambda(F)\longrightarrow
 2^{-\alpha} C(h)\sum_{P(z)=0}|P'(z)|^\kappa F(z,0,0).
$$

The limit is for simple roots and is uniform in the phase. Transform in $t,e$. Before integrating $z$ the result is $C(h)\int|\lambda\theta P'/2+\eta|^\alpha\widehat F_z(-\lambda\theta P,\eta)\,d^2\eta$. Rapid decay bounds its modulus by $C\|F\|_{C^m}(1+\lambda|P|)^{-m'}(1+\lambda^\alpha|P'|^\alpha)$ with $m'>2$. Bound $|P'|^\kappa$ uniformly and use $|P'|^2$ as the area Jacobian of a map of degree at most two. The constant case contributes only the first term.

To obtain the limit, substitute $u=\lambda\theta P$ near each simple root and use Fourier inversion. This proves both statements, also for convergent test functions.

*Sign of the leading term.* With $\rho=|r|$ the radial density is $\rho^{-1-\kappa}d\rho$. For $R\ge2$ the part $\rho<1/R$ costs $O(DR^\kappa)$ in the continued integral. In fact angular averaging cancels the linear term of the amplitude times the phase, leaving a constant of size $O(D)$ and remainder $O(DR^2\rho^2)$ after applying the fixed distribution in $e$. The constant integrates by continuation to its coefficient times $-R^\kappa/\kappa$. Here $\kappa<2$ is sufficient. Bounded frequencies contribute $O(1)$ by the same subtraction. On $1/R\le\rho\le1$ apply the angular estimate with $\lambda=R\rho$, obtaining $O(DR^\kappa\log R)$. The bounded region $\rho>1$ needs no logarithm.

In the middle interval set $\rho=R^{-u}$, $0<u<1$. After division by $R^{8w-8+\kappa}\log R$, the radial and angular integral at $R=L\tau$ converges to the angular limit just computed with the positive Fourier amplitude at $r=0$. Indeed for each $u$ in the open interval, $\rho\to0$ and $R\rho\to\infty$. The bound above gives domination including at degenerate coefficients, which form a null set. Since $C(h)>0$, the result is nonnegative and the sum over patches is strictly positive. For example take four distinct first coordinates proportional after translation to $0,1,2,3$ and second coordinates proportional to their squares. The affine relation annihilates the square, all minors are nonzero, and the corresponding root is simple since the discriminant is $4ab(a+b-1)$. For the indicated ordering $a=-3$, $b=3$ and $P=6(z-1)(z-2)$. These ratios occur on shrinking to a common point of the quadric. At least one set of nonnegative partition factors is positive there and on an open set of the remaining parameters.

Finally $R^{-2s-1+8w-8+\kappa}=R^{p-1}$. After scaling $R=L\tau$ and dividing by $L^p\log L$, domination follows from $\tau^{p-1}(1+\tau)^{-M}(1+|\log\tau|)$. The limit is a strictly positive constant times $C(s)<0$, since $\Gamma(1+s)<0$ whereas $\Gamma(1+h)>0$. The sign change from $w=0$ proves the assertion.

**Notes** This is a fixed-level assertion using the permitted fractional order on projective space. The zero lies outside the domain of absolute convergence. The constructed metric need not itself be KE. The argument makes no assertion about exclusion for all sufficiently large levels, the two-parameter origin condition (3.9), or the conditional Theorem 2.6.

**References**

- [Question] [Berman, arXiv:2112.04791v2, (1.10), (2.3), (2.21), Remark 2.7 and Example 2.9, pp. 5–6, 9, 15–17](https://arxiv.org/abs/2112.04791v2) — The real-neighborhood prediction concerns meromorphically continued functions. The minimum projective level in Example 2.9 is allowed.
