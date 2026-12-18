# Proof `R-ZJ33MP4N`

<!-- navigation -->
[Statement](../README.md) `R-ZJ33MP4N` · [Q-VR6USAUL](../../../public-questions/mixed-multiplicity-equality.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-VLAQTJVO](../../general-section-equality/proofs/main.md) — The strict comparison of mixed multiplicities and the finite-discrepancy equality classification give the analytic weights.
<!-- /inputs -->

**Argument** Normalize $dd^c$ so that $dd^c\log|z|$ in one dimension has unit mass at zero. On a sufficiently small hyperconvex neighborhood the greenification is the upper regularized supremum of negative psh functions bounded above by $u+O(1)$ near the origin. Set $e_0=1$, $e_j(u)=(dd^cu)^j\wedge(dd^c\log|z|)^{n-j}(\{0\})$, $c=c_u$ for the integrability exponent of $e^{-2tu}$, and $J_m=\mathcal J(mu)_0$. The inequality $e_n(u,x)\ge \nu(u,x)^n$ and local finiteness imply that every fixed positive Lelong level is locally discrete. For each integer $m>c$ the ideal $J_m$ is primary at the origin by Skoda’s criterion. The neighborhood may shrink with $m$.

Put $c_m=m\operatorname{lct}(J_m)$ and take a computing divisorial valuation $w_m$ with $w_m(J_m)=m$, so $A(w_m)=c_m$. Jonsson–Mustaţă’s multiplier approximation at the point gives $c_m\to c$ and $w_m(J_j)\ge j-c_m$ for every $j$. Indeed the asymptotic order $\sup_i w_m(J_i)/i$ is at least one and the approximation error in degree $j$ is at most $A(w_m)$. Choose $C\ge\sup_m c_m$, $j_0>C$ and $\mathfrak m^p\subset J_{j_0}$. Then $(j_0-C)/p\le w_m(\mathfrak m)\le C/n$. Compactness after normalization gives a convergent subnet with limit $v$, $A(v)\le c$ and $v(J_j)\ge j-c$. The threshold inequality $A(v)\ge c_j v(J_j)/j$ forces $A(v)=c$. Completion preserves its discrepancy and values.

The Bergman lower bound gives $u\le m^{-1}\log|J_m|+O_m(1)$. To pass from the full weighted Hilbert unit ball to the ideal norm, fix $\mathfrak m^P\subset J_m$. Throughout the unit ball, the Taylor tails starting in degree $P$ are bounded by a common multiple of $|z|^P$. The lower jets belong to a fixed finite-dimensional subspace of $J_m$ and have bounded coefficients. Both parts are thus bounded by a multiple of the ideal norm. Comparing mixed masses one factor at a time and using $J_m\subset\mathfrak a_{\lfloor m-c\rfloor}(v)$ gives
$e_j(u)\ge m^{-j}e_j(J_m)\ge m^{-j}e_j(\mathfrak a_{\lfloor m-c\rfloor}(v))\to b_j=e_j(\mathfrak a_\bullet(v))$.
Here ideal multiplicities are taken on general $j$-planes. No convergence of arbitrary multiplier-ideal masses is used. The sectional inequality and strict comparison give $E_n(e(u))\le E_n(b)\le A(v)=c$, where $E_n(x)=\sum_j x_{j-1}/x_j$. Equality forces $e_j=b_j$ for every index and gives monomiality on the original completed ring.

To pass to holomorphic coordinates, truncate the formal parameters at degree $K\ge1$ with $(K+1)v(\mathfrak m)>\max_i\alpha_i$. The resulting holomorphic coordinates have unchanged weights summing to $A(v)$, hence strict retraction gives monomiality in them.

Put $\psi=\max_i\alpha_i^{-1}\log|y_i|$. Since $v$ is monomial, every Taylor exponent $\beta$ of a generator of $J_m$ satisfies $\alpha\cdot\beta\ge m-c$. For $t\le t_0$ with absolute convergence on $\{\psi\le t_0\}$, summing the series gives an upper bound $C_m e^{(m-c)(t-t_0)}$ on $\{\psi\le t\}$. Thus $M(t)=\sup_{\psi\le t}u\le(1-c/m)t+O_m(1)$. The function $M$ is convex by applying the three-lines inequality to the coordinate dilations $y_i\mapsto e^{\alpha_i\zeta}y_i$ on a strip. Its limiting slope at $-\infty$ is at least $1-c/m$ for every $m$, hence at least one. Therefore $M(t)-t$ is nondecreasing and $u\le\psi+O(1)$.

Log convexity orders the $\alpha_i$ decreasingly. For rational weights clear a common denominator in $1/\alpha_i$ and use the diagonal ideal formula. For real weights squeeze between rational models and compare mixed masses. This gives $e_j(\psi)=(\alpha_1\cdots\alpha_j)^{-1}$ and $c_\psi=\sum_i\alpha_i$. In the equality case the top masses of $u$ and $\psi$ agree. Rashkovskii’s ordered uniqueness lemma gives identical greenifications. On a coordinate polydisc the greenification of $\psi$ is $\psi+O(1)$ by comparison with the maximal logarithmic model on concentric weighted polydiscs. Indeed each competitor is at most $(1-\epsilon)(\psi-t_0)$ between the outer level $t_0$ and a sufficiently deep inner level, and $\epsilon$ can decrease to zero.

Conversely, greenification preserves all the multiplicities and the integrability index, so the prescribed form of the greenification gives equality.

**Notes** The uniform estimate concerns the normalized valuation orders. The constants in the Bergman comparison may depend on the level. The conclusion identifies the greenification for the full sum, leaving both partial sums and bounded equivalence of the original germ separate.

**References**

- [Question + Result + Comparison] [Rashkovskii, (5), Lemmas 1.1 and 2.1 and Theorem 1.5](https://arxiv.org/abs/1411.0853v1) — The equality question and both greenification statements. Theorem 1.5 already gives the coordinate maximum for multi-circled singularities.
- [Demailly–Pham, Lemma 2.1 and steps (3.5)–(3.6)](https://arxiv.org/abs/1201.4086v2) — Log convexity, Bergman bounds and the interpretation by general linear sections.
- [Jonsson–Mustaţă, Proposition 3.12 and (3.13)–(3.17)](https://arxiv.org/abs/1205.4273v4) — Multiplier approximation with the submanifold equal to the origin.
- [Jonsson–Mustaţă, Corollary 5.4, Propositions 5.7 and 5.9, Corollary 5.11, Propositions 5.13(i) and 6.5](https://arxiv.org/abs/1011.3699v3) — Strict retraction, compactness, completion and valuation errors.
- [Pham Hoang Hiep, (2.1)](https://arxiv.org/abs/2612.27092v1) — Comparison of mixed residual masses in the local Cegrell class.
