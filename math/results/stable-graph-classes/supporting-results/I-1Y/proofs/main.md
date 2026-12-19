# Proof of integral flows and uniformly bounded mesh potentials `R-RCRJEBTC.1Y`

<!-- navigation -->
[Statement](../README.md) `R-RCRJEBTC.1Y` · [T-HH6IWLFU](../../../../../theory/stable-graph-volumes.md) · [Q-YRJTCJTU](../../../../../public-questions/sauvaget-class-limit.md) · [Q-DOZ4B1S9](../../../../../public-questions/general-angle-volumes.md) · [Q-WV3A65T4](../../../../../public-questions/cone-wall-crossing.md) · [Q-9G9I6NJK](../../../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Reverse negative flows and cancel directed cycles. A cut in a topological ordering bounds each remaining flow by $\sum_v(d_v)_+\le K$. This gives attainment, Lipschitz continuity in $\ell$, and a compact set of competitors. Concavity and homogeneity follow from the minimum of linear functions. Zero-length edges allow arbitrary redistribution within their connected components.

For positive lengths maximize the right side of (4.2). Subtracting $\min z$ cannot lower the value. On that normalized set the quadratic term is coercive by connectivity. At a maximizer, put $b_e=(z_{\rm head}-z_{\rm tail})/\ell_e$. The one-sided derivative conditions say exactly $d+D_\Gamma b\ge0$ and $z\cdot(d+D_\Gamma b)=0$. Completing the square proves equality. This works even at total zero. In particular $\max z\le K\sum\ell_e$. For two parallel edges and a deficit $b>0$ the value is $b^2\ell_1\ell_2/(2(\ell_1+\ell_2))$, not linear on any finite subdivision.

**The mesh.** Integral cycle cancellation gives a dividing monomial with $|b_e|\le aK$. Only this finite box is needed. Localizing away from a node contracts its edge: an integral flow on the contraction lifts by distributing each final integral mass nonnegatively in the contracted component and solving for the missing flows on a tree. Changing coordinates by units or permuting branches preserves the ideal. This proves descent and compatibility with smoothing.

Changing $d$ by $\eta$ with both totals nonnegative costs $O(\|\eta\|)$ in flow size: adjust the final masses by the change of total, removing mass only where available, then correct the zero-sum discrepancy along a tree. For $d^{[a]}$, multiply a bounded optimizer by $a$, round the final masses to nonnegative integers preserving their sum, round off-tree flows, and solve on the tree. The errors before division by $a$ are bounded. Squaring the rescaled flows proves (4.4), since the integral competitors also give real competitors for $d^{[a]}$.

**Uniform curvature.** Locally let $b_j$ be $1/(2a^2)$ times the logarithm of the sum of squared absolute values of the bounded monomials. The largest term gives $-F_a(l)$ after rescaling and the number of terms is polynomial in $a$. On compactly contained overlapping charts the $b_j$ differ by at most a common constant $B_0$ on $B$. Indeed near each point of the overlap contract the nodes absent there. Their parameters are bounded away from zero, and common parameters differ by bounded units. The lifting and cancellation just proved, with exponents $O(a^2)$, compare the largest terms both ways. Take a finite cover with smaller charts whose closures lie inside the original ones.

For later use the following gluing works for any such plurisubharmonic weights. Put

$$
b=M^{-1}\log\sum_j\chi_j\exp(M(b_j+g_j)). \tag{4.6}
$$

Use smooth square cutoffs $\chi_j$ supported inside the charts and equal to one on smaller sets still covering the base. Take smooth $g_j\le0$ zero on those sets and $-B_0-2$ wherever $\chi_j$ varies. Include all chart group translates. Off cutoff zeros the Hessian of log-sum-exp dominates the weighted average of the Hessians. In transition regions $\chi_j dd^c\log\chi_j\ge-CH$ by the square choice, and the exponential divided by the sum is at most $e^{-2M}$. Thus $dd^c b\ge-C_0H$ uniformly for $M\ge1$, also at cutoff zeros by continuity.

Pull the ordinary blowup back to the frame scheme of the sections of a sufficiently high fixed log power (use the complete embedding with the line-bundle isomorphism recorded). Resolve this scheme canonically by Bierstone–Milman, Theorem 1.6 and the universality statement on p. 11. The centres are invariant under changes of frame and descend along the general linear torsor, as does smoothness. The ideal is already invertible on the blowup. The same argument resolves the closure of the flag graph over this model, without changing the smooth-curve locus.

Use $M=2a^2$ for $\lambda_a=b$. On a principalization the common squared local equation of the ideal factors out, leaving a smooth strictly positive sum. The remaining smooth curvature has class $-[Z_a]$ by Poincaré–Lelong. This proves (4.5).

**References**

- [Result] [Bierstone and Milman, Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant](https://arxiv.org/abs/alg-geom/9508005v2) — Theorem 1.6, p. 5, and universality on p. 11: resolve the ordinary blowup on the frame scheme by invariant centers.
