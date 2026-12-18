# Proof `R-AX9C89SY`

<!-- navigation -->
[Statement](../README.md) `R-AX9C89SY` · [Q-MQO08S3Y](../../../public-questions/regularity-of-flat-weights.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-7XTG5E1I](../../logarithmic-mass-of-a-finite-map/proofs/main.md) — Apply the degree formula to the iterated plane map with the remaining coordinate powers adjoined.
- [R-RUT3CM4O](../../decreasing-truncations-on-moving-shells/proofs/main.md) — Use the decreasing truncations, the tail estimate on the coordinate shell and the Poisson bound for the angular averages.
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$. Write $\tau_\varphi=(dd^c\varphi)^n(\{0\})$, $\nu(g,\varphi)=(dd^cg\wedge(dd^c\varphi)^{n-1})(\{0\})$ and $L(g)=\nu(g,\varphi)/\tau_\varphi$. The type $\sigma(g,\varphi)$ is $\liminf_{z\to0}g(z)/\varphi(z)$. For an isolated maximal weight it equals the best coefficient in $g\le c\varphi+O(1)$. Flatness means $\sigma=L$ for every psh germ.

Work in the unit polydisc. We adapt the maps of Li–Xia with different shell depths and perturbations. Their zero-Lelong conclusion alone supplies no flatness. Start with $0<\epsilon_1<1/4$. Iterate $(p,q)\mapsto(q^2/2,p^2/2+\epsilon_j q)$ from $(x,y)$ to $(A_j,B_j)$. Take $d_j=2^j$ and
$q_j=\max(d_j^{-1}\log\|(A_j,B_j)\|_\infty,\max_{k\ge3}\log|z_k|)$,
omitting the last maximum in dimension two. The mapping has local degree four at each step and only the origin over zero. Adjoining the remaining $d_j$-th powers gives total degree $d_j^n$. Scaling the logarithmic maximum by $1/d_j$ gives $q_j$, of mass one and maximal off zero by the finite-map formula.

In coordinates $(x,B_j,z_k)$, valid because $\partial_y B_j(0)=\prod_{i\le j}\epsilon_i$, the model ideal is $(x^{d_j^2},B_j,z_k^{d_j})$ by its plane intersection number modulo $B_j$. Thus $q_j$ differs by at most a stage-dependent $C_j$ from the coordinate logarithmic maximum $b_j$ with coefficients $(d_j,d_j^{-1},1,\ldots)$. In these coordinates $\zeta$ write $b_j=\max_i a_i^{-1}\log|\zeta_i|$, so $\prod_i a_i=1$.

Take $\eta_j=1/(j+10)$ and choose $T_j$ after fixing stage $j$ as in the moving-shell estimates, with the closed sublevels of $q_j,b_j$ at depth $\eta_jT_j$ in the comparison chart. This is possible since the polynomial map has no other zero even on the closed polydisc. Also require $|\log|y|+d_jT_j|\le T_j$ at $x=0,B_j=e^{-d_jT_j},z_k=0$, using the nonzero inverse derivative. Only now take $0<\epsilon_{j+1}\le e^{-6d_jT_j}/4$. In the maximum for $\exp(2d_jq_j)$ the branch $|A_j|^2$ changes to $|A_j^2/2+\epsilon_{j+1}B_j|$, the branch $|B_j|^2$ is halved, and the remaining branches are unchanged. Since $|B_j|\le1$, the decreasing truncations $\max(q_j,-3T_j)$ give an isolated maximal limit $u$ of mass one.

On the shell $-2T\le b_j\le-T$, where $T=T_j$ and $\eta=\eta_j$, we have $|u-b_j|\le\eta T/4$ by the tail bound and $C_j+2\le\eta T/4$. Glue $u$ inside to $(1+\eta)b_j+3\eta T/2$ outside using the maximum on this shell. The signs on its two boundaries are strict. For a nonpositive psh germ $g$, positivity and Stokes on $\{b_j<-T\}$ bound $\nu(g,u)$ by $(1+\eta)^{n-1}\int_{\{b_j<-T\}}dd^cg\,(dd^cb_j)^{n-1}$. The glued and outer potentials agree near the boundary, so this integration only involves a compactly supported difference.

Let $F_j(t)$ be the angular average of $-g$ on $|\zeta_i|=e^{-a_i t}$. The monomial truncation measure is Haar probability there. It is supported where all branches tie, since near a missing coordinate branch the maximum depends on fewer than $n$ variables, and away from the truncation level the untruncated model is maximal. Rotation invariance and unit mass therefore identify the measure with Haar probability on the torus. By the annular Lelong–Jensen identity,

$$
F_j(T)\ge F_j(T)-F_j(\eta T)
=\int_{\eta T}^T\!\left(\int_{\{b_j<-t\}}dd^cg\wedge(dd^cb_j)^{n-1}\right)dt.
$$

This bounds the integral at depth $T$ by $F_j(T)/((1-\eta)T)$ even if $g(0)=-\infty$.

Use the moving-shell Poisson estimate on $b_j<-(1+\eta)T$, with $r=\exp(-\eta T\min a_i)\to0$. On $b_j=-(1+\eta)T$ we have $u>-(1+2\eta)T$, and the same holds on a fixed surrounding sphere for large $j$. Comparison with this constant on the intervening region therefore puts the local $u$ sublevel of depth $(1+2\eta)T$ in the smaller polydisc. Thus, writing $M_u(t)=\sup_{\{u<-t\}}g$, we have $F_j(T)\le((1+r)/(1-r))^n[-M_u((1+2\eta)T)]$. Since $-M_u(t)/t\to\sigma(g,u)$ and $\eta\to0$, the preceding bounds give $\nu(g,u)\le\sigma(g,u)$. Comparison gives the reverse inequality. This proves flatness since $\tau_u=1$.

Along the sequence of specified points with $x=0$ the ratio $u/\log\|z\|$ tends to zero. In contrast, at points with $B_j=0$, $|x|=e^{-T_j/d_j}$ and $z_k=0$ for $k\ge3$, the ratio is at least $(1-\eta_j/4)d_j$, since $\|z\|\ge|x|$. This rules out finite Łojasiewicz exponent and hence asymptotic analyticity: the lower bound in (2.20) for even one analytic weight implies a logarithmic lower bound by primarity. Zero Lelong number makes every multiplier ideal trivial by the ordinary-order instance of BFJ (5.3), contradicting tameness on the constant function.

**References**

- [Question + Result] [Rashkovskii, (2.1), (2.7)–(2.9), (2.20), Definition 2 and §7, pp. 4–5, 7, 11, 20](https://arxiv.org/abs/0903.0849v2) — §7, Question 3 (p. 20). Isolated weights, flatness, asymptotic analyticity and comparison.
- [Boucksom–Favre–Jonsson, (5.3) and Definition 5.8, pp. 29–30](https://arxiv.org/abs/math/0702487v2) — Ordinary order of multiplier ideals and the test for tameness.
- [Demailly, Complex Analytic and Differential Geometry, June 21, 2012, III (4.3), (6.1)–(6.2), (6.7), (6.11), (7.4), pp. 152, 162–167](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf) — Products with fixed current $dd^cg$, swept measures, the annular Jensen identity and diagonal masses.
- [Method] [Li–Xia, Theorem 1.1, Corollary 1.2 and §§3.1–3.5, pp. 2, 5–11](https://arxiv.org/abs/2607.26549v1) — Source of the first family of polynomial maps and the decreasing truncation strategy. The shell and flatness arguments are given here.
