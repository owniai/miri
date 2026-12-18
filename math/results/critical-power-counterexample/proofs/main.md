# Proof `R-LOT3UQ58`

<!-- navigation -->
[Statement](../README.md) `R-LOT3UQ58` · [Q-AAMQYSQE](../../../public-questions/critical-powers-and-rounding.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-YKBE6GL2](../../complete-intersection-binary-forms/proofs/main.md) — Estimate the threefold volume by the shortest lattice value uniformly in the chamber.
- [R-VJAMNZPA](../../uniform-section-volume-comparison/proofs/main.md) — Transfer the estimates to every sufficiently positive fixed section twist.
<!-- /inputs -->

**Argument** On the complete intersection threefold with the binary-form model put $H=(1,1,1)$ and take the class $D_x$ with matrix $(x,1)^t(x,1)$ for irrational $0<x<1$. It is a limit of big classes. Set $m=e^{4T}$. The determinant for $D_x+m^{-1}H$ is comparable to $e^{-4T}$ and the shortest value $y$ is comparable to the minimum of $(qx-p)^2+e^{-4T}(q^2+p^2)$ over nonzero integral pairs.

Write $p_j/q_j$ for the continued-fraction convergents and $\ell_j=\log q_j$. On $\ell_j\le T\le\ell_{j+1}$, taking $q_j,p_j$ bounds $e^{2T}y$ above by a constant times $e^{2(T-\ell_{j+1})}+e^{2(\ell_j-T)}$. This is also a lower bound up to a constant. Indeed $1/(2q_{j+1})<|q_jx-p_j|<1/q_{j+1}$ by the continued-fraction tail formula. For $0<q<q_{j+1}$ the error is at least that of the $j$th convergent. In the unimodular basis of consecutive convergents a nonzero coefficient of the second vector then forces opposite signs on the two coefficients, so the errors add in absolute value. This proves the bound when $q_j\le|q|<q_{j+1}$. Smaller positive denominators use the previous error bound, larger ones the term involving $q^2$, and $q=0$ is immediate. Hence $e^{2T}y\asymp e^{-2\operatorname{dist}(T,\{\ell_j\})}$. The threefold estimate $V\asymp(\det M)^2/y$ and homogeneity give

$$
\log\operatorname{vol}(mD_x+H)=6T+2\operatorname{dist}(T,\{\ell_j\})+O(1).
$$

One can prescribe increasing targets $u_j$ for $\ell_j$ up to bounded error whenever the gaps tend to infinity. After deleting a finite prefix take gaps greater than $\log4$ and $u_1$ large. Choose the next partial quotient nearest to $(e^{u_j}-q_{j-2})/q_{j-1}$ starting at $q_{-1}=0,q_0=1$. The error in the denominator is at most $q_{j-1}/2$, so induction gives $e^{u_j}/2\le q_j\le2e^{u_j}$.

Start with large $t_0$ and set $t_{k+1}=2t_k+\epsilon_k\sqrt{t_k}$ with signs $+,+,-,-$ repeated. Choose $x_0,x_1$ realizing respectively the even and odd targets. On $Y\times Y$ set $D=D_{x_0}\boxplus D_{x_1}$, $P=H\boxplus H$. By Künneth, the volume on the product is the product of the two volumes times $\binom63$, first for rational classes and then by continuity. Thus $\log F(m)=12T+2f(T)+O(1)$ for the volume, where $f$ sums the distances to the two target sets. The fixed-twist comparison gives the same formula for sections at integral $m$.

For $a=t_k$, $b=t_{k+1}$ and $p=t_{k-1}$, the nearest time of the parity of $k$ on $[a,b]$ is $a$ for large $k$, since $t_{k+2}>2b-a$. Hence $f(T)=\min(2T-a-p,b-a)$. After division by $T$, the minimum occurs at an endpoint and the maximum at $T_*=(p+b)/2$. Their respective limits are $1/2$ and $4/5$ since $p/a\to1/2$, $b/a\to2$. The log growth ratios therefore have limits inferior and superior $13/4$ and $17/5$. These are the suprema of powers for which the corresponding normalized limit inferior or superior is positive.

To test the bounds at the critical powers, we also need the deviations from these limiting slopes. If $\epsilon_{k-1}=-1$ then $f(a)-a/2=-\sqrt p/2$. If both adjacent signs are positive then $f(T_*)-4T_*/5=3\sqrt a/5+\sqrt p/5$. These deviations prove the two failures. Rounding $e^{4T}$ to the nearest integer changes $T$ by $o(1)$ and $f$ is $2$-Lipschitz. The small-parameter formulation follows from $\operatorname{vol}(D+tP)=t^6F(1/t)$ for the volume choice.

**Notes** Distinct exponents by themselves would not prove failure. In the recurrent examples of Filip–Lesieutre–Tosatti in dimension $N\ge3$, the choice $\ell_n=n^{10}$ gives unbounded excursions of sublinear height. By (4.4.3), the logarithmic volume exponent is $N/2$, but the ratio $\operatorname{vol}(D+sA)/s^{N/2}$ is unbounded. For their choice of representative and twist, (6.3.6) gives the same exponent for sections. Along a sequence of peaks take $m=\lfloor 1/(2s)\rfloor$. Since $1/(2m)\ge s$, volume monotonicity and the lower bound in (6.3.6) make the section ratio unbounded as well. This gives both upper-bound failures, but not the lower-bound failures.

**References**

- [Question] [Choi–Park, Question 3.7(1)–(2)](https://arxiv.org/abs/2111.00934v1) — for the eventual two-sided section estimates and the small-parameter volume estimates.
- [Comparison] [Filip–Lesieutre–Tosatti, §§4.4.2–4.4.4 and 6.3, pp. 34–35, 44, (4.4.3), (4.4.5), (6.3.6)](https://arxiv.org/abs/2312.01012v2) — Both upper-bound counterexamples follow from the volume formula and the comparison with sections.
