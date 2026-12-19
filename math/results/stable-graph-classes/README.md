# Stable graph classes and wall crossing in every genus `R-RCRJEBTC`

<!-- navigation -->
[T-HH6IWLFU](../../theory/stable-graph-volumes.md) · [Q-YRJTCJTU](../../public-questions/sauvaget-class-limit.md) · [Q-DOZ4B1S9](../../public-questions/general-angle-volumes.md) · [Q-WV3A65T4](../../public-questions/cone-wall-crossing.md) · [Q-9G9I6NJK](../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Write $B=\mathcal M_{g,n}$, $\overline B=\overline{\mathcal M}_{g,n}$, $K=2g-2+n>0$, $D=3g-3+n$. Measure angles in turns: $t_i\ge0$, $V=K-\sum_i t_i>0$. Use labelled points, stack integration and purely imaginary lengths $L_i=2\pi\mathrm i t_i$. A zero denotes a cusp with nontrivial parabolic holonomy. Pull back the relative Goldman form by the holonomy of the conformal hyperbolic metric, normalized in the Weil–Petersson length–twist convention below one turn. At a positive integral turn retain the marking and fix the peripheral holonomy at the identity. Write

$$
U_d(t)=\frac1{d!}\left(\frac{\omega_t}{4\pi^2}\right)^d,\qquad
\mathcal V_{g,n}(t)=\int_B U_D(t)
$$

with the complex orientation. The extensions by zero of $U_d$ are closed. Their real cohomology classes are

$$
\boxed{\displaystyle \sum_{d=0}^D[U_d(t)]=G(t):=e^\delta\sum_\Gamma
\frac{\zeta_{\Gamma*}K_\Gamma(X)}{|\operatorname{Aut}\Gamma|}.} \tag{2.2}
$$

Here $\delta=(\kappa_1-\sum_i t_i^2\psi_i)/2$, $\kappa_1=\pi_*c_1(\omega_{\log})^2$, $\omega_{\log}=\omega_\pi(\sum x_i)$ on the universal curve. Sum over connected stable graphs of type $(g,n)$ with labelled legs. The map $\zeta_\Gamma$ glues the marked vertex curves. Use $X_e=-\psi_{e'}-\psi_{e''}$ for the two cotangent classes at a node and truncate by dimension.

To compute $K_\Gamma$, give vertex $v$ degree $d_v=2g_v-2+n_v-\sum_{i\mapsto v}t_i$, counting all flags. Orient edges $E$ arbitrarily and let $D_\Gamma$ denote inflow minus outflow. With $H_S(x)$ the indicator that some signed flow $b$ satisfies $d+D_\Gamma b\ge0$ and $b_e^2\le2x_e$ for $e\in S$, put

$$
K_\Gamma(X)=\int_{\mathbb R_+^E}e^{x\cdot X}\sum_{S\subseteq E}(-1)^{|S|}H_S(x)\,\mathrm dx . \tag{2.1}
$$

The edgeless graph gives $1$. In codimension $d$, $G_d$ is piecewise polynomial of degree at most $2d$ with rational tautological coefficients. The only possible interior walls are $t(I)=\sum_{i\in I}t_i=h$, $1\le h<K$ integral. Values and Lipschitz first derivatives extend by traces to the closed simplex. Formula (3.4) gives a finite rational test for a change of the signed volume polynomial across a generic facet.

### Incidence limits and the numerical volume

For positive integral log orders $m_i$ with $m_i/k\to t_i$, put $N=kK-\sum m_i$. Eventually $N\ge2g+1$. Let $\mathsf S_{g,n,d}$ be the incidence pushforward of the hyperplane power $N-g+d$ for lines of sections of $\omega_{\log}^k(-\sum m_i x_i)$. Then $k^{-2d}\mathsf S_{g,n,d}\to(-1)^dG_d(t)$, uniformly on compact subsets of $V>0$ for $m_i=\max(1,\lceil kt_i\rceil)$. More precisely, for $k\ge2$, nonnegative integral log orders and $N\ge\max(0,2g-1)$, the error at $\boldsymbol m/k$ in any fixed cohomology norm is uniformly $O_{g,n,d}(k^{-1})$. The estimate uses the incidence closure in the full log bundle, even when a log order is zero. With $m_i>0$ and $N\ge\max(1,2g-1)$ it also gives $[T_{k,d}]=G_d(\boldsymbol m/k)+O(k^{-1})$ on closed tests in the finite-area convention of (10.2), including its elliptic exception.

More explicitly, put $r=N+1-g$ and let $\mathsf X_k$ be the reduced closure of the lines over $B$ in $\mathbb P\pi_*\omega_{\log}^k$ over $\overline B$. Write $p$ for its projection, $\xi=c_1(\mathcal O(1))$, and $\mathsf S_d=p_*(\xi^{r-1+d}\cap[\mathsf X_k])$. For **any** nonnegative integral log orders with $\boldsymbol m/k\to t$, including the literal ceilings with zeros at cusps,

$$
\boxed{\displaystyle W(t):=\lim_{k\to\infty}\frac{(-1)^{g-1+n}}{k^{2D}}
 \int_{\mathsf X_k}\xi^{r-1+D}
 =\int_{\overline B}G_D(t)=\mathcal V_{g,n}(t).} \tag{A}
$$

The error is $O(k^{-1}+\|\boldsymbol m/k-t\|_1)$, in particular $O(k^{-1})$ for bounded rounding errors. Positive orders, with $1\le m_i=o(k)$ at cusps, give the same limit by finite-area curvature. With the original zero orders the constant top test in (T) of the flat area comparison realizes the intersection at full rank by cut weights, without assigning curvature to infinite area. Raising zero orders to one need not preserve a finite intersection.

Thus the answer to Chen–Mullane, Problem 2.4(1), is yes for the complex-oriented Segre number in the scale of Sauvaget (2), but not in general for direct equality with a positive mass. On Sauvaget's $\Delta^{\le2}_{g,n}$ ($n\ge1$, $t_n\le2$, $t_i<1/2$ for $i<n$, still $V>0$, up to relabelling), $W$ gives his (7) with the Segre interpretation, also determined by the differential system below. Elsewhere (A) implements the same numerical proposal; (7) itself is stated only on that smaller domain. The limits at positive angles on the **whole** domain determine the cusp values uniquely by continuity.

In unscaled Weil–Petersson units the complex-oriented integral is $(4\pi^2)^D W$. For $a=\sum_i\lfloor t_i\rfloor$ and $b$ the number of positive integral turns,

$$
 \int_B\frac{|\omega_t^D|}{D!}=(4\pi^2)^D(-1)^a W=(4\pi^2)^D|W|.
$$

The mass is strictly positive off resonance. For $b>0$ the real rank is $2(D-b)$ and both top integrals vanish. Even without cusps, $(g,n)=(0,4)$ and $t=(1/10,1/10,1/10,3/2)$ give $W=-1/10$. Neither a positive total without the absolute value nor a limit of unconverted positive flat masses gives this signed comparison.

### Subturn classes and integral turns

For $0\le t_i\le1$ and $V>0$, $G(t)=\exp(G_1(t))$ and the sum of the incidence limits is $\exp(-G_1(t))$, taking $G_1=0$ in dimension zero.

For arbitrary $t_i\ge0$ with $V>0$, without the upper bound of one turn, let $F:\overline{\mathcal M}_{g,n+1}\to\overline{\mathcal M}_{g,n}$ forget the extra mark of turn $u$, where $V+1-u>0$. Then for $1\le d\le D+1$,

$$
 F_*G_{g,n+1,d}(t,u)=(1-u)V G_{g,n,d-1}(t)+O((1-u)^2)\quad (u\to1).
$$

In particular $\partial_u\mathcal V_{g,n+1}(t,1)=-V\mathcal V_{g,n}(t)$. The corresponding signed top densities satisfy

$$
 \frac{U_{D+1}(t,u)}{1-u}\ \longrightarrow\ F^*U_D(t)\wedge\frac{d\mathrm{area}_{\rm hyp,t}}{2\pi}
$$

in total variation on $\overline{\mathcal M}_{g,n+1}$ after extension by zero. This holds from both sides, locally uniformly in $t$ for $V>0$, including cusps, walls and positive integral turns.

Where at most one coordinate is a positive integer, $\mathcal V_{g,n}(t)/\prod_i\operatorname{sinc}(\pi t_i)$ has a strictly positive, locally Lipschitz extension, with $\operatorname{sinc}(x)=\sin(x)/x$ and $\operatorname{sinc}(0)=1$. This integrated assertion includes cusps but does not assert joint continuity at multiple positive integral turns.

### Differentiation by saturated cuts

Suppose $n\ge1$. Sum over stable stars $\Gamma$ with center $c$ carrying mark $n$, $q\ge1$ edges all joining $c$ to outer vertices $w$, allowing parallel edges and arbitrary vertex genera. Use the original degrees $d_v$ above. Put

$$
 P_\Gamma(t)=\left\{ b_e>0:\ \sum_e b_e=-d_c,\quad
 \sum_{e\ni w}b_e<d_w\ \text{for every }w\right\}.
$$

Use $db=\prod_{e\ne e_0}db_e$ with any one edge eliminated by the equality (unit mass for one edge). At $v$ retain its old turns and append $-b_e$ for each new flag at $c$, $+b_e$ at $w$; denote these lists by $t_c,t_w$. Write $G_v$ for the graph class of the vertex type. The star on $G_c^*$ denotes formal use of (2.1)–(2.2) with real legs and total degree zero, not a metric at negative turns. Then at arbitrary turns of positive area, with inward derivatives on faces,

$$
\begin{aligned}
 \partial_{t_n}G={}&-t_n\psi_nG\\
 &+\sum_\Gamma\frac{(-1)^{q+1}}{|\operatorname{Aut}\Gamma|}
 \int_{P_\Gamma(t)}\!\left(\prod_e b_e\right)
 \zeta_{\Gamma*}\left(G_c^*(t_c)\boxtimes\mathop{\boxtimes}_{w}G_w(t_w)\right)\,db .
\end{aligned} \tag{C}
$$

For a rational center $G_c^*=1$. On $\Delta^{\le2}_{g,n}$ only such centers and $q\le2$ occur. There $s=\sum_{d=0}^D(-1)^dG_d$ is the unique continuous solution, piecewise $C^1$ on finite polyhedral subdivisions, of Sauvaget (11)–(13) read with the inequalities of (10), this lattice measure and the central unit: $s_0=1$, $s=e^{-\delta}$ for $t_n\le1/2$, and

$$
 \partial_{t_n}s=t_n\psi_n s-
 \sum_\Gamma\frac{1}{|\operatorname{Aut}\Gamma|}
 \int_{P_\Gamma(t)}\!\left(\prod_e b_e\right)
 \zeta_{\Gamma*}\left(1\boxtimes\mathop{\boxtimes}_{w}s_w(t_w)\right)\,db .
$$

The proof derives the differential system without a finite-difference recursion. Supplementary calculations distinguish it from a shortening to three and four central flags (a six-point top intersection changes), and from imposing the strict outer inequalities in a finite lattice sum (a five-point boundary term is $-274$, not $-280$). They also give the signed multiplier for labelled flat volumes in the nonintegral period convention.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)

## Supporting results

- [Integral flows and uniformly bounded mesh potentials](supporting-results/I-1Y/README.md) `R-RCRJEBTC.1Y`
- [A uniform incidence estimate on the admissible grid](supporting-results/I-J0/README.md) `R-RCRJEBTC.J0`
<!-- /proofs -->
