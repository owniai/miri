# Proof `R-ISPA1XC1`

<!-- navigation -->
[Statement](../README.md) `R-ISPA1XC1` · [Q-SACLK8VT](../../../public-questions/hamiltonian-mean-field-initial-data.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Take $X=\mathbb R^2/\mathbb Z^2$ with its square complex structure, area $m=dx\,dy$ and $J(a,b)=(-b,a)$. On $\mathcal O([0])$ multiply a squared norm of curvature $m$ by $e^{-\phi}$ with $\phi=\varepsilon\sin(2\pi x)$, $0<\varepsilon<1/\pi$. Then $\theta=m+dd^c\phi=(1-\pi\varepsilon\sin(2\pi x))m>0$ for $dd^c=i\partial\bar\partial/(2\pi)$. Use volume $m$ to orthonormalize. Let $\mu_0=\rho m$ with $\rho=1+a\cos(2\pi x)+b\cos(2\pi y)$, $a,b>0$, $a+b<1$. Write $G$ for the even mean-zero Green function with $dd^cG=m-\delta_0$, locally $-\log|z|^2$ plus a smooth function.

At degree $k=N$ put $Z=\sum_i z_i$ on the torus and $L_N=N^{-1}\sum_i\delta_{z_i}$. The Hamiltonian $h_N=-N^{-2}\log\|\det\|^2$ equals

$$
C_N+N^{-2}\left(\sum_{i<j}G(z_i-z_j)+G(Z)\right)+L_N\phi.
$$

For distinct points evaluation fails precisely when $\mathcal O(N[0]-\sum[z_i])$ is trivial, equivalently $Z=0$. In each generic row the other $N-1$ points and this final zero exhaust the degree. Poincaré–Lelong in that row for the flat curvature metric therefore gives the identity up to a constant independent of every coordinate. The weight change adds $L_N\phi$.

Put $H(\mu)=\tfrac12\iint G(z-w)d\mu(z)d\mu(w)+\mu\phi$. Its difference from $H(\theta)$ is the nonnegative Dirichlet quadratic form on $\mu-\theta$, by $G*\theta=-\phi+\mathrm{const}$. This holds also for finite Green energy by heat regularization, since heat averaging for time $s$ bounds $G$ from above by $G+Cs$ by its distributional Laplacian and preserves a lower bound. For smooth laws $v=-G*\mu-\phi$ satisfies $\theta+dd^cv=\mu$, so it achieves the dual supremum by concavity. The value is $\tfrac12\int v\,d(\theta-\mu)=H(\mu)-H(\theta)$. Upper truncation of $G$ and compactness give $\liminf\inf(h_N-C_N)\ge H(\theta)$, removing the truncated diagonal after taking $N\to\infty$. Under $\theta^N$ the expectation of $h_N-C_N$ tends to $H(\theta)$ since the sum density is uniformly bounded by convolution. Use $\int e^{-N^2 h_N}dm^N=N!$, first bounding by the supremum and then applying Jensen after changing to $\theta^N$ at entropy cost $O(N)$. This yields $C_N\to-H(\theta)$.

Use the symplectic form $N^{-1}\sum_i m_i$ and $V=-J$. With $A_N=L_N\nabla\phi=(A,0)$ the equations are

$$
\dot z_i=V\left(N^{-1}\sum_{j\ne i}\nabla G(z_i-z_j)+\nabla\phi(z_i)+N^{-1}\nabla G(Z)\right),
 \qquad \dot Z=V(NA_N+\nabla G(Z)).
$$

Energy conservation and the lower bound of $G$ exclude collisions and $Z=0$ for finite-energy data. In any empirical derivative against a smooth $f$ the pair term symmetrizes to half the empirical double integral of $(\nabla f(z)-\nabla f(w))\cdot V\nabla G(z-w)$, set to zero on the diagonal. This kernel is bounded by $C\|f\|_{C^2}$.

Suppose $r/(2N)\le |Z(0)|\le r/N$. In the local lift set $w_i=z_i-Z/N$. In its equation the common Green velocity is replaced by $-VA_N$. Let $B=G(Z)+N\sum_i(\phi(w_i+Z/N)-\phi(w_i))$. The partial $Z$-gradient is orthogonal to $\dot Z$. Thus $|B-G(Z)|+|\dot B|\le CN|Z|$ by the symmetrized bound with test $\phi(\cdot+Z/N)-\phi$, of $C^2$ norm $O(|Z|/N)$. A first exit at radius $2r/N$ before time one would decrease $G$ by at least $2\log2-o(1)$ at a cost bounded by $Cr$. Fix $r$ small to exclude this.

Alternatively suppose $\operatorname{dist}(Z_x(0),\mathbb Z)>1/3$ and $L_N(0)\to\mu_0$. Until that distance reaches $1/4$ or $A$ falls below $\pi\varepsilon a/2$, both $G(Z)$ and $\nabla G(Z)$ are bounded, and $|\dot A|\le C$ by symmetrization. Now $\dot Z_x=G_y(Z)$ and $\dot G(Z)=-NA\dot Z_x$. Integrating by parts against $1/A$ bounds the lifted displacement by $C(1+t)/N$. As $A(0)\to\pi\varepsilon a$, both bounds hold for a fixed short time. The common velocity here is $O(1/N)$.

To compare the two responses, assume $L_N(0)\to\mu_0$ in both cases. Use the centered coordinates $w_i$ in the first case and the original coordinates $z_i$ in the second. Smooth empirical observables are uniformly Lipschitz. At any times tending to zero the limiting law is therefore $\mu_0$, and the bounded pair kernel passes to the limit since its discontinuity set has zero $\mu_0^2$-mass. With $f=\sin(2\pi y)$ its integral vanishes since $G*\mu_0$ is proportional to $\rho-1$ and the Hamiltonian field of $\rho$ preserves $\rho m$. The direct external term also vanishes by Fourier orthogonality. The subtraction of $VA_N$ in the first case contributes $\pi^2\varepsilon ab$.

The derivative limits hold along every sequence of times tending to zero. Thus the errors are less than a quarter of the gap throughout some common interval $[0,T]$ for large $N$ whenever the initial empirical law is in a fixed weak neighbourhood of $\mu_0$. Otherwise we could choose successive counterexamples with time and neighbourhood radius at most $1/j$ and $N\ge j$. Integrating and using convergence of the initial observable separates the two ranges at each fixed $0<t\le T$. The change back from $w_i$ moves each point by $O(N^{-2})$.

Finally take $q=(1/2,1/2)$ and a smooth nonnegative bump $\zeta_N$ of unit integral in the first annulus. Multiply $\mu_0^N$ by $(\zeta_N(Z)+\zeta_N(Z-q))/2$. Integrating any one coordinate gives one because $\rho(x)+\rho(x+q)=2$. The two supports have probabilities tending to $1/2$ since $\rho^{*N}\to1$ uniformly by its finite Fourier series. The empirical law converges by pair independence. The pair sum divided by $N^2$ has variance $O(1/N)$ by four-coordinate independence and $G\in L^2$, while $G(Z)=O(\log N)$ on both supports. Initial matching thus holds also conditional on either support. Selecting typical deterministic arrays gives the claimed separation. The same conclusion in probability on either branch follows by selection from any putative positive-probability exceptions. A vanishing admixture of $\mu_0^N$ makes the densities strictly positive if desired.

**A logarithmic threshold for these data.** Choose the first bump by dilating a fixed annulus density, with maximum $O(N^2)$. The initial entropy relative to $\mu_0^N$ is at most $2\log N+O(1)$. Alternating the two deterministic choices with parity precludes a limit for the full sequence.

Conversely, for these same $X,\phi,\mu_0$ every initial law of entropy $o(\log N)$ relative to $\mu_0^N$ has a common deterministic short-time limit, uniformly in time in the weak topology in probability. Under the product reference, for each fixed tolerance the initial energy and finitely many smooth empirical tests fail their limits with probability $O(N^{-1})$ by the variance bounds and the bounded density of $Z$. The strip $\mathrm{dist}(Z_x,\mathbb Z)<N^{-1/2}$ has probability $O(N^{-1/2})$. Binary entropy bounds the probability of any such exception of reference mass $p$ by $(D+\log 2)/\log(1/p)$. By a diagonal choice it suffices to treat deterministic matching sequences outside the strip.

While the distance is at least $N^{-1/2}/2$, $|G(Z)|=O(\log N)$ and $|\nabla G(Z)|=O(\sqrt N)$. The same integration by parts gives displacement $O((1+t)\log N/N)$ while $A$ stays bounded away from zero. The uniform derivative bound on $A$ keeps these estimates valid on a common short interval. The common velocity is $O(N^{-1/2})$.

Symmetrization gives subsequential compactness of the empirical paths. Any limit $\mu_t$ has $H(\mu_t)\le H(\mu_0)$ by energy conservation, truncating the pair kernel from above and using the lower bound on $G(Z)$. In particular it is nonatomic at each time. The bounded symmetrized kernel therefore passes to the limit under the time integral. The limiting equation in this weak sense is transport by $V\nabla U_\mu$, $U_\mu=G*\mu+\phi$.

There is a classical solution $r_t m$ on a short interval. Project the transport equation orthogonally onto Fourier modes in growing balls with projected initial density. Since $V\nabla U$ is divergence free and convolution with $\nabla G$ gains one derivative, differentiation through order five gives $d\|r\|_{H^5}^2/dt\le C(1+\|r\|_{H^5})\|r\|_{H^5}^2$. The term with no derivative on velocity integrates to zero. Bound the other terms by putting up to four derivatives of velocity in $L^\infty$ via $H^6$ control, or one derivative of density there for the highest velocity term. The resulting uniform bound and bounded time derivative in $H^4$ give compactness in $C_t H^4$ and the equation on passage to the limit. Higher $H^j$ bounds follow inductively on the same interval: derivatives of velocity through order $j-2$ are bounded in $L^\infty$ by the previous density bound, and for orders $j-1,j$ at most two derivatives remain on the density. Thus the solution is smooth and positivity persists by transport. Here $-U_{rm}$ solves the potential equation in (7.2), so its $J$-gradient is precisely the transport field.

Write $\eta=\mu-rm$, $u=G*\eta$, $b_r=V\nabla U_{rm}$ and $\mathcal D=\tfrac12\int u\,d\eta$. The energy inequality for $\mu$, conservation for $rm$ and testing with $U_{rm}$ give

$$
0\le\mathcal D(t)\le\int_0^t\int b_r\cdot\nabla u\,d\eta\,ds
 \le C\int_0^t\|\nabla b_r\|_\infty\mathcal D(s)\,ds.
$$

Indeed expand $\mathcal D=H(\mu)-H(rm)-\int U_{rm}\,d\eta$. All pairings $\int b\cdot\nabla(G*\eta)\,d\eta$ mean $\tfrac12\iint (b(z)-b(w))\cdot\nabla G(z-w)\,d\eta(z)d\eta(w)$, not an assumption of absolute integrability of the unsymmetrized kernel. Testing with the smooth time-dependent potential (by time subdivision), $\int \partial_t U_{rm}\,d\eta=\int b_r\cdot\nabla u\,r\,dm$ cancels the linear term since $\nabla U_{rm}\cdot V\nabla u=-b_r\cdot\nabla u$. For smooth differences use $-\Delta u=4\pi\eta$ and integrate by parts, leaving the contraction of $\nabla b_r$ with $\nabla u\otimes\nabla u$ divided by $4\pi$. Heat regularization gives the same estimate for finite energy by convergence in Dirichlet norm and convergence of the symmetrized bounded kernel against nonatomic laws. Gronwall proves equality of the paths. This proves convergence on the stated interval, including for exact product data.

**Notes** On this curve the symplectic form is the flat area form $m$ determined by the volume, whereas the perturbed metric has curvature $\theta$. Dividing the product symplectic form by $N$, as in the definition before (7.1), multiplies the Hamiltonian vector field by $N$. When the gradients are taken in the ordinary one-factor metric, this factor is needed but not displayed in (7.1). The source leaves the convergence topology open. The negative answer is to weak convergence with energy matching. The positive statement concerns the specified elliptic data and short times. Neither the optimal entropy constant nor a global result for product laws is asserted.

**References**

- [Question] [Berman, Beijing J. Pure Appl. Math. 3 (2026), 217–285](https://doi.org/10.4310/BPAM.260420235225) — Sections 1.1 and 7, pp. 218–220 and 264–265. The volume determines the symplectic form in Section 7. Conjecture 7.2 and the paragraph following (7.3) leave the precise mode of convergence open; matching initial energy is an additional condition here.
