# Component limits of hyperbolic cone metrics and algebraic compactifications `R-5MII9MRJ`

<!-- navigation -->
[Q-9G9I6NJK](../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Fix actual turns $t_i=|L_i|/(2\pi)\ge0$ with $2g-2+n>0$ and $V=2g-2+n-\sum_i t_i>0$. Use oriented surfaces with labelled points, retaining cusps at zero turns and ordinary marks at one turn. Part I keeps the stable curve and tests two levels of metric information. Part II allows collisions and tests extensions of the normalized Weil–Petersson form by their potentials, curve integrals and powers. Part III treats auxiliary path completions. Part IV answers the compactification question by retaining distances between independent hyperbolic area samples.

### Part I. Component metrics and relative scales

There are two compact metrizable Hausdorff compactifications of the hyperbolic moduli space, with continuous forgetful maps
$$
\mathcal H_t^{\rm rel}\longrightarrow\mathcal H_t\longrightarrow\overline M_{g,n}.
$$
We use coarse spaces. Both retain the stable pointed conformal curve, including the pairing of branches at nodes. Neither requires convergence of plumbing phases. For $V\le0$ the hyperbolic space is empty by Gauss–Bonnet, so there is no such open identification.

* In $\mathcal H_t$ keep the actual hyperbolic metric on each component where it survives, and the flat limit up to **independent** positive homothety on each component where lengths go to zero. Use smooth convergence on compact sets off the special points, rescaling lengths by a constant on each collapsing component. No unscaled area escapes at the ends.
* In $\mathcal H_t^{\rm rel}$ keep also **all relative length scales**: if on each collapsing component the length is $s_v$ times a length converging to a chosen flat representative, record every $s_v/s_w$ in $[0,\infty]$, transforming inversely with the representatives. Equivalently compare lengths on any two nonzero tangent vectors away from the special points. Only limits of smooth surfaces are admitted. The proof gives the field topology also for convergence between boundary points.

**Limit tests.** On the stable dual graph put $d_v=2g_v-2+n_v-\sum_{i\mapsto v}t_i$, counting all special points in $n_v$. Write $D$ for inflow minus outflow in any orientation. In labelled plumbing coordinates $xy=q_e$ cut at radius $r$ set
$$
T_e=\log(r^2/|q_e|),\qquad c(T)=\arg\min_{d+Dc\ge0}\sum_e T_e c_e^2.
$$
Over a fixed curve the fiber of $\mathcal H_t$ is the closure of the image of $c$ on the positive orthant, modulo automorphisms. For smoothings, convergence of this flow is necessary and sufficient, up to the same finite group. At a limit $b$ the unscaled area on $v$ is $2\pi M_v$, $M=d+Db$. The end parameters are $t_i$ at marks and $b_e,-b_e$ at the initial and final branches. If $M_v>0$ they are nonnegative turns, zero denoting a cusp. If $M_v=0$ the flat length at parameter $p$ is $|z|^{p-1}e^{h(z)}|dz|$ with $h$ harmonic across zero; zero is cylindrical.

For the finer space, fix a labelled flow limit. The strictly convex problem in §3 of the proof uses the limiting metrics in the plumbing coordinates and one-dimensional cylinder equations. It solves for one $x_v$ per flat component at cut depth $R$. Set $s_v=1$, $x_v=0$ on survivors. For a smoothing sequence indexed by $j$,
$$
\lim_{R\to\infty}\limsup_{j\to\infty}\max_v|\log s_{v,j}-x_v(R,T_j)|=0.
$$
Assume throughout the smoothing tests that the stable curves converge. For a fixed lift with limiting flow, put $\Phi(d)=(1+e^{-d})^{-1}$, extended at both infinities. A proposed array of scale ratios is attained along this sequence exactly when, for every pair, $\lim_{R\to\infty}\limsup_j |\Phi(x_v-x_w)-\Phi(\log r_{vw})|=0$. Use the same plumbing coordinates for the lengths and the end data. On coarse spaces test the orbit of the **entire** record, not the entries separately: all lifted cluster records must belong to one orbit. Even after fixing the flow its stabilizer may act on the ratios. For sequences of boundary points use the field topology of §2.

For example, a rational leaf of degree $-m\le0$ on a surviving component has length scale asymptotic to a positive constant times
$$
E_m(T)=\begin{cases}e^{-mT}&m>0,\\1/T&m=0.\end{cases}
$$

**Algebraic models.** Write $w_i=1-t_i$, $w(I)=\sum_{i\in I}w_i$. For $\mathcal H_t$ a homeomorphic complex algebraic compactification exists exactly in the following cases:

1. $g\ge1$ and all $t_i\le1$;
2. $g=0$ and there is no partition $[n]=I\sqcup J\sqcup H$ with $w(I)>1$, $w(J)>1$, $w(H)<0$.

In these cases the flow on each graph is independent of $T$. For $\mathcal H_t^{\rm rel}$ require in addition that **none** of the following stable graphs of type $(g,n)$ occur. A tail here is a rational end vertex of degree $-m\le0$; a connector is a rational vertex with two node branches and only ordinary marks. All vertices other than the indicated tails and connectors must survive ($M_v>0$).

* **Separate tails:** two tails attached to one vertex.
* **Connector and tail:** subdivide an edge by one connector and attach a tail to one original endpoint.
* **Two connectors:** subdivide an edge by two successive connectors.

Impose stability and the stated survival conditions on the completed graph, not on the intermediate one-edge diagram. In particular, a rational vertex carrying a loop in genus one may acquire its third flag from the tail. In the last two tests start with one edge joining two vertices for $g=0$, or one loop on a vertex of genus $g-1$ for $g\ge1$.

In every affirmative case the indicated space maps homeomorphically to $\overline M_{g,n}$. In every negative case that space is not even abstractly homeomorphic to a finite-type complex algebraic variety.

**Allowing additional data** means asking only for a proper finite-type complex algebraic compactification of $M_{g,n}$ with a continuous map to the indicated space extending the given conformal identification on the algebraic open interior. For $\mathcal H_t$ the test is unchanged; its obstruction already uses the surviving metrics. For $\mathcal H_t^{\rm rel}$ there is exactly one relaxation: separate tails are allowed if in **every** such graph $m_1,m_2>0$ and $m_1/m_2\in\mathbb Q$. The other tests still apply.

For example, in genus one with four turns all equal to $2/3$, the two pairs of marks can lie on separate tails with $m_1=m_2=1/3$. The first space is the stable-curve space. The second has no homeomorphic algebraic model, but algebraic blowups can record its limits. With all four turns equal to $1/2$ both tails are critical ($m_1=m_2=0$), and even that last conclusion fails.

### Part II. Collisions, curve degrees and powers

In this part write $B=\mathcal M_{g,n}$, $\overline B=\overline{\mathcal M}_{g,n}$, $D=3g-3+n$ and $a_i=\max(w_i,0)$, with $a(S)=\sum_{i\in S}a_i$. Use coarse spaces for topology, writing $|X|$ for the coarse space of an orbifold. There are positive rational auxiliary weights $A_i\le1$ for which the smooth Hassett stack $X_+=\overline{\mathcal M}_{g,A}$ has projective coarse space and allows a set $S$ of sections to coincide exactly when $a(S)\le1$. Degrees and merged turns $1-w(S)$ use the **signed** $w_i$, not the auxiliary weights.

Reduction $\rho:\overline B\to X_+$ gives a continuous quotient of the first metric compactification:
$$
\mathcal H_t\longrightarrow\mathcal H_+\longrightarrow |X_+|.
$$
Keep the weighted curve and the component metrics of Part I on just the components left by reduction, with merged marks. Forget contracted trees and their scales. The space $\mathcal H_+$ is compact metrizable Hausdorff. Its fibers are the same closed flow images as in Part I, now on the reduced graphs with $d_v=2g_v-2+k_v+\sum_{i\mapsto v}w_i$, where $k_v$ counts node flags. Over a smooth weighted curve the limit is the actual merged hyperbolic metric of area $2\pi V$.

Take $\Omega_t=\omega_t/(4\pi^2)$ for the relative Goldman pullback in the Weil–Petersson length–twist normalization, with complex orientation. It need not be positive or nondegenerate. Write $dd^c=\mathrm i\partial\bar\partial/(2\pi)$. In a labelled node chart set
$$
\mathcal F_\Gamma(\ell)=\min_{d+D_\Gamma c\ge0}\tfrac12\sum_e\ell_e c_e^2,\qquad \ell_e=-\log|q_e|^2,
$$
where $D_\Gamma$ is inflow minus outflow and zero lengths mean contraction. On either base one can choose a local potential of $\Omega_t$ from the hyperbolic half-square such that subtracting $\mathcal F_\Gamma(\ell)$ leaves a continuous finite part on the corresponding field closure ($\mathcal H_t$ over $\overline B$, $\mathcal H_+$ over $X_+$). At a fixed curve the finite parts for all constant changes of plumbing units, with the total potential fixed, separate precisely the corresponding component records up to simultaneous automorphism. They do not record relative flat scales. The zero extension on $X_+$ has continuous local potentials on the smooth-curve locus, including collisions. Restricting by these potentials to a smooth-curve stratum with fixed coincidence groups gives the form for the merged turns.

#### Five equivalent conditions

A **split obstruction** means $g\ge1$ with some $t_i>1$, or $g=0$ with a partition $I,J,H$ as forbidden in Part I. Algebraic compactifications below use the given algebraic open identification. In the curve test allow **any** proper finite-type complex algebraic space compactifying $M_{g,n}$. For intersection and power statements a smooth projective model is a smooth proper algebraic orbifold with finite stabilizers, interior $B$ and projective coarse space. Use real singular cohomology and orbifold multiplicities. A common source has proper dominant generically finite maps to the model and to $\overline B$, with the same inverse interior and compatible with the given identification there.

1. There is no split obstruction.
2. The map $\mathcal H_+\to |X_+|$ is a homeomorphism.
3. On some such proper algebraic compactification $X$ there is **one** class $\alpha\in H^2(X,\mathbb R)$ such that for **every** algebraic map $u:C\to X$ from a smooth complete curve generically in $M_{g,n}$,
   $$
   \langle u^*\alpha,[C]\rangle=\int_{u^{-1}M_{g,n}}u^*\Omega_t .
   $$
   Maps need not be embeddings. Compute the integral after finite curve base change admitting a stable family and divide by the degree of that cover. Equivalently one may require the test just for maps already admitting such a family.
4. Some proper algebraic compactification admits locally bounded potentials for the interior form on a common resolution with the stable space. More precisely, on a smooth common source (a generically finite cover is allowed), each point has **one neighborhood** with a bounded real function on its interior part whose $dd^c$ there is the pulled-back form.
5. On **some** smooth projective model $X$ with a morphism to $|X_+|$ extending the interior identification, $[\Omega_t^2]^0_X=([\Omega_t]^0_X)^2$. This condition is vacuous for $D<2$.

Here $[\eta]^0_X$ means take the class **after extending the indicated interior form by zero**. If the conditions fail, $\mathcal H_+$ is not even abstractly homeomorphic to a finite-type complex algebraic variety. If they hold, the potentials on $X_+$ can be taken continuous everywhere, and all powers agree with cup powers on $X_+$ and $\overline B$. If some $t_i>1$ in this case, necessarily $g=0$ and $X_+$ has no nodal curves. For example, for signed weights $(1,1,a,-b_1,\ldots,-b_r)$ with $0<a\le1$, $b_j>0$ and $\sum b_j<a$, one gets $X_+=(\mathbb P^1)^r$, with hyperplane classes $H_j$, and
$$
[\Omega_t]^0_{X_+}=-V\sum_j b_j H_j,\qquad
\int_B\Omega_t^r/r!=(-1)^r V^r\prod_j b_j .
$$

#### Trace, curves and pushforward

For $X=\overline B$ or $X_+$ let $\pi$ denote the universal curve with sections $P_i$ and put
$$
\delta_X=\tfrac12\pi_*c_1(K_\pi+\textstyle\sum_i w_iP_i)^2.
$$
The degree-two trace $\Theta_X=[\Omega_t]^0_X$ is $\delta_X$ plus the node divisors with coefficients $\mathcal F$ of their unit orders, with no collision-divisor correction on $X_+$. For every smooth complete curve with a stable family $f:C\to\overline B$ generically in $B$ the integral is absolutely convergent and equals
$$
\int_{f^{-1}B} f^*\Omega_t=\deg_C f^*\delta_{\overline B}
 +\sum_{x\notin f^{-1}B}\mathcal F_{\Gamma_x}\big((\operatorname{ord}_x q_e)_e\big).
$$
These are orders on the smooth source in lifted node coordinates. In the obstructed case the order correction cannot be supplied by **any** class as in condition 3, even without asking for any metric records or potentials.

For every smooth projective model $X$ and $0\le d\le D$, the powers have locally integrable coefficients and closed order-zero extensions, with classes $B_{d,X}=[\Omega_t^d]^0_X$ (no factorial). Take a smooth projective common source $p:Y\to X$, $f:Y\to\overline B$ with simple normal crossings inverse boundary, and let $e=\deg p$ in the orbifold convention. Use the pulled-back interior form on $Y$. Then
$$
\begin{aligned}
\Theta_Y&=f^*\delta_{\overline B}+[R_Y],\qquad R_Y=\sum_i\mathcal F(N_i)D_i,\\
e(\Omega_t^d)^0_X&=p_*\big(\big((f^*\Omega_t)^d\big)^0_Y\big),\\
e B_{d,X}&=p_*B_{d,Y}=\lim_{k\to\infty}(p\nu_k)_*\big((f\nu_k)^*\delta_{\overline B}+[Z_k]\big)^d .
\end{aligned}
$$
Here $N_i$ is the column of node orders along $D_i$; $\nu_k$ principalizes the pulled-back integral-flow ideal of mesh $1/k$ and $Z_k$ is its divisor divided by $2k^2$ (§15). The mesh error is $O(1/k)$ on each fixed smooth closed test on a fixed model with fixed common source.

#### The square obstruction

For $D\ge2$ put $\Delta_X=\Theta_X^2-B_{2,X}$. Then
$$
e\Delta_X=p_*\Delta_Y-p_*(\Theta_Y-p^*\Theta_X)^2,\qquad
\int_X\Delta_X H_X^{D-2}\ge0
$$
for **every** ample coarse class $H_X$. For each irreducible double stratum $W$ on $Y$ use the two columns $N_1,N_2$ at a general point, and put $u_i(c)=\tfrac12\sum_e(N_i)_e c_e^2$. With $\mathbb R_+=[0,\infty)$ the formula is
$$
\begin{aligned}
\mathcal P_W&=\{x\in\mathbb R_+^2:\ \exists c,\ d+D_\Gamma c\ge0,\quad x_i\ge u_i(c)-\mathcal F(N_i)\ (i=1,2)\},\\
\Delta_Y&=\sum_W 2\,\operatorname{area}(\mathbb R_+^2\setminus\mathcal P_W)\,[W].
\end{aligned}
$$
The coefficient of the closure of $W$ is positive exactly when $\mathcal F(N_1+N_2)>\mathcal F(N_1)+\mathcal F(N_2)$.

With a split obstruction the inequality is **strict on every** smooth projective model mapping to $|X_+|$ as in condition 5, and in dimension two on **every** smooth projective model without this requirement. In any dimension, even without domination, no smooth projective model in the obstructed case has both the square identity for $t$ and **all** power identities for the all-cusp form $\Omega_{\mathbf0}$. We do not assert strictness for $t$ alone on every higher-dimensional contraction.

These obstructions concern the stated records or compatibility tests. They do not rule out ordinary extensions of the interior class, more singular potentials, accidental numerical equalities, or other compactifications with weaker requirements. These intersection statements do not use a distance completion.

### Part III. Length completions

Start from the ordinary cone Weil–Petersson length for auxiliary weights $A_i$ as in Part II. In weighted node charts also charge for the variation of the minimizing flow for the **actual** turns. The additional speed is multiplied by $h(R)$, where $h\ge0$ is bounded continuous on $[1,\infty)$ and $R$ is one minus the log norm of the canonical section of the reduced nodal divisor. The path norm is the quadratic sum in (L) below. Paths stay in the smooth distinct locus.

For every such choice the completion is compact. If $\liminf_{R\to\infty}h(R)=0$ it is homeomorphic to $|X_+|$. If the lower limit is positive it is homeomorphic to $\mathcal H_+$. Both identifications extend the identity on the interior. Thus there is a homeomorphic algebraic compactification exactly when the lower limit vanishes or there is no split obstruction. In the split case the first completion forgets some surviving metric data. For all turns strictly below one we can take $A_i=1-t_i$ and recover the ordinary cone Weil–Petersson distance. At higher turns these are auxiliary distances, not the distances of an indefinite form.

### Part IV. Distances between area samples

Consider the weighted conformal limit together with the locations and mutual distances of independent samples from normalized hyperbolic area. Distances are intrinsic to the **surface**, without rescaling. The weighted curve preserves the labelling, complex orientation and pairing of branches; the distances detect shortcuts through regions of vanishing area. This specifies one geometric compactification for Problem 2.4(2).

Complete the finite tips and leave cusps at infinity. Let $\mathcal C_+\to X_+$ be the weighted universal curve. For $j\ge1$ let $P_j$ be the law of the ordered locations and their mutual distances on
$$
 Z_j=\left|\mathcal C_+^{\times_{X_+}j}\right|\times[0,\infty]^{\binom j2}.
$$
Use the coarse space **after** taking the fibre product. Put the compact interval topology on the extended half-line, and use weak convergence of probabilities. Let $\mathcal D_t$ be the closure of the graph of all the $P_j$ over the smooth distinct locus of $|X_+|$.

This is a compact metrizable compactification. It is minimal for these observations: every compact Hausdorff compactification continuously retaining the weighted curve and these laws maps continuously onto it by a unique extension of the identity. In fact $P_{2M}$ alone suffices, for any integer $M$ bounding automorphism orders on $X_+$. With any metric inducing weak convergence on the whole probability space of $Z_{2M}$, the pullback by this law has completion $\mathcal D_t$.

Each boundary record gives a weighted curve, the unscaled hyperbolic metrics on all surviving components, and the limiting distances on and between their regular parts, up to one automorphism. Conversely these data determine all the laws. Sections 21–22 give a test for the distances using the stable curve and the rates of plumbing. In particular even the relative scales of Part I need not determine distances between survivors: the same record in $\mathcal H_t^{\rm rel}$ can allow an intervening passage of any length in $[0,\infty]$.

The following are equivalent:

1. There is no split obstruction as in Part II.
2. $\mathcal D_t\to|X_+|$ is a homeomorphism.
3. $\mathcal D_t$ is homeomorphic, even abstractly, to a finite-type complex algebraic variety.
4. On some proper finite-type complex algebraic space compactifying the given algebraic open $M_{g,n}$, the law on $[0,\infty]$ of the distance $d$ between two independent area samples extends continuously, **without recording either location**.

In the split case there is an $r_0>0$ such that for each fixed $0<r<r_0$ not even the single function
$$
 Q_r=\mathbb E\big[(1-d/r)_+\big]
$$
extends continuously to any model in 4. On the two-edge families in §25 the germ of $Q_r$ at zero distinguishes the unordered pair of free incoming turns whenever the smaller is below one. It is identical for all pairs with both turns at least one over the same fixed two-node curve. Without a split all these observations extend on $|X_+|$, which below one turn recovers the ordinary weighted completion. The obstruction does not exclude algebraic compactifications that forget metric information.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
