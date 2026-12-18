# Proof `R-RUT3CM4O`

<!-- navigation -->
[Statement](../README.md) `R-RUT3CM4O` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$ and the stipulated localization of deep sublevels. On a fixed smaller polydisc this localization follows from isolation of the poles and continuity off them. Put $m=m_{j+1}$. Above the truncation at $-3T_j$, $q_{j+1}$ is between $q_j$ and $q_j-\log4/m$. Indeed if the changed coordinate realizes the maximum, the perturbation is at most a quarter of the leading power. Otherwise the other branches give the lower bound, even if halved. Below the truncation the new maximum stays below it. Thus $\max(q_j,-3T_j)$ decreases.

Put $E_j=\sum_{i\ge j}(\log4)/m_{i+1}<2$. Wherever $q_j\ge-3T_j$, induction gives $q_j-E_j\le q_k\le q_j$ for $k>j$, since $-3T_j-E_j>-3T_{j+1}$ keeps all later cutoffs inactive. As $E_j\to0$ and the deep cores shrink, this gives uniform convergence on compact sets away from zero. The truncation values show that the limit takes the value $-\infty$ at zero. It is continuous off the pole, and its exponential extends continuously by zero at the pole.

The limiting measure is the unit atom at zero. Indeed, for large $j$ the sublevel at depth $\eta_jT_j$ is relatively compact, so sweeping puts mass one on the truncating level and none elsewhere. The supports shrink to zero, so continuity under decreasing limits for isolated poles gives the assertion.

Each radius of the smaller polydisc is at most $r$ times the corresponding torus radius. For large $j$ the closed outer polydisc lies in the domain of $g$. Apply the Poisson bound in each coordinate to $\max(g,-N)$ and let $N\to\infty$ by monotone convergence. Evaluating at an interior point where $g$ is finite also shows $F_j(T_j)<\infty$.

For a maximal weight $v$, $M_v(t)=\sup_{\{v<-t\}}g$ on deep local sublevels is convex. Indeed compare $g$ between depths $t_1+\delta,t_2+\delta$ with the affine function of $v$ having boundary values $M_v(t_1),M_v(t_2)$, for $t_1<t_2$ and $\delta>0$. This bounds the supremum at intermediate depths as well, by monotonicity on the inner sublevel. Let $\delta\downarrow0$ using the open sublevels. The limiting slope gives $-M_v(t)/t\to\sigma(g,v)$ by the definition of relative type.

**References**

- [Rashkovskii, §2.1, (2.7)–(2.8), pp. 4–5](https://arxiv.org/abs/0903.0849v2) — Isolated continuous weights, maximality and relative type.
- [Demailly, Complex Analytic and Differential Geometry, June 21, 2012, III (4.3), (6.1)–(6.2), pp. 152, 162](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf) — Swept measures and decreasing continuity across isolated poles.
- [Method] [Li–Xia, §§3.2–3.4, Lemmas 3.4, 3.7 and Propositions 3.5–3.6, pp. 6–10](https://arxiv.org/abs/2607.26549v1) — The decreasing truncation strategy. The shell depths and perturbations are chosen here.
