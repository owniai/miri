# Flat area curvature converges to Weil–Petersson powers `R-VHGAOMWN`

<!-- navigation -->
[T-KZVZAFY2](../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**MSC 2020** · Secondary: `14C17`

**Claim** Put $B=\mathcal M_{g,n}$, $X=\overline B=\overline{\mathcal M}_{g,n}$, $K=2g-2+n>0$ and $D=3g-3+n$. Use labelled points and write $t(I)=\sum_{i\in I}t_i$ for $I\subseteq[n]=\{1,\ldots,n\}$, where

$$
t_i=\frac{\theta_i}{2\pi}\ge0,\qquad V=K-t([n])>0 .
$$

Each pointed curve in $B$ carries a unique conformal hyperbolic metric with these angles and area $2\pi V$. Let $\omega_t$ be the pullback by holonomy of the relative Goldman form, normalized to agree with the Weil–Petersson form in the length–twist convention below one turn. A zero angle is a cusp with nontrivial parabolic holonomy. At a positive integral turn we keep the marking and fix the peripheral holonomy at the identity. We do not assume nondegeneracy. Use the complex orientation and orbifold integration, and set

$$
U_d(t)=\frac1{d!}\left(\frac{\omega_t}{4\pi^2}\right)^d,\qquad
\mathcal V_{g,n}(t)=\int_B U_D(t),\qquad \mathcal V_n=\mathcal V_{0,n}.
$$

On the universal curve $\pi$ with sections $x_i$ put $\omega_{\log}=\omega_\pi(\sum_i x_i)$. For integral log orders $m_i\ge0$ take

$$
L_k=\omega_{\log}^k(-\textstyle\sum_i m_i x_i),\qquad
N=kK-\sum_i m_i,\qquad m=N-g,\qquad r=m+1 .
$$

Assume $k\to\infty$ and $m_i/k\to t_i$. Eventually $N\ge2g+1$ and $E_k=\pi_*L_k$ over $B$ has rank $r$. An ordinary section $q$ has order $m_i-k$ at $x_i$ and $N$ further simple zeros. For positive log orders the flat metric $|q|^{2/k}$ has finite area and angles $2\pi m_i/k$ at the marks. The simple zeros each contribute curvature $-2\pi/k$, with sum tending to $-2\pi V$.

First take all $m_i\ge1$. On the bundle of lines $p:P=\mathbb P E_k\to B$ use the first Chern form of $\mathcal O(1)$ for the dual area metric,

$$
\alpha_k=k\,dd^c\log\int_C |q|^{2/k},\qquad dd^c=\frac{\mathrm i}{2\pi}\partial\bar\partial .
$$

Integrating on the ordinary stratum, in every genus and for $0\le d\le D$ we have

$$
T_{k,d}:=(-k^2)^{-d}p_*(\alpha_k^{m+d})\longrightarrow U_d(t). \tag{1.1}
$$

The coefficients converge in $L^1$ after extension by zero in stable compactification charts and locally on $B$ in each fixed $L^p$, $1\le p<\infty$. In particular the limit holds against all smooth complementary tests on $X$, without closedness. This gives a limit in Sauvaget’s Conjecture 1.2 for positive angles, including positive integral turns, and for unmarked curves. At a cusp one can impose $1\le m_i=o(k)$ to use (1.1), but this changes the bundle.

Indeed, the literal orders $m_i=\lceil kt_i\rceil$ at $b>0$ cusps allow poles of order $k$. For all sufficiently large $k$ the finite-area lines form a projective subbundle $i:Z=\mathbb P E_+\hookrightarrow P$ of codimension $b$, obtained by raising the zero orders to one. The uncut area metric of Sauvaget’s Definition 1.1 is undefined on the dense open complement. Taking ordinary curvature powers of the leading divergence there loses even the degree-zero fiber mass.

One can instead keep **all** the sections, the original $m$ and the power $m+d$. For a nonempty set $J$ of cusp markings take $m_i=0$ on $J$ and $m_i\ge1$ elsewhere. Replace $\alpha_k$ in (1.1) by $\alpha_k^w=k\,dd^c\log I_k$, with

$$
I_k(q)=\int_C w_k |q|^{2/k},\qquad
T^w_{k,d}=(-k^2)^{-d}p_*\big((\alpha_k^w)^{m+d}\big).
$$

The same two strong convergences hold for the admissible factors of the boundary theorem, including its uniform base derivative bound (C1). In particular choose smooth squared defining norms $0\le r_j^2\le1$ on the stable family, equal to one outside disjoint marked neighborhoods. One may take the product over $j\in J$ of factors

$$
\frac{r_j^2}{r_j^2+e^{-2R_{j,k}}}\qquad\text{or}\qquad
(r_j^2)^{1/(2R_{j,k})},\qquad R_{j,k}\longrightarrow\infty
$$

at arbitrary independent rates, with no relation to $k$. With fixed norms the stable-chart $L^1$ convergence is uniform on compact subsets of the angle domain for the ceiling orders cut at their zeros as $k$ and the minimum depth tend to infinity, and also for the uncut orders $\max(1,\lceil kt_i\rceil)$. An empty product means the unweighted area. No uniformity as $V\downarrow0$ is asserted.

Now take the literal ceiling orders, $J=\{i:t_i=0\}$ and $b=|J|>0$. Write $m_+=m-b$, and let $\alpha_+$ be the uncut curvature on $Z$. At each sufficiently large **fixed** $k$, let the constant depths in the two displayed cuts tend independently to infinity. On $P$ over $B$ the powers $(\alpha_k^w)^{b+h}$ tend in currents to $i_*(\alpha_+^h)$ for $0\le h\le m_++D$. After zero extension to $X$ the normalized pushforwards are weakly precompact, and every cluster current differs from the raised-order pushforward only on the boundary, by $O(1/k)$ in total variation, sharp already in degree one. This is a bound on the defect, not a rate in (1.1). For **power** cutoffs with depths varying over the base, (R1) requires $h\ge D$ unless the depth coefficients are constant. Formula (R5) gives the correction under the support and convergence hypotheses of Section 6, first removing the cuts at fixed $k$ and only then sending $k$ to infinity.

For positive monotone cutoffs with only level-dependent bounds on base variation, the exact criterion for independence on a smooth test $\eta$ of type $(D-d,D-d)$ on $X$ is $dd^c\eta=0$. Here $b>0$, $0<w_k\le1$ increases to one off the cusp sections and tends to one smoothly on compact sets there, including at nodes. At each sufficiently large level require a finite positive area with continuous weight, curvature semipositive after a base shift, and the ordinary-stratum interpretation of its powers. More precisely, with $H,\tau,\Lambda$ from (9.1) and the smooth comparison norm on the projective modification of the boundary theorem, require

$$
dd^c\log I_k+C_k p^*\Lambda\ge0,\qquad
\left|\log I_k-k^{-1}\log\|q\|^2\right|\le C_k(1+p^*\tau).
$$

The constants may depend on $k$. If $dd^c\eta=0$, all such pairings agree already at each sufficiently large level by (T) and tend to $\int_B U_d(t)\wedge\eta$. Otherwise two such sequences have distinct finite limits, even with the depth varied at just one cusp. On the four-pointed sphere with $t=(0,0,0,3/2)$ two limits on a single scalar test differ by $1/2$ although both signed totals tend to $-1/4$. In top degree the independent scalar tests are precisely the constants. Testing with $1$ gives the signed normalized volume $\mathcal V_{g,n}(t)$, not an assertion of positivity or a curvature construction for infinite area.

**A one-sided bound.** Keep the full bundle with $J\ne\varnothing$. Take jointly Borel factors $0\le w_k\le1$ converging uniformly to one on compact sets off the selected sections of the stable family, including at nodes. Require finite positive area on nonzero sections with continuous local weights, the growth bound above with level-dependent constants and

$$
 dd^c\log I_k\ge-C\kappa_k p^*\Lambda,\qquad \kappa_k\ge1,
$$

with $C$ independent of $k$. Use continuous-potential products, or integration on the ordinary stratum when the products agree there and have no other mass. For bounded $\kappa_k$ the zero-extended pushforwards converge weakly to $U_d(t)$, even on continuous tests. This holds also for sequences of orders with $m_i/k\to t_i$ and a fixed zero set $J$. It need not hold in total variation.

For the literal ceiling orders with at least one zero angle, prescribe a sequence of finite budgets $\kappa_k\ge1$ and fix a smooth test $\eta$ of bidegree $(D-d,D-d)$. If $dd^c\eta=0$ there is no restriction on $\kappa_k$. Otherwise convergence to the predicted pairing for every sequence in this class holds if and only if

$$
 \kappa_k=o(k)\quad(d=1),\qquad
 \sup_k\kappa_k<\infty\quad(2\le d\le D),
$$

using the condition for the specified degree. Necessity holds even within the positive monotone class of Section 7. If $dd^c\eta\ne0$ and one asks only for uniqueness among finite limits, the corresponding conditions are $\liminf_k\kappa_k/k=0$ in degree one and $\liminf_k\kappa_k<\infty$ in higher degrees. For an individual sequence in degree one the criterion is the distributional vanishing in the limit of $dd^c$ of the sum of the effective log depths divided by $k$, as specified in Section 11. This criterion concerns convergence on **all** smooth tests in that degree.

**Removing the cuts first.** At each sufficiently large fixed order with the ceiling convention, take the two displayed types of constant-depth cuts, in disjoint small marked neighborhoods away from the node collars. Take the powers, push forward and extend by zero before removing the cuts. The limit exists along any one-parameter path of depths definable in the real field with restricted analytic functions and exponentiation, with minimum depth tending to infinity. The equal-depth prescription (B20) is the case $R_j=R$ at every cusp. Changing the fixed defining norms, switching between the two types at matched depths, or changing each depth by a factor tending to one leaves such a limit unchanged. Section 12 gives a boundary formula, also in subsequential form for arbitrary speeds. In degree one all speeds have the same limit: subtract from the raised-order pushforward $k^{-2}$ times the pushforward of the divisor of the determinant of the leading-coefficient map on the quotient bundle. In degree two even different fixed positive ratios can give different currents. Every choice of cluster currents at successive orders tends to $U_d(t)$ in total variation, the same limit as the continuous extension from positive angles. None of these prescriptions makes the uncut area finite on the original full bundle.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)

## Supporting results

- [Testing area curvature by incidence classes](supporting-results/I-3F/README.md) `R-VHGAOMWN.3F`
- [Concentration of horizontal curvature on smooth families](supporting-results/I-D2/README.md) `R-VHGAOMWN.D2`
- [Boundary tightness and signed intersections on modifications](supporting-results/I-K4/README.md) `R-VHGAOMWN.K4`
<!-- /proofs -->
