# Proof `R-D1NK0QN9`

<!-- navigation -->
[Statement](../README.md) `R-D1NK0QN9` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-GZVC1KMY](../../resolution-entropy-comparison/proofs/main.md) — Uniform control on a small moment band and iid recovery after conditioning.
- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — Ambient zero-tilt joint LDP used on bounded strips.
<!-- /inputs -->

**Argument** Use the natural lift on $L=-(K_X+\Delta)$, the root metric of the equivariant embedding and its adapted probability $\nu$. At Cartier orders put $N=h^0(kL)$, $h_k=-(kN)^{-1}\log\|\det\|^2$ for an orthonormal basis, $D=D_\nu$ and $M(x)=N^{-1}\sum_i m(x_i)$ on tuples. On the full-rank part of $M=y$ in the smooth boundary complement let $\Lambda_y$ be the adapted product density divided by Lebesgue volume in moment coordinates. These measures form a measurable kernel by submersion charts. On a log resolution the adapted density has a positive excess moment and a small inverse moment by normal crossings and klt. Thus both estimates of the resolution comparison apply, with unchanged entropy off the exceptional set and $O(\log k/k)$ change of $h_k$ for the adapted Hilbert norm as in the ambient result. In particular $E\le C(1+D)$ and $b_0>0$.

For a trivial group the ambient result applies directly. Otherwise normalize so differentiation of $m$ along imaginary compact-group directions gives the real Gram form of the generating fields in the projective metric. Indeed the moment components are the derivatives of the lifted metric weight along these directions, and differentiating the projective log squared norm gives the Gram form up to a fixed positive factor. Their averages against the curvature probability $m_0$ vanish: we use the log Futaki character given up to sign by the derivative of the normalized primitive along the natural lift. At the reference metric this derivative is the integral of the weight derivative against $m_0$, by differentiating on a resolution, where the smooth top forms give no mass to exceptional sets. Its moment covariance is positive definite by effectiveness. Also $D(m_0)<\infty$ by bounded density upstairs relative to smooth volume and the small inverse moment.

The laws with densities $1+v\cdot m$ relative to $m_0$ realize a small ball of moments with bounded entropy. Correcting a small moment by mixing in $O(|M|)$ of these laws changes energy by $O(|M|(1+D))$ by duality and exponential integrability. In fact take a correcting moment of fixed small length opposite the given one. Normalized tests have pairings bounded in modulus by $C(1+D)$, so the same perturbation estimate holds after taking suprema. Choose $\max(t,0)<t'<t_1<b_0$. Applying the centred estimate at $t_1$ and entropy convexity to the corrected law gives $t'E\le(1-c)D+C$ on a fixed small band. Joint comparison on the band of half this width gives $t'\mathbb E h_k\le(1-c/2)d+C$ for every supported joint law of finite entropy per point $d$ at large degree: the comparison law is almost surely uniformly close to the empirical measure, also after pushforward. Entropy duality with bounded cutoffs gives $\int_{|M|\le\delta}e^{Nt'h_k}d\nu^N\le e^{CN}$ there.

Write $\ell$ for the least eigenvalue of the average real Gram matrix $G$ of the infinitesimal fields, capped at one, and $r$ for the compact group dimension. On the smooth locus $\ell>0$ is equivalent to full rank by nondegeneracy of the symplectic form. A finite block of points kills the complex infinitesimal stabilizer by successive dimension drop. Thus the squared norm $T$ of the top complex exterior evaluation on such a block is not identically zero. It bounds the least real eigenvalue from below up to a factor since the other singular values are bounded. It has a small inverse moment: the wedge is a holomorphic section of an ambient bundle pulled back to a resolution, so use local integrability of small inverse powers of a nonzero holomorphic component and Hölder with the adapted density. For $B$ disjoint full blocks covering all but boundedly many labels, $\ell\ge c B^{-1}\sum T_i$. Hence $\mathbb E_{\nu^N}\ell^{-p}\le c^{-p}(\mathbb E T^{-p/B})^B\le C_p$ by the arithmetic-geometric mean and Hölder for every fixed $p>0$ and large $N$.

**Tubes.** For $g_s=\exp(is)$, $d_s M(g_{-s}z)$ at zero is the negative Gram matrix and the second derivative is bounded uniformly. Strict monotonicity gives injective tubes $|s|<c\ell$ on each full-rank fibre. Their transverse Jacobian lies between $c'\ell^r$ and a constant, and ambient volume distortion is $e^{O(N|s|)}$. Indeed $\ell$ is Lipschitz along the action with a uniform constant by the ambient embedding. For $z=g_s x$ with $|s|<c\ell(x)$, $\ell(z)$ is comparable to $\ell(x)$. Two inverse parameters both lie in the ball of radius $2c\ell(z)$, where the negative derivative of $s\mapsto M(g_{-s}z)$ has symmetric part at least $\ell(z)I/2$. This gives uniqueness for a fixed $y$. More precisely for $F(x,s)=g_s x$ on this tube,
$$
F^*\nu^N=\frac{g_s^*\nu^N}{\nu^N}(x)\,|\det D_s[M(g_{-s}z)]|_{z=F(x,s)}\,d\Lambda_y(x)\,ds.
$$
Indeed pull the parameter columns back by the inverse action, then apply $dM$; differentiating $g_{-s}g_s x=x$ gives minus the indicated derivative with $z$ held fixed. The volume ratio estimate follows because the adapted density changes by the exponential of minus the bounded weight change in the natural lift, $O(|s|)$ per label. Similarly the section representation in the sup norm and its inverse have norm at most $e^{Ck|s|}$, so $h_k$ changes by $O(|s|)$ by the determinant character. The determinant zero set is invariant and has zero fibre measure, since otherwise the tube would carry positive ambient mass there. Choosing $s$ uniformly in $|s|<\ell(x)/N$ therefore gives a pushforward of $\Lambda_y$ dominated by $C N^r\ell(z)^{-2r}\nu^N$, with energy and empirical displacement $O(1/N)$. This holds uniformly for each $y$ and hence for mixtures.

For a closed set on a bounded energy strip the displaced tuples lie in any fixed enlargement and have moments tending uniformly to zero. Apply Hölder with the $p$th moment of $\ell^{-2r}$ and the ambient zero-tilt upper bound. Shrink the closed enlargement and moment band by compactness, then let $p\to\infty$ to remove the factor $1-1/p$ on the cost. In particular the total untilted mass is at most subexponential by the density bound. Tilting on strips adds $-tx$ to the cost by subdivision. For $\max(0,t)<t''<t'$ the displaced tuples lie in $|M|\le\delta$ eventually; Hölder with exponent $t'/t''$ and the band bound give $\int e^{Nt''h_k}d\Lambda_y\le e^{C'N}$ uniformly there for the prescribed fibre values. This removes the upper tails, while $h_k$ is bounded below. The rate is good by the strict entropy bound on the centre and continuity of $E$ on entropy sublevels.

**Recovery.** For any centred $\rho$ of finite entropy sample independently from $\rho_u=(1-u)\rho+u m_0$, with $u\downarrow0$, $Nu^6\to\infty$ and all target moments $|y|\le u^3$. Condition on $A=\{|M|\le u^3,\ \ell\ge c u\}$ of probability $p=1-O(1/(Nu^6))$ uniformly: bounded entries concentrate by Chebyshev and the $m_0$ component supplies a positive Gram margin by effectiveness. Call this law $P$. Entropy splitting and iid comparison give
$$
N^{-1}D(P\Vert\nu^N)\le(D(\rho_u)+\log(2)/N)/p,\qquad
\|h_k-E(\rho_u)\|_{L^2(P)}\le p^{-1/2}o_k(1)(1+D(\rho_u)).
$$
Here $D(\rho_u)\le D(\rho)+O(u)$ and $|E(\rho_u)-E(\rho)|\le Cu(1+D(\rho))$ by the preceding pairing estimate.

For $z\in A$ solve $M(g_{-s}z)=y$. The inverse derivative at zero is $O(1/u)$ and mismatch at most $2u^3$, so the quadratic remainder gives a contraction on $|s|\le C u^2$ for large fixed $C$. Then $x=g_{-s}z$ has $\ell(x)\ge cu/2$, so $(x,s)$ lies in the injective tube. The projection $\pi_y:z\mapsto x$ is measurable jointly with $y$ by local inversion. Integrating the tube formula over this parameter ball gives $(\pi_y)_*(\mathbf1_A\nu^N)\le Ce^{CNu^2}\Lambda_y$. Thus entropy contraction adds at most $O(u^2+1/N)$ per point; the displacement costs $O(u^2)$ in energy and empirical distance. Mixing the projected laws against the given mixing probability gives a law $Q$ relative to the corresponding fibre mass $\Lambda$, with
$$
N^{-1}D(Q\Vert\Lambda)\le D(\rho)+o(1)(1+D(\rho)),\qquad
\mathbb E_Q|h_k-E(\rho)|\le o(1)(1+D(\rho))
$$
by joint convexity, uniformly in $\rho$. This includes a single prescribed fibre.

For fixed $\rho$, empirical law and energy under $Q$ converge in probability to the graph point by bounded-test variance and the estimates above. For an open neighbourhood $U$ of it the binary entropy inequality gives $D(Q\Vert\Lambda)\ge-Q(U)\log\Lambda(U)-\log2-\log^+\|\Lambda\|$. This yields the lower bound, also after restricting to an arbitrarily small energy interval for tilting.

Conversely, fix $t>0$ and consider the degrees with finite tilted mass. Entropy duality against these same laws gives $tE(\rho)\le(1+o_k(1))D(\rho)+C_{k,t}$ on the centre, with coefficient uniform even at unbounded entropy. Dividing by that coefficient before taking the degree limit gives $t\le b_0$ if such degrees are unbounded. Together with the higher moment this proves threshold convergence.

**Notes** The construction assigns no extra mass to lower-rank strata. The estimates are pointwise in the fibre value, including zero. Mixtures use normalized averaging measures and hence carry no box-volume term. ABS Conjecture 4.7 A(i) states its exact-fibre prediction along regular values. The extension to the full-rank locus at other values uses the explicit measure convention in the claim.

**References**

- [Question] [Andreasson–Berman–Svensson, Conjectures 1.6 and 4.7 A(i)](https://arxiv.org/abs/2511.16173v4) — pp. 8–9, 28–29 and 39–41: natural lift and moment conventions, (4.3)–(4.6) and the proposed unnormalized rate with $\beta=-t$. The log Futaki convention is (3.21); no smooth-manifold existence or stability criterion is used.
