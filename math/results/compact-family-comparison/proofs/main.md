# Proof `R-O7MBUY8T`

<!-- navigation -->
[Statement](../README.md) `R-O7MBUY8T` · [T-MQ739QIA](../../../theory/random-sections-and-stable-families.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-DT0OGD6S](../../heat-flow-and-empirical-matching/proofs/main.md) — Coordinatewise heat comparison and transport by matching.
- [R-BC66FZLT](../../projective-evaluation-hyperplanes/proofs/main.md) — Passage from independent determinant means to the section entropy and projective defect.
<!-- /inputs -->

**Argument** Jensen gives $b_\mu\le a\le c$, so the first inequality is projective comparison and the last consequence follows from Pinsker. It remains to bound $F_k$.

The heat equation on the product gives $P_t^{\otimes r}f\ge f-Crt$ by Poincaré–Lelong. For a single nonzero logarithmic slice $b$, the positive current $\theta+dd^cb$ has fixed total trace mass. Lelong monotonicity in coordinate balls gives $|\Delta b|(B(x,R))\le CR^{2n-2}$ for $R\le1$. Integrating the Gaussian gradient estimate over dyadic annuli of initial radius $\sqrt s$ gives $\|\nabla P_s\Delta b\|_\infty\le Cs^{-3/2}$. The centered slice has bounded $L^1$ norm by the Green estimate, uniformly by the small-time mass bound and the uniform large-time spectral gap. Integrating from $t$ to one bounds $\|\nabla P_t b\|_\infty$ by $Ct^{-1/2}$. Thus the smoothed normalized log determinant is $Ct^{-1/2}$-Lipschitz in empirical $W_1$ by coordinatewise matching, with no rank factor.

Let $\mathbf X$ be an independent sample of law $\mu^r$, and $\mathbf Y$ have density $e^{kf}/r!$ relative to $\mu^r$. Orthonormality normalizes the latter and entropy gives $\mathbb E f(\mathbf Y)\ge\log(r!)/k$. Expanding the squared determinant and integrating all but one or two variables gives counting densities $B(x)$ and $B(x)B(y)-|K(x,y)|^2$, where $K$ is the orthogonal projection kernel and $B$ its diagonal. The uniform Bergman expansion gives $B/r=1+O(k^{-1})$. The empirical law $\xi$ of either sample satisfies $\operatorname{Var}(\xi v)\le C\|v\|_2^2/r$ for real $v$. Indeed the subtracted integral against $|K|^2$ is the squared Hilbert–Schmidt norm of the compression of multiplication by $v$.

For each smooth 1-Lipschitz test $v$, heat smoothing costs $O(\sqrt h)$ in uniform norm. In the centered pairing with $P_h v$, use Cauchy–Schwarz with the Dirichlet norm of $v$ and the nonconstant Laplace eigenmodes. Taking the supremum over the tests before taking expectations, and then applying the variance bound, gives $\mathbb E W_1(\xi,\mathbb E\xi)\le C\sqrt h+C(r^{-1}\sum_{\lambda>0}e^{-2h\lambda}/\lambda)^{1/2}$ with eigenvalues counted with multiplicity. The sum is the integrated heat trace without the constant term from $2h$ to infinity. The diagonal bound and spectral gap give $O(1+|\log h|)$ for curves and $O(h^{1-n})$ otherwise. Set $h=1/k$. As $r\asymp k^n$, the two empirical laws have expected distance $O(\eta_k^{3/2})$, including the diagonal density bias.

The independent law is heat invariant. Match the two smoothed arrays and use the one-sided heat bound on $\mathbf Y$ to obtain $F_k\le-\log(r!)/(kr)+Ct+Ct^{-1/2}\eta_k^{3/2}$. Set $t=\eta_k$ and use $\sum_{j<r}H_j/(kr)=O(\log k/k)$.

To make the heat and Bergman estimates uniform, trivialize the smooth family over finitely many base charts. The metrics are uniformly elliptic with bounded derivatives and the spectral gap is uniform by the variational principle. For a 1-Lipschitz weight $\psi$, integration by parts gives $\|e^{a\psi}P_s e^{-a\psi}\|_{2\to2}\le e^{a^2s}$. Take $\psi$ to be distance from the initial support and optimize in $a$ to get Gaussian decay in the distance between two sets. On parabolic cylinders of radius comparable to $\sqrt s$, rescaled interior estimates applied to solutions with data supported in the second ball give $\|\nabla_x^j p_s(x,\cdot)\|_{L^2(B(y,c\sqrt s))}\le Cs^{-(n+j)/2} e^{-d(x,y)^2/(Cs)}$ for $j=0,1$. Apply the interior estimate again in the second variable at times comparable to $s$ to obtain the pointwise bound $Cs^{-n-j/2}e^{-d(x,y)^2/(Cs)}$. The diagonal bound gives the small-time trace estimate. The uniform Bergman expansion applies in these same charts since the Kähler form determines the compatible complex structure together with the metric. Integrating the leading coefficient and dividing by rank gives the probability normalization.

**Notes** The parameter clause in Dai–Liu–Ma is needed in addition to a fixed-manifold expansion. The scalar heat bounds follow here from the weighted energy calculation and standard local parabolic interior estimates with uniformly bounded coefficients. No estimate through singular fibers is asserted.

**References**

- [Zelditch, Theorem 1, arXiv:math-ph/0002009v1](https://arxiv.org/abs/math-ph/0002009v1) — the positive-line-bundle Bergman expansion, with the volume rescaled to probability.
- [Dai–Liu–Ma, Theorem 1.1, (1.3) and its uniformity clause, Theorem 1.3, arXiv:math/0404494v2](https://arxiv.org/abs/math/0404494v2) — the diagonal expansion with bounded geometric data, specialized to the Kähler metric and trivial auxiliary bundle.
