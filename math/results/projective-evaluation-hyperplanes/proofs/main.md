# Proof `R-BC66FZLT`

<!-- navigation -->
[Statement](../README.md) `R-BC66FZLT` · [T-MQ739QIA](../../../theory/random-sections-and-stable-families.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** A finite basis supplies an integrable majorant on bounded coefficient sets by summing the $2/k$ powers of the basis norms. This proves continuity of $a$. For a parameter disk, the submean inequality for the pointwise logarithm followed by convexity of log integral of exponentials proves plurisubharmonicity. The weight $b_\rho$ is continuous by local $L^1$ continuity of logarithms of holomorphic functions under convergence to a nonzero function. Its curvature is the $\rho$-average of the hyperplane currents of point evaluation by Poincaré–Lelong. Each weight changes by $\log|z|^2$ under scalar multiplication by $z\ne0$, so its top curvature power has mass one.

For smooth weights integrate $r\int\dot u(dd^cu)^m$ along a segment. Integration by parts gives symmetry of mixed derivatives along two-parameter families, hence path independence, and integration of the binomial expansion gives $\mathcal D$. The second derivative on a segment is $-rm\int d\dot u\wedge d^c\dot u\wedge(dd^cu)^{m-1}\le0$, taken as zero for $m=0$. Thus the difference is additive, monotone and at least $r\int(u-v)(dd^cu)^m$. Unitary convolution and Bedford–Taylor continuity under uniform convergence give these statements for continuous weights. On a Hermitian path, conjugation to the identity and the unit sphere average $\mathbb E ss^*=I/r$ give derivative $\operatorname{tr}(G^{-1}\dot G)$, proving the determinant formula.

As $(a-b_\rho)/k=D(\rho\Vert\nu_s)$, the tangent inequality gives the desired upper bound. To prove the equality, expand $\mathcal D(c,b_\rho)$. To interpret the power $(dd^cb_\rho)^j$, take $j$ independent evaluations and intersect their hyperplanes in projective space. The expected current of integration over this intersection is precisely the given power. Indeed every remaining nonzero section vanishes on a $\rho$-null set, so the rank drops by one almost surely. Restrict the continuous potential at each step and apply Poincaré–Lelong again. The logarithms on normalized representatives are bounded above and their averages bounded below by continuity on the compact projective space, legitimizing Fubini.

In the remaining space of dimension $q=r-j$, integration against $(dd^cc)^{q-1}$ is unit sphere averaging. The next log squared evaluation averages to the log squared norm of the projected evaluation minus $H_{q-1}$, since the first squared coordinate has distribution $\mathrm{Beta}(1,q-1)$ for $q>1$ and is one for $q=1$. Add over $j$ and multiply the projected norms by Gram–Schmidt. This gives $\mathcal D(c,b_\rho)/(kr)=D(\rho\Vert\sigma)+F_k(\rho)+\sum_{j=0}^m H_j/(kr)$.

**Notes** A bounded density suffices for the logarithmic averages. The entropy with respect to a reference of infinite mass is used only when finite. The entropy against each normalized section measure is nonnegative.
