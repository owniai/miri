# Proof `R-XKHOI0D5`

<!-- navigation -->
[Statement](../README.md) `R-XKHOI0D5` · [Q-WDWX9JEJ](../../../public-questions/fixed-level-moment-bands.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** On $\mathbb P^1_z\times\mathbb P^1_y$ take boundary coefficient $4/5$ on both polar fibres of $z$ and $1/5$ on nine distinct fibres of $y$. The pair is klt by normal crossings and $-5(K+\Delta)=\mathcal O(2,1)$ has six sections. The connected automorphism group dilates $z$. Inversion symmetry fixes the central shift, so use $M=\tfrac16\sum(1-|z_i|^2)/(1+|z_i|^2)$. At $k=5$ the canonical density is the inverse $2/5$ power of the evaluation determinant times product log volume in matching metrics. It is invariant since the first-coordinate weights $-1,0,1$ each occur twice. The regular zero fibre meets the complement of the divisors by taking three distinct equatorial values of $z$ with two distinct $y$ values at each and interpolating.

In bounded charts near a zero of $M$, only labels actually at a pole can reach it. Use coordinate $w=z$ or $1/z$ there. Locally the density is comparable to $|P|^{-2/5}\prod |w_i|^{-8/5}$ times coordinate volume. Here $P$ multiplies the determinant by the local linear factors from the second boundary, at most one per chart, so each individual degree is at most two. On a fixed polydisk the integral of $|P|^{-2/5}$ is at most $C|c|^{-2/5}$ for any nonzero coefficient $c$. In one variable factor at the roots $\alpha$ and use that any coefficient is bounded by four times the leading modulus times $\prod\max(1,|\alpha|)$. Hölder reduces the assertion to uniform integrability of $(\max(1,|\alpha|)/|z-\alpha|)^{4/5}$. Iterate through the variables.

On dyadic annuli $|w_i|\asymp r_i$, rescale by $r_i$. At most three labels are at either pole. For each pole assign the two smallest radii if present to the two columns of local exponent zero, and any remaining radius to exponent one. This is feasible since the zero groups at opposite poles are disjoint. Complete the assignment arbitrarily. The coefficient in the first variables is a product of three nonzero two-row determinants in the second variables and boundary factors, times the rescaling powers. One coefficient thus has magnitude at least $c_0\prod r_i^{1/3}$, since the largest of three radii exceeds their geometric mean. Including Jacobians gives mass at most $C\prod r_i^{4/15}$. Summation and compactness give finite mass on a band.

Away from critical zeros, flow boxes give $O(\epsilon)$ band mass on compact patches by invariance and transversality. At critical zeros three labels lie at each pole. On $R/2<\max |w_i|^2\le R$ the dyadic bound gives mass $O(R^{4/5})$, and the moment derivative along real dilation is comparable to $R$ throughout bounded short times. Averaging over these times in a slightly enlarged shell gives band mass at most $CR^{4/5}\min(1,\epsilon/R)$.

For the matching lower bound put $w_i=\sqrt R\,u_i$. The minimal polar degree is two by the column count and the coefficient just computed. The rescaled moment $M/R$ tends smoothly to one third of the difference of the squared norms of the two triples. A regular patch of its zero hypersurface in the shell avoids the leading polynomial and coordinate zeros, since they have real codimension at least two. The rescaled density there is comparable to $R^{4/5}$ times coordinate volume. Uniform submersion coordinates give the matching lower bound and fibre mass at least $cR^{-1/5}$. Summing shells gives band mass of order $\epsilon^{4/5}$ and infinite regular fibre mass.

The scale gives an actual limit. At each of the $\binom63$ assignments of the poles write $\Omega=D(w,y)|P(w,y)|^{-2/5}\prod |w_i|^{-8/5}d^2w\,d^2y$ in product charts, absorbing smooth positive factors in $D$ and using product area notation. Let $P_2$ be the degree-two polar part, and let $Q(u)$ be the limiting signed difference of squared norms divided by three. After multiplication by $\epsilon^{-4/5}$, the restrictions to $|M|<\epsilon$ converge weakly to the sum, over the assignments, of measures at the corresponding pole tuples with density

$$
D(0,y)\int_{\mathbb C^6}\mathbf1_{\{|Q(u)|<1\}}
 |P_2(u,y)|^{-2/5}\prod_i |u_i|^{-8/5}\,d^2u
$$

relative to the $y$ volume. Indeed set $w=\sqrt\epsilon\,u$ and use $P(\sqrt\epsilon\,u,y)/\epsilon\to P_2(u,y)$. On bounded $u$ sets the assigned monomial still has a fixed nonzero coefficient, and the same annulus proof bounds the rescaled densities in $L^p$ for $1<p<15/13$ since $2-26p/15>0$. The indicator boundary is null. Outside $\max|u_i|^2\le A$ the preceding shell sum costs $O(A^{-1/5})$ for $A>1$ after rescaling, and the regular part away from the critical sets costs $O(\epsilon^{1/5})$. The limit is finite and nonzero by the regular patch. Normalizing by actual band mass thus gives a probability supported on the critical tuples.

For the general assertion use real log-orbit coordinates $s$ based at a regular zero $z$. Absorb scale into the weights $a$. With squared coordinate proportions $p_a$, write $Z(s)=\sum p_a e^{a\cdot s}$, $M_z(s)=\nabla\log Z(s)$ and $B_z=DM_z(0)=\sum p_a aa^\top$. Strict convexity and growth of $\log Z$ give a unique zero on every generic orbit. These coordinates cover a set of full ambient measure by the implicit function theorem. Invariant analytic exceptional sets have zero regular fibre volume by the same coordinates. Invariance and the Jacobian at zero give $\Omega=\det B_z\,ds\,d\lambda(z)$ with $\lambda$ the regular fibre measure.

Divide space into finitely many pointed cones on which every $a\cdot s$ has fixed sign. Write $s=\sum t_jd_j$ in unit generators, $t_j\ge0$, and $u=ZM_z=\sum p_a a(e^{a\cdot s}-1)$. Each summand in $d_j\cdot u$ is nonnegative. Since the nonzero generator pairings have a uniform positive lower bound in modulus, $|Z-1|\le C|u|$, hence $Z\le2$ when $|M_z|$ is small. Also $d_j\cdot u\ge t_j\sum_{a\cdot d_j>0}p_a(a\cdot d_j)^2\ge c t_j|B_zd_j|$ by the vanishing first moment. Thus $|B_zs|\le C|M_z(s)|$. For the band, orbit volume times $\det B_z$ is uniformly $O(|\epsilon B|)$. For each fixed $z$ the orbit piece shrinks to zero in the orbit coordinates. Local inversion then shows that the normalized integral of a continuous test function tends to its value at $z$. Dominated convergence applies for finite $\lambda$, and Fatou on the constant test gives divergence otherwise.

**Notes** Changing half-width to width changes only a constant. The example has infinite regular fiber mass. It does not refute a statement assuming that mass finite. Normalization by actual band mass is a separate limit and is computed here.

**References**

- [Question + Comparison] [Andreasson–Berman–Svensson, (4.5) and Remark 4.4, p. 40](https://arxiv.org/abs/2511.16173v4) — Fixed-level normalization and the thin-band limit when zero is a regular value. Nonemptiness of the zero set alone does not imply finiteness of the regular mass.
