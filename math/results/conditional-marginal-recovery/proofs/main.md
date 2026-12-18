# Proof `R-RSA1B2TN`

<!-- navigation -->
[Statement](../README.md) `R-RSA1B2TN` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-48ICC0CB](../../frozen-coordinate-energy-bound/proofs/main.md) — Lower bound conditional on the recorded coordinates.
- [R-WM08P1XJ](../../logarithmic-jacobian-bound/proofs/main.md) — Upper bound with determinant penalty and entropy-small jet error.
- [R-0Q33Y5UB](../../small-label-sets/proofs/main.md) — Absorption of depths on exceptional labels.
- [R-GANW0YS9](../../weighted-measurable-selection/proofs/main.md) — Encoding by a small set and discretized weights.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Quantized comparison and smooth dual tests.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — The one-coordinate replacement estimate and entropy growth of the dual.
<!-- /inputs -->

**Argument** Fix small $\varepsilon>0$. Use $r=\lceil10\varepsilon^{-9}\rceil$, $s=\lfloor\varepsilon^{-1/(2n)}\rfloor$ in the jet, small-set and weighted selection estimates. Write $j_i$ for the dyadic upper rounding of $1+\bar d_i+(h_i)_+$ and $v_i$ for the selected matrix potential in system $i$.

Write $d=d_Q$. The marginal on $I_i$ has entropy per point relative to $m_i^{N_i}$ at most $C(1+d)$ by data processing and bounded density ratios. Use the jet construction on each $I_i$, writing $d_{ia}$ for the depths, $B_i$ for the matrix penalty, $R_i$ for the logarithmic ratio error and $Y_i$ for the uniform small-set loss. Below, errors denoted by $o(1)$ vanish when we take the upper limit as $k\to\infty$ and then let $\varepsilon\downarrow0$, uniformly in $Q$. Suppose initially $A=\sum_i\mathbb E\bar d_i<\infty$. By the depth inequality, $h_i\ge-o_k(1)$ and the logarithmic Jacobian estimate, $\sum_i\mathbb E(B_i+(h_i)_+)\le A+o_k(1)(1+d),\qquad \sum_i\mathbb E j_i\le C(1+d+A)$.

Form the union of the selected labels and the complements $I_i^c$ and denote it by $U$. Pad this set in natural order to a total of $u=\lceil(2q+1)\varepsilon^6 N\rceil$ labels, which is possible since $N-N_i=o(N)$. Put $J=U^c$ and $\lambda_i=|J|/N_i$. Record $U$, the scales, selected subsets and levels, the integers $\lfloor(1+h_i)/(\varepsilon j_i)\rfloor$ and the cell of $\widehat\mu$ in a fixed finite partition of $W_1$-diameter $\varepsilon$. At fixed scales there are at most $C_{\varepsilon,q}\exp(C_q N\varepsilon^6\log(1/\varepsilon))$ records $Z$, by counting choices of $U$ and $O_q((2+\varepsilon^{-2})^q)$ assignments per label there. Thus $\mathsf H(Z)/N\le C_q\varepsilon^6\log(1/\varepsilon)+O_{\varepsilon,q}((1+d+A)/N)$ by comparing each $\log_2 j_i$ to the geometric law $2^{-l-1}$ on the nonnegative integers.

Let $\mathcal A=\sigma(Z,x_U)$ and let $\rho$ be the average conditional marginal on $J$. Its distance from the conditional mean of $\widehat\mu$ is at most $u/N$, and that mean is within $\varepsilon$ of $\widehat\mu$ by convexity. Conditioning on the discrete record adds exactly $\mathsf H(Z)$ to the mean relative entropy. Split off $x_U$ by the chain rule and discard its nonnegative entropy. Superadditivity and convexity give $W_1(\rho,\widehat\mu)\le\varepsilon+u/N,\qquad (1-u/N)\mathbb E D(\rho)\le d+\mathsf H(Z)/N$.

Now $f_i=\min\{j_i/\varepsilon,\sup v_i-v_i\}$ are $\mathcal A$-measurable. Outside $U$ use the pointwise selection bound, except at the fewer than $\varepsilon N_i$ labels with $d_{ia}>j_i/\varepsilon$. The union of these exceptional labels with $U\cap I_i$ has size at most $\lceil 2\varepsilon N_i\rceil$. We need not record this union. By the small-set estimate, the depth inequality and the energy bins,

$$
\begin{aligned} \mathbb E(\bar d_i\mid\mathcal A)&\le\lambda_i\rho f_i+\mathbb E(\Xi_i'\mid\mathcal A),\\ h_i&\le\lambda_i\rho f_i+\mathbb E(\Xi_i'-B_i\mid\mathcal A), \end{aligned}
$$

where $\Xi_i'=B_i/s+Y_i/N_i+R_i/N_i+3\varepsilon j_i+o_k(1)$ with a nonnegative uniform remainder. Thus $\sum_i\mathbb E \Xi_i'\le o(1)(1+d+A)$ by the scale bounds. In the first line use $\rho f_i\le C(1+D(\rho))$ by the normalized exponential bound. Then the conditional entropy bound gives $A\le C(1+d)+o(1)A$. After absorption the bound holds without the preliminary assumption by conditioning $Q$ on $\{\sum_i\bar d_i\le M\}$ and letting $M\to\infty$. These events exhaust a full-measure set and the conditional entropies converge by integrability of the entropy density.

For any finite-entropy probability $\sigma$, duality, the matrix energy comparison and the matrix bounds give $\sigma f_i\le E_i(\sigma)+(1+o_k(1))B_i+o_k(1)$. Condition on $\mathcal A$ with $\sigma$ fixed or $\mathcal A$-measurable. Since $\lambda_i\le1$ and $f_i\ge0$, the $B_i$ terms cancel to leading order, giving $h_i-E_i(\sigma)\le(\rho-\sigma)f_i+\mathbb E_Q(\Xi_i\mid\mathcal A), \qquad \sum_i\mathbb E_Q \Xi_i\le o(1)(1+d_Q)$, where $\Xi_i=\Xi_i'+o_k(1)(1+B_i)$ are nonnegative functions of the tuple independent of $Q$. Take $\sigma=\rho$ for the upper half of the absolute-error estimate.

For the reverse inequality apply the frozen-coordinate bound to the conditional law $P$ on $J$, freezing the discarded coordinates. For $a_i=N_i^{-1}D(P\Vert m_i^J)$ the same chain rule gives $\mathbb E a_i\le C(1+d)$. Optimizing over normalized potentials and using the normalized exponential bound gives $\mathbb E(h_i\mid\mathcal A)\ge E_i(\rho) -C(1-\lambda_i+1/k)(1+D(\rho))-a_i/k-O(\log k/k)$. Since $|h_i-\mathbb E(h_i\mid\mathcal A)|\le\varepsilon j_i$, the scale bounds and the conditional entropy bound finish the proof by diagonalization.

All conclusions hold with $D,d_Q$ relative to $\nu=w m$ a probability with $w\ge c>0$ and $w\in L^{1+p}(m)$ for some $p>0$. Indeed $N^{-1}D(Q\Vert m^N)=d_Q+\mathbb E_Q\widehat\mu\log w \le (1+1/p)d_Q+p^{-1}\log\nu(w^p)$ by entropy duality and truncation. Use this comparison for all error terms. To retain a leading coefficient of one in the conditional entropy bound, repeat the chain rule with reference $\nu^N$. The same record and conditional law work. The $E_i$ remain continuous on entropy sublevels. Changing the reference Hilbert volume to $\nu$ changes each $h_i$ by $O(\log k/k)$, since the relative Gram eigenvalues lie between a positive constant and $k^C$ by submean.

For the square estimate, reference comparison reduces the problem to one system with its smooth reference $m$. Here $\Delta$ denotes the unscaled determinant in metric units and $\ell_x$ the evaluation row. Write $P=\sigma^N$, $R_0=1+D_m(\sigma)$ and $g=1+h_k\ge1/2$ for large $k$. For any nonnegative measurable $V$ on $X^N$ we claim $\mathbb E_Q V\le b(1+d_Q)\text{ for all finite-entropy }Q \quad\Longrightarrow\quad \mathbb E_P(gV)\le CbR_0^2$. Indeed $\mathbb E_P(g\mid x_a)\le CR_0$ uniformly. With $x_a$ fixed the integral of $|\Delta|^2$ in the other variables against $m^{N-1}$ is $(N-1)!\|\ell_{x_a}\|^2$ by orthonormality. Since $\|\ell_{x_a}\|^2\asymp k^n$ by Theorem 1 of Zelditch, some tuple has $g\le C$. Replace the other points successively by independent $\sigma$-samples. Each replacement increases the mean by at most $CR_0/N$ by the normalized exponential bound and entropy duality applied to the slice normalized by its supremum.

For $W=\min(g,M)$, $M\ge1$, test with $Q=WP/\mathbb E_P W$. Expanding the entropy gives

$$
(\mathbb E_P W)d_Q\le \frac1N\mathbb E_P W^2+ \frac1N\sum_a\mathbb E_P[g\log^+((d\sigma/dm)(x_a))]+O(1) \le \frac1N\mathbb E_P W^2+CR_0^2 .
$$

Here $\int\log^+(d\sigma/dm)\,d\sigma\le D_m(\sigma)+1/e$. For $V=g$ the hypothesis holds with fixed $b$ by the conditional comparison just proved and the normalized exponential bound. Thus $\mathbb E_P W^2\le\mathbb E_P(Wg)\le C(R_0^2+\mathbb E_P W^2/N)$. Absorb, test with general $V$ and send $M\to\infty$. This proves the weighted estimate and $\|g\|_2\le CR_0$.

Use the conditional upper estimate under $P$ with target $\sigma$, dropping the system index. At each dyadic scale $j_0$,

$$
\mathbb E_P[\mathbf1_{\{j=j_0\}}e^{|J|D(\rho\Vert\sigma)}] \le C_\varepsilon\exp(CN\varepsilon^6\log(1/\varepsilon)).
$$

Indeed for a fixed record $z$ and fixed $x_{U(z)}$, the remaining law is $\sigma^J$ conditioned on the record event of probability $p_z(x_{U(z)})$. Superadditivity gives $|J|D(\rho\Vert\sigma)\le-\log p_z$. Integration cancels the factor $p_z$. Summing over the records at this scale now gives the estimate by the preceding count.

Put $p=\varepsilon\sigma f/j\le CR_0/j$ by the normalized exponential bound and $p'=\varepsilon\rho f/j$. On $\{p'-p>\varepsilon^2\}$, data processing with success probability $\varepsilon f/j$ and Pinsker's inequality give

$$
D(\rho\Vert\sigma)\ge D(\mathrm{Ber}(p')\Vert\mathrm{Ber}(p)) \ge\max\{2\varepsilon^4,\ \varepsilon^2\log(j/(CR_0))-\log2\}.
$$

The second bound uses binary entropy at most $\log2$ (if $p=0$ the event is null). Use half of $|J|$ in each bound. Since $\varepsilon^6\log(1/\varepsilon)=o(\varepsilon^4)$, the probability of this event at scale $j_0$ is at most $C_\varepsilon e^{-cN\varepsilon^4}\min\{1,(C_\varepsilon R_0/j_0)^3\}$ once $|J|\varepsilon^2/2\ge3$ and $\varepsilon$ is small. Multiplying by $(j_0/\varepsilon)^2$ and summing the two geometric tails gives $\|T\|_2=o_k(1)R_0$ for $T=((\rho-\sigma)f-\varepsilon j)_+$.

Finally $e_+=(h_k-E(\sigma))_+\le g$ and $g_0=\varepsilon j\lfloor g/(\varepsilon j)\rfloor$ is $\mathcal A$-measurable. Multiply the positive-part bound from the conditional upper estimate by $g_0$. By Cauchy–Schwarz and the weighted estimate for $\Xi$ and $j$ (using the scale bounds after absorption), $\mathbb E_P e_+^2\le\mathbb E_P(g_0e_++\varepsilon jg) \le\mathbb E_P[g(T+\Xi+2\varepsilon j)]=o(1)R_0^2$. The frozen-coordinate bound with all points free gives $\mathbb E_P h_k\ge E(\sigma)-o_k(1)R_0$ by the normalized exponential bound. Hence the negative part has mean $o(1)R_0$ and is bounded by $CR_0$, proving the claim.

For sharpness on $\mathbb P^1$ use $\mathcal O(1)$ with the Fubini–Study metric. Take uniform angle and $t=-\log|z|^2$ of density proportional to $t^{-2}(\log t)^{-2}$ for $t\ge e$. The entropy is finite since the reference density in $t$ is comparable to $e^{-t}$ and $\mathbb E t<\infty$. The Vandermonde factor gives $h_k\ge\min(t_1,t_2)/(kN)-C_k$. The minimum has tail comparable to $t^{-2}(\log t)^{-4}$, so every moment of order $p>2$ diverges.

**Notes** Changing the smooth reference to a density bounded below and in $L^{1+p}$ uses finite entropy comparison for error terms and the original reference in the leading chain rule. Independence enters the square estimate. The radial example on the projective line rules out general higher powers.

**References**

- [Zelditch, Theorem 1, arXiv:math-ph/0002009v1](https://arxiv.org/abs/math-ph/0002009v1) — the positive-line-bundle Bergman expansion, with the volume rescaled to probability.
