# Proof `R-6GEZ2NN3`

<!-- navigation -->
[Statement](../README.md) `R-6GEZ2NN3` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-L2D9NJNE](../../affine-slice-flag-types/proofs/main.md) — Identify the moduli fibre and the closed incidence loci of all optimal centres.
- [R-OHBCVKSQ](../../marked-label-localization/proofs/main.md) — Convert avoidance by marked subconfigurations into a uniform klt margin.
<!-- /inputs -->

**Argument** **Local margin.** In the slice take $W=H^0(Y,-pK_Y)^*$ for a common very ample degree and compact-invariant Hermitian norms. For a Hermitian infinitesimal direction $a$ define $m_V(b)(a)$ and $m([z])(a)$ as the derivatives at zero of $\|e^{ta}b\|^2/2$ and $\log\|e^{ta}z\|/p$. Put $\mathcal M=m_V(b)+N^{-1}\sum_i m(y_i)$, $N=N_k$. The affine slice result applied at zero makes the largest eigenvalue on $W$ strictly positive for every nonzero integral direction. Failure in a real direction would give a nonzero rational solution to finitely many weak rational linear inequalities in a maximal torus. Compactness thus gives a lower bound $c_*>0$ after division by $p$ on the unit sphere.

On the simultaneous incidence locus of $q$ marks the corresponding norm $|\mathcal M|$ is at least $c_*$, by pairing with a unit admissible direction in a unitary representative. On $|\mathcal M|\le c_*/4$ deletion of fraction $\alpha$ changes the average by at most $2\alpha\sup|m|$. Choose $\alpha$ making this less than $c_*/4$. From the remaining labels sample $q$ with replacement. The mean-square error in average moment is at most $\sup|m|^2/q$, so for fixed large $q$ some tuple avoids incidence. Marked localization gives a uniform strict klt margin for $D_k/k$ throughout the band.

**Moving to the band.** For a general tuple any $\dim W$ evaluation vectors are independent by nondegeneracy of the complete embedding. Minimize
$\|gu\|^2/2+(pN)^{-1}\sum_i\log(\|gz_i\|/\|z_i\|)$
on the left quotient by a maximal compact. Along an escaping sequence use polar decomposition and take a limiting unit Hermitian direction. At most $\dim W-1$ vectors are orthogonal to its top eigenspace. For every other vector the lower radial slope after division by $p$ is at least $c_*$ by projecting onto the continuous cluster around that top eigenvalue. The exceptional slopes have a common lower bound. For large $N$ the positive average proves properness. A minimizer $g_0$ gives zero moment.

To bound its action on the base, note that all $b$ belong to the closed affine null cone because their orbit closures contain zero. On its unit sphere $m_V$ cannot vanish, since convexity along imaginary directions would make the norm globally minimal and positive. Thus $|m_V(b)|\ge c\|b\|^2$, bounding $\|g_0u\|$ uniformly. Compactness gives a fixed identity neighbourhood $U$ and radius $R$ for which every $g\in Ug_0$ has $\|gu\|\le R$ and lies in the required band on the transformed configuration. Unimodularity gives these translates the same positive Haar volume.

**Integration.** With the equivariantly trivialized section bases, let $\Omega_b$ denote the natural density on the smooth part of the fibre product. Transport gives $g^*\det_{gb}=\chi_k(g)^{-1}\det_b$, hence $g^*\Omega_{gb}=|\chi_k(g)|^{2/k}\Omega_b$. Tonelli yields

$$
\mathrm{vol}(U)\int\Omega_u\le
\int_{\|gu\|\le R}|\chi_k(g)|^{-2/k}
\left(\int_{|\mathcal M|\le c_*/4}\Omega_{gu}\right)dg.
$$

The general-position exception is null for the original density. No selection of the minimizer is needed.

Fix a sufficiently large degree $k$ for which the assumed group integral is finite at radius $R+1$. Resolve a projective compactification of the graph $g\mapsto gu$, using a projective closure of $B$, with normal crossing boundary and extended map $r$. Pull back the relative product over the inverse image of $B$. The closure of the integration region is compact there by properness and the bound on the base coordinate. Haar volume is a constant times the squared modulus of an invariant holomorphic top form. The group weight thus has normal factors $|t_j|^{-2d_j}$ times a smooth unit. Every component meeting the compact set has $d_j<1$, by testing a general patch where $\|r\|<R+1$.

At each point take a coordinate flag including these boundary coordinates. The relative products over the flag are flat Gorenstein with normal fibres, hence normal. The determinant restricts nontrivially to every fibre. Adjunction is ordinary restriction at the codimension-one points of each slice by relative smoothness there. Starting with the fibre klt, inversion of adjunction along the flag gives lc for the total determinant boundary with all pulled-back coordinate hyperplanes of coefficient one.

The same induction shows that the total pair without those hyperplanes is klt. Indeed an lc place persisting after deletion would have a centre meeting but not contained in the last hyperplane. Add a small local Cartier divisor through that centre but missing the generic point of the hyperplane and apply adjunction again, contradicting the klt restriction. Interpolate these two statements and lower the coordinate coefficients to $d_j$. Negative coefficients are allowed only at this final decrease. The resulting pair is sub-klt. Its local canonical density on the relative smooth locus is the integrand above by the relative canonical bundle formula, so a finite cover proves finiteness.

**Notes** The proof fixes the radius before the degree cut-off, and enlarges it to test divisors meeting the edge of the region. The total-space adjunction step is essential. No estimate on the growth of the finite integrals follows.

**References**

- [Kawakita, main theorem](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along a reduced divisor with effective boundary.
