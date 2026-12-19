# Symplectic cutting and complex lengths at cone-angle walls `R-0SCJZX8G`

<!-- navigation -->
[Q-WV3A65T4](../../public-questions/cone-wall-crossing.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $a_j=1-\theta_j/(2\pi)\in(0,1]$ with $2g-2+\sum a_j>0$. Consider chambers $C_+,C_-$ adjacent across a simple wall $\sum_{j\in S}a_j=1$, with the sum larger on $C_+$ and smaller on $C_-$. Write $p=|S|-1\ge1$,

$$
 \phi=\sum_{j\in S}\theta_j-2\pi p,\qquad T=\phi^2/2.
$$

**A region of the hyperbolic moduli space.** Take data on the $C_-$ side sufficiently near a point of the wall away from other walls. Exterior marks may be cusps. In the actual smooth distinct-point Weil–Petersson space there is an open region obtained by replacing a round cone disk by a hyperbolic disk containing $S$. Rotating the gluing is a Hamiltonian circle action with moment $0<u<T$. Its reduction is a product:

- the smooth distinct-point Weil–Petersson space with $S$ merged to a cone of angle $v=\sqrt{2(T-u)}$;
- the space of shapes of the inserted disks, parametrized by $|S|$ distinct labelled points of $\mathbb C$ modulo complex affine maps. Its reduced symplectic volume is $u^{p-1}/(p-1)!$.

Write $V_C$ for the chamber volume polynomial, with arguments the cone angles rather than the corresponding imaginary lengths. The region has volume $V_{C_-}-V_{C_+}$, with density in $du$

$$
 V_{C/S}(\theta_{S^c},\sqrt{2(T-u)})\,\frac{u^{p-1}}{(p-1)!},
$$

where $C/S$ replaces $S$ by one point near a cusp. This gives the following identity of polynomials, with $C_1$ the minimal genus-zero chamber at the first marking:

$$
 V_{C_-}(\theta)-V_{C_+}(\theta)=\int_0^\phi V_{C/S}(\theta_{S^c},v)\,V_{0,C_1}(v,\theta_S)\,v\,dv.
$$

**Compact cut and full chamber model.** Near any such wall point, there are smooth symplectic representatives of the compactified class for $C_-$ for which cutting out a normal disk bundle of capacity $T$ along the collision gives the compactification for $C_+$ with its polynomially continued class. The capacity is the area of a complex line disk in a normal fiber. We do not identify this cut of representatives with a compactification of the preceding action.

Throughout $C_-$ there is also a Hamiltonian model on the open normal disk bundle of capacity $T$ over the smooth distinct-point merged space. Its reductions replace the shape factor by $\mathbb P^{p-1}$ with Fubini–Study class $u$ times the hyperplane class. It has the same volume formula. There is also a compact Hamiltonian model on the bundle of lines in $\mathcal O\oplus N$, with $N$ the normal bundle of the collision locus, using smooth representatives on the merged compactification. Far from the wall this volume can exceed the volume of the entire Weil–Petersson space.

**Complex cone metrics.** Write $L=2\pi i\tau$, $\tau=t+i b$, and $d_S(x)=1-|S|+\sum_{j\in S}x_j$. Fix any real $t^0\in(0,1)^n$, $\sum t_j^0<2g-2+n$, with $n\ge1$. For real $t$ sufficiently near $t^0$ and $|b|$ sufficiently small require
$$
 \left|\sum_{j\in S}b_j\right|\le \epsilon |d_S(t)|\quad
          (|S|\ge2,\ d_S(t^0)=0)
$$
for a sufficiently small $\epsilon>0$. On every smooth labelled conformal surface the real cone metric continues along the segment from $t$ to $\tau$ to a distinguished complex metric of curvature $-1$. Its peripheral eigenvalue ratios are $e^{L_j}$ up to inversion. This branch has a nondegenerate complex bilinear Weil–Petersson metric, with closed form given by relative holonomy. The top power is absolutely integrable and its integral, divided by the dimension factorial, is the chamber polynomial at $L$ for the chamber of $t$. At equalities either adjacent formula applies. The same wall identity holds as a polynomial identity; it does not assert a complex disk surgery.

The real part of the form gives a positive Kähler metric everywhere precisely if $b_i+b_j=0$ for every distinct pair with $t_i+t_j>1$. Its volume is then a polynomial on each chamber in the real variables $(t,b)$, obtained by taking the real part of the **class** before exponentiating, not generally by taking the real part of the integrated complex volume. Along a transverse complex line through a real simple wall there is no holomorphic extension of the geometric top density through the wall with values in $L^1$.

**A positive extension by projective structures.** Now allow every $b\in\mathbb R^n$ for every $t\in(0,1)^n$ with $\sum t_i<2g-2+n$. Take the Schwarzian of real cone uniformization and add quadratic differentials obtained from fixed main-chamber secants, as in (P4). These labelled projective surfaces have the prescribed peripheral eigenvalue ratios and recover the real cone surfaces at $b=0$. Pulling back the real part of the relative Goldman form of this single development gives a positive Kähler form on the whole moduli space. With logarithmic $\kappa_1$ and rational-tail divisors $\delta_{0:S}$ its finite volume is

$$
 \mathcal V(t,b)=\int_{\overline{\mathcal M}_{g,n}}\exp\left[2\pi^2\left(
 \kappa_1+\sum_j(b_j^2-t_j^2)\psi_j+
 \sum_{|S|\ge2,\ d_S(t)>0}d_S(t)^2\delta_{0:S}\right)\right].
$$

Any subset of labels may instead remain cusps, with $t_j=b_j=0$. The polynomials are in real length coordinates and, in positive dimension, are not holomorphic polynomials in $L$. The wall is detectable by the limiting holonomy around a collapsing cluster. Each simple jump obeys the same two-factor integral with upper limit $\phi=2\pi d_S(t)$: use $\mathcal V$ on both factors, in the corresponding chambers, retaining each label's $b_j$ and taking turn $v/(2\pi)$ and imaginary increment zero at each new point. The tail factor is evaluated polynomially. For fixed $b$, the difference vanishes to order two if some $b_j\ne0$ on $S$, and order $2(|S|-1)$ otherwise. At simultaneous walls the mixed changes vanish for overlapping clusters and admit a positive Hamiltonian model for disjoint ones, as in (P9).

For strictly positive $t$ this volume is maximal among the increasing one-label secant prescriptions of §7 of the projective construction, including finite convex mixtures. Equality holds exactly when, whenever $b_j\ne0$, each upper endpoint $x'$ used with positive weight at $j$ satisfies $x'_j+x'_k\le1$ for every $k\ne j$. A real analytic length-dependent choice can fail to give polynomial volumes. The projective construction neither solves a global complex Liouville equation nor prescribes a continuation from positive real geodesic lengths.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
