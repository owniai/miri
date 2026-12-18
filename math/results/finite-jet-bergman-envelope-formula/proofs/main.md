# Proof `R-BBIVYPXK`

<!-- navigation -->
[Statement](../README.md) `R-BBIVYPXK` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HWK88UY5](../../rees-formulas-for-analytic-weights/proofs/main.md) — Use the divisorial bounds for multiplier ideals and the local logarithmic estimate in the outer limit.
<!-- /inputs -->

**Argument** The parentheses in $J_m(L)$ matter because a sum of valuations need not be a valuation. The ideals form a graded family by multiplicativity of orders, and each ideal is primary. In fact take $p$ with $p\min_i V_i(\mathfrak m)$ sufficiently large that $pV_i(\mathfrak m)\ge m/a_i$ for every included index. The conditions $V_i(f)\ge r_i$ for nonnegative integers $r_i\le\lceil m/a_i\rceil$ depend only on a jet modulo $\mathfrak m^p$. Sum these simultaneous order subspaces over the finitely many tuples satisfying $\sum a_i r_i\ge m$. Their sum, pulled back to the local ring, is exactly $J_m(L)$, since each is an ideal and capping each order at its indicated ceiling preserves the test.

The kernel constraints $W(f)\ge kW(J_m)$ are again finite jet conditions. Thus $K_{m,k}$ is obtained from the ordinary Bergman kernel by subtracting the diagonal kernel of the span of the Riesz representatives of the constraints, a finite Gram matrix calculation using derivatives at the origin.

To prove the inner limit, let $G_J$ be the pointwise supremum of negative psh functions bounded above by $\log|J|+O(1)$ near zero. We show that $(2k)^{-1}\log K_{m,k}\to G_J$ for $J=J_m(L)$. On the normalized blowup this bound for $\log|f|/k$ follows exactly from the imposed inequalities. Dividing by the local $k$-th power of the invertible ideal gives no codimension-one pole, hence a holomorphic quotient by normality, bounded near the compact exceptional fiber. For a function of Bergman norm at most one, $k^{-1}\log|f|\le C_{\Omega'}/k$ on $\Omega'\Subset\Omega$ by the mean inequality.

To pass from this interior estimate to a global competitor, fix a competitor $h$ tending to zero at the outer boundary. Use a large multiple of $\log(|z|/R)$ with $R>\sup_\Omega |z|$, pasted outside a small ball by taking the maximum with a sufficiently large multiple of a negative continuous psh exhaustion. Choose $\Omega'$ so that $h>-\epsilon$ near its boundary. Paste $k^{-1}\log|f|-C_{\Omega'}/k-\epsilon$ by the maximum with $h$ and extend by $h$. This proves the upper bound at every interior point on taking first $k\to\infty$ and then $\epsilon\downarrow0$.

Conversely let $g$ be any competitor for $G_J$ and, with $A(W)$ denoting log discrepancy, fix $C>\max_W A(W)/W(J)$. At $z$ where $g(z)$ is finite, point extension with weight $2(k+C)g$ gives a holomorphic $f$ of weighted squared norm at most one with $\log|f(z)|\ge(k+C)g(z)-O_\Omega(1)$. Indeed translate and scale the bounded domain into a polydisc of radius below $e^{-1/2}$ and apply Chen's coordinate extension theorem along a flag through the point, extending by zero on unused slice components. Start with the value $e^{(k+C)g(z)}$ of weighted squared norm one on the point. The extra density $1/(|w|^2\log^2|w|)$ in the transverse variable is bounded below by a positive constant. All slice components are pseudoconvex, and the norm constant is independent of the weight. Equivalently one can first truncate $g$ from below and pass by normal families and Fatou. The unweighted norm is at most one, and transverse integrability on the blowup forces $W(f)\ge(k+C)W(J)-A(W)\ge kW(J)$. Thus the extension satisfies the kernel constraints. Taking the supremum over $g$ proves the inner limit. At the pole both sides are $-\infty$.

For the outer limit, $J_m^d\subset J_{dm}$ gives monotonicity along factorials. A finite set of generators satisfying $L(f)\ge m$ exists by Noetherianity. Its logarithmic maximum divided by $m$ is a maximum of allowed local tests. Thus $G_{J_m}/m\le D_L$: a positive additive constant can be absorbed locally by scaling a competitor by $1+\epsilon$ and shrinking the neighborhood. We may always subtract a constant from a local test to make it nonpositive when the inequality has this strict margin.

Conversely take a defining competitor below a maximum of finitely many $g_i$ with $L(g_i)\ge1$. For an integer $C_0>\sum a_i A(V_i)$, the divisorial multiplier inequalities imply $\mathcal J((m+C_0)g_i)\subset J_m$. The local Bergman lower bound therefore gives $g_i\le\log|J_m|/(m+C_0)+O_m(1)$ for all the tests. Hence the competitor is at most $G_{J_m}/(m+C_0)$. Letting $m$ run through factorials and regularizing proves equality.

**Notes** The formula is a regularized iterated limit. It does not assume finite generation of the order ideals.

**References**

- [Question + Result] [Rashkovskii, §3, Definition 1, pp. 9–10, and §7, Question 4, p. 20](https://arxiv.org/abs/0903.0849v2) — The definition uses finite maxima and upper regularization. Question 4 asks for an explicit description of the envelope.
- [Boucksom–Favre–Jonsson, proof of (5.3), p. 30](https://arxiv.org/abs/math/0702487v2) — Transverse integrability in the inner limit: the Jacobian has order $A(W)-1$. In dimension one this is ordinary integrability in the original coordinate.
- [Chen, Ohsawa–Takegoshi extension theorem, p. 1](https://arxiv.org/abs/1105.2430v1) — Successive point extension with a constant independent of the weight on bounded pseudoconvex slices. The last coordinate is rescaled.
