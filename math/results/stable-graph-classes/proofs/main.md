# Proof of stable graph classes and wall crossing in every genus `R-RCRJEBTC`

<!-- navigation -->
[Statement](../README.md) `R-RCRJEBTC` · [T-HH6IWLFU](../../../theory/stable-graph-volumes.md) · [Q-YRJTCJTU](../../../public-questions/sauvaget-class-limit.md) · [Q-DOZ4B1S9](../../../public-questions/general-angle-volumes.md) · [Q-WV3A65T4](../../../public-questions/cone-wall-crossing.md) · [Q-9G9I6NJK](../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** The closed-simplex estimate is algebraic and requires admissible orders; unmodified ceilings can fail near zero area. The volume comparison is on the purely imaginary length axis at positive area, with complex orientation. Positive mass requires rescaling and an absolute value. At cusps we use intersections or cut weights at full rank, not infinite area. Sauvaget (7) is stated only on the smaller domain; elsewhere we implement the same Segre limit.

<!-- inputs -->
**Inputs**

- [R-VHGAOMWN](../../flat-area-comparison/proofs/main.md) — Identify the compactified limit with the normalized holonomy form. Use (T) for the full-rank realization of the top intersection at cusps.
- [R-VHGAOMWN.3F](../../flat-area-comparison/supporting-results/I-3F/proofs/main.md) — Annihilate exact tests at finite order and identify the normalized incidence classes.
- [R-RCRJEBTC.J0](../supporting-results/I-J0/proofs/main.md) — Evaluate the quantitative incidence limit by graph capacities and compute the first-order pushforward at one turn.
- [R-VBJOZC9Q](../../capacity-splines/proofs/main.md) — Compute each capacity moment, bound its degree and regularity, and form the wall operator.
- [R-VE5JGQZ4](../../orientation-and-resonance/proofs/main.md) — Use the signature for the conversion to positive mass, and the signed density and its one-turn limit to exclude boundary loss.
<!-- /inputs -->

**Argument** We first identify the graph classes, then take their top degree for the volume comparison. Differentiating the capacity integral gives a second way to identify the number on the smaller domain. The supplementary calculations separate this limiting identity from finite-order formulas and from a change of volume convention.

### Graph classes and walls

At every positive grid point with $k\ge2$ and $N\ge\max(1,2g-1)$, (10.2) identifies the closed-test class of $T_{k,d}$ with $(-1)^dk^{-2d}\mathsf S_{g,n,d}$. This exact identity makes $T_{k,d}$ vanish on exact tests. On closed tests the two signs cancel in the grid estimate. By (1.1) we may pass to the limit on exact tests on $\overline B$, proving closedness of the zero extensions of $U_d$. For each $t$ of positive area take $m_i=\max(1,\lceil kt_i\rceil)$. Then $N\ge2g+1$ for all large $k$. On a closed test $\eta$ the same identity and the admissible-grid estimate give

$$
\int_B U_d(t)\wedge\eta=\lim_k(-1)^d k^{-2d}\int_{\overline B}\mathsf S_{g,n,d}[\eta]=\int_{\overline B}G_d(t)[\eta].
$$

Duality gives (2.2). For each compact subset of $V>0$ the threshold is uniform. The grid estimate also applies to any other sequence in the claim, with an additional error controlled by $\|\boldsymbol m/k-t\|_1$.

In fact for any $k\ge2$, $m_i\ge0$, $N\ge\max(0,2g-1)$, the incidence estimate and the Lipschitz bound for the graph polynomials give

$$
 \left\|k^{-2d}\mathsf S_d-(-1)^dG_d(t)\right\|
 \le C_{g,n,d}\left(k^{-1}+\|\boldsymbol m/k-t\|_1\right).
$$

This estimate, unlike (10.2), includes zero orders and uses the polynomial trace at $V=0$.

By (3.2) the coefficient of $X^\alpha$ contributes degree $2(|E|+|\alpha|)$ in vertex degrees in codimension $|E|+|\alpha|$ after gluing. Each power of $\delta$ costs at most two more degrees. The capacity result gives the walls and regularity, also on faces. Apply (3.4) before integrating the top class. Log kappa insertions reduce to cotangent intersections by forgetting extra marks successively: $\kappa_j=\pi_*\psi_{\rm new}^{j+1}$ and $\kappa_j^{\rm new}=\pi^*\kappa_j+\psi_{\rm new}^j$; the old cotangent correction divisors are killed by $\psi_{\rm new}$. In the resulting vertex integral let $h$ be the genus and $b$ the number of flags, including any extra marks introduced in this reduction. Write $\beta$ for the cotangent exponents. A top contribution requires $|\beta|=3h-3+b$. Then the Witten–Kontsevich number is $J_{h,b}(\beta)/\prod_i 4^{\beta_i}(2\beta_i+1)!!$ by Liu–Xu (2.7): shifted insertions have positive excess degree and drop out. Only $L=0$ occurs in (2.4), so (2.4)–(2.5) give a rational recursion from $1$ and $1/24$ in descendant normalization ($J_{1,1}(1)=1/2$). An unmarked positive-dimensional vertex with no insertions cannot contribute. A facet changes the polynomial exactly when a resulting rational coefficient is nonzero. On a fixed cusp face take common traces and combine coincident cuts.

#### Angles at most one turn

For a connected proper set of vertices with genus $h$ (including cycles), legs $I$ and $b$ outgoing edges, the total degree is

$$
2h-2+b+\sum_{i\in I}(1-t_i).
$$

It can be negative only for a rational tail with $b=1$. To see that these are all the constraints, connect a source to the positive vertices with capacities $d_v$ and the negative vertices to a sink with capacities $-d_v$. Give each orientation of an edge capacity $\sqrt{2x_e}$ if constrained and otherwise a bound larger than the total supply. By max-flow min-cut all demands are met exactly when, for each vertex set, its deficit is at most the capacity entering it. Disconnected sets add no constraints, since the inequalities add over their components.

Thus only bridges with a deficient rational side matter. For such a bridge $e$ let $c_e$ be half the square of that deficit. The side is unique since $V>0$. In (2.1) a redundant edge cancels by inclusion and exclusion. Otherwise the alternating sum is $\prod_e\mathbf1_{x_e<c_e}$, giving $K_\Gamma=\prod_e(e^{c_eX_e}-1)/X_e$.

Let $\Delta_I$ denote the divisor cutting off the rational tail with legs $I$. Use only stable splits and put $c_I=(t(I)-|I|+1)_+^2/2$. In genus zero count each split once, using its deficient side if it has one. Expanding $\exp(\sum_I c_I\Delta_I)$ gives exactly the remaining graph sum. Indeed, distinct compatible tail divisors meet transversely in their common tree stratum, and incompatible ones are disjoint. A rational tail with a specified set of legs occurs at most once: two nested copies with the same labels would enclose an unmarked genus-zero tree with two attachments, contrary to stability. A further occurrence of the same divisor in a product restricts to the normal class $X_e$. Its positive powers thus supply $\sum_{m\ge1}c_e^m X_e^{m-1}/m!$. The labelled splits with their unique deficient sides fix every edge and its orientation, so there is no residual graph symmetry. Multiplying by $e^\delta$ gives $G=\exp(\delta+\sum_I c_I\Delta_I)$, including the unit. Changing the sign in odd codimension gives the incidence exponential.

#### The two sides of one turn

By (5.3) and the Lipschitz first derivatives the stated pushforward expansion holds on both sides with quadratic remainder, locally uniformly in $t$. Top degree and integration give the volume derivative. For $(t_j,u_j)\to(t,1)$, $u_j\ne1$, denote the divided measures by $\nu_j$ and the proposed limit at $t$ by $\nu$. On every compact $L$ in the smooth locus (10.6) gives $\|\nu_j-\nu\|_{\rm TV,L}\to0$. By (10.5) and the class expansion, $\|\nu_j\|_{\rm TV}\to V|\mathcal V_{g,n}(t)|=\|\nu\|_{\rm TV}$, the last equality by integration on the representable universal curve over stack charts. Consequently $\limsup_j\|\nu_j-\nu\|_{\rm TV}\le2|\nu|(L^c)$. Exhaust the smooth locus. The same argument for the targets at $t_j$ gives their total variation continuity, hence compact uniformity by subsequences. In the subturn case the numerical derivative agrees with Anagnostou–Mullane–Norbury (27) in the light chamber: $\theta=2\pi u$ and the dimension increases by one, giving the factor $2\pi/(4\pi^2)$ on differentiation.

#### Dividing out an integral turn

Near a single resonance $t_i=p>0$, the volume vanishes on the hyperplane by (10.5). The quotient by $t_i-p$ is the average of its $i$th partial derivative along the segment from that hyperplane. This derivative is locally Lipschitz. The remaining factor $(t_i-p)/\prod_j\operatorname{sinc}(\pi t_j)$ extends smoothly and never vanishes there. Strict positivity follows by restricting the positive continued density to any compact ball of positive measure in the interior: its integral there gives a strictly positive lower bound for the limiting quotient. Away from resonance use (10.5) directly.

### The numerical volume on the cone-angle axis

#### Which numbers are compared

Chen and Mullane ask in Problem 2.4(1) whether Sauvaget's definition of volume coincides with the Weil–Petersson volume. Use $L_i=2\pi\mathrm i t_i$ with $t_i\ge0$, **not** real boundary lengths. The points are labelled, $V>0$, and integration is on stacks. We take the relative Goldman pullback in the length–twist normalization of the statement. In particular we keep the identity peripheral holonomy and the marking at a positive integral turn, and a nontrivial parabolic class at a cusp. This comparison does not extend the divergent positive Petersson integral at high angles.

The survey names the hyperbolic cone paper of Sauvaget, describes the approximation by simple zeros, and singles out agreement below one turn when at least $n-1$ angles are below half a turn. It does not specify a finite-order multiplier or an equation number. The numerical formula matching this description is (7) of the cone paper: take $(-1)^{g-1+n}$ times the integral of the top limiting Segre class. The scale is that of its (2), and its footnote b uses the complex orientation, allowing a negative sign. The quotient by the old sines in (8) is a different definition. Nor is the numerical question the assertion about arbitrary tests in (5).

Sauvaget writes (7) on $\Delta^{\le2}_{g,n}$ only. We use the incidence closure and the Segre interpretation of his §§3–4. We will also recover the number there from (11)–(13), independently of any finite recursion. Outside this domain we apply the same top-degree prescription to the general class limit. This gives a realization of the proposal on the entire cone-angle axis, not an inference about larger angles from the smaller region by continuity.

#### The intersection and its limit

Let $L_k=\omega_{\log}^k(-\sum m_i x_i)$, $N=kK-\sum m_i$, $r=N+1-g$. For any sequence in (A), $N/k\to V$, so eventually $N\ge2g+1$. On smooth curves duality gives $H^1(L_k)=0$, also after subtracting a subscheme of length two. Thus the rank is $r$ and the system separates length-two subschemes. A general line has exact differential orders $m_i-k$ at the old marks and $N$ further simple zeros: the evaluation conditions exclude higher marked orders, and a moving double zero imposes two conditions with one parameter. This works also with no marks.

For $k\ge2$ the duality line $\omega_\pi\omega_{\log}^{-k}$ has negative degree on each stable component. The same holds after subtracting an effective marked divisor. Thus both the full log direct image and the larger ambient bundle with positive twists used in Sauvaget §3.1 commute with base change; the marked jets give a subbundle inclusion. It induces a closed embedding on projectivizations preserving $\mathcal O(1)$. Both ambient choices therefore give the same reduced incidence closure $\mathsf X_k$ with the same $\xi$. We do not replace that closure by all sections on each singular fiber.

Indeed, close the section of the Grassmannian of rank-$r$ subspaces of the full log bundle. Write $f:Y\to\overline B$ for this proper birational model and $E$ for its tautological subbundle. Then $\mathbb P E\to\mathsf X_k$ has degree one and pulls back the hyperplane line. For **lines**, the pushforward of $\xi^{r-1}$ is $1$ and $\sum_{j=0}^r c_j(E)\xi^{r-j}=0$ with pullbacks understood. The projection formula therefore gives

$$
 \mathsf S_d=p_*(\xi^{r-1+d}\cap[\mathsf X_k])=f_*s_d(E),\qquad s(E)=c(E)^{-1}.
$$

This is the Segre calculation for the cone (equivalently, cut its projective completion by the infinity hyperplane). It needs neither a locally free direct image of $L_k$ over $\overline B$ nor a fiber factorial. The exponent at the top is $r-1+D=N+K-1$.

Since $D-(g-1+n)=2g-2$, the incidence estimate at $d=D$ now gives

$$
 W_k(\boldsymbol m):=\frac{(-1)^D}{k^{2D}}\int_{\mathsf X_k}\xi^{r-1+D}
 =\int_{\overline B}G_D(t)+O\!\left(k^{-1}+\|\boldsymbol m/k-t\|_1\right).
$$

The last equality of (A) follows from (2.2) on the constant test. This includes ceilings, floors and exact rational multiples on their eventual admissible grids. In particular bounded rounding costs $O(1/k)$. The positive rational data with exact multiples already determine the continuous function on the whole domain by density; for $n=0$ take the empty data. A common large-$k$ threshold for bounded rounding exists on compact subsets of $V>0$, not on the whole open simplex. For instance in type $(1,2)$ take $t=(1/(4k),2-1/(2k))$. This is even in the smaller domain, but the ceiling yields $N=-1$ and no lines. Assigning zero would miss the degree-zero unit. Floor sampling in Sauvaget's Lemma 4.1 is distinct from the ceiling imposed by the order bound on p. 3.

#### Two curvature realizations

For positive orders use $E_k=\pi_*L_k|_B$ and write $\alpha_k=k\,dd^c\log\int_C|q|^{2/k}$, $dd^c=\mathrm i\partial\bar\partial/(2\pi)$. With all data at the **same** orders, (10.2) on the top test says

$$
 (-k^2)^{-D}\int_{\mathbb P E_k}^{\rm ord}\alpha_k^{r-1+D}=W_k(\boldsymbol m). \tag{B}
$$

Here the ordinary stratum has the convention of (10.2): for $g=N=1$ and all $m_i=k$ except one $k-1$ it means the holomorphic power line. This exception never arises eventually in (A). For the ordinary finite-area normalization, the squared norm from the canonical cover is $(k\int_C |q|^{2/k})^k$; the constant has no curvature, and passing to the dual reverses both curvature and Chern signs. There is no choice of a root to count. The covering degree for labelling the simple zeros is the same on both sides, as detailed below. By (1.1), (B) tends to $\int_B U_D(t)$ even with positive orders $1\le m_i=o(k)$ at cusps. The incidence estimate allows the return to zero orders **in the limit**.

At $m_i=0$ a general section has leading term $a(dz/z)^k$, $a\ne0$; its area contains a logarithmic divergence with coefficient $2\pi|a|^{2/k}$. The ordinary finite-area assertion requires orders strictly greater than $-k$. Thus (B) cannot be invoked on that full bundle. Instead, for the literal cusp orders one can obtain the number directly from (T) of the flat area comparison. With its admissible cut weights $w_k$, put $I_k=\int_C w_k|q|^{2/k}$. Take $d=D$, $\eta=1$, so $dd^c\eta=0$. At each sufficiently large level the identity specializes to

$$
 \left\langle T^w_{k,D},1\right\rangle
 =(-k^2)^{-D}\int_{\overline P}(kF_0)^{r-1+D}
 =W_k(\boldsymbol m).
$$

Indeed $kF_0$ represents the hyperplane class on the extended projective bundle over a modification; its fundamental cycle maps with degree one to $\mathsf X_k$ as above. The rank and exponent have not changed. The limit on this test in the flat area comparison is $\int_B U_D(t)$, giving the comparison also by cut weights at the original orders. It requires no uniqueness assertion on nonconstant tests and no metric defined by uncut infinite area.

#### Orientation and scale

The Hermitian signature is $(D-a,a-b,b)$ where $a=\sum_i\lfloor t_i\rfloor$ and $b$ counts only **positive** integral turns. Thus the real rank is $2(D-b)$. If $b=0$, the top density has strict sign $(-1)^a$ everywhere; otherwise it vanishes, including at multiple resonances. In particular (10.5) lets us take the absolute value outside the integral. In the units of Chen–Mullane (4),

$$
 \int_B\frac{\omega_t^D}{D!}=(4\pi^2)^D W(t),\qquad
 \int_B\frac{|\omega_t^D|}{D!}=(4\pi^2)^D(-1)^a W(t)=(4\pi^2)^D|W(t)|.
$$

Only off resonance is the latter a nondegenerate symplectic volume. We are not integrating on a quotient by null directions. For $m_i=\max(1,\lceil kt_i\rceil)$ and $b>0$ the finite-order vanishing in the signature result also gives $T_{k,D}=0$, hence $W_k=0$ by (B), for all sufficiently large $k$. Vanishing of the limit alone would not imply this for arbitrary approximations.

In type $(0,4)$, $\int\kappa_1=\int\psi_i=1$ and each split has at most one deficient side. The one-edge capacity integral at $X_e=0$ is half its squared deficit. Therefore

$$
 W(t)=\frac12\left(1-\sum_i t_i^2+\sum_{i<j}(t_i+t_j-1)_+^2\right). \tag{F}
$$

For $(0,0,0,3/2)$ we get $-1/4$, with mass $\pi^2$; for $(1/10,1/10,1/10,3/2)$ we get $-1/10$ even though there are no cusps. For $(0,0,0,1)$ the answer is zero. The distinction between sine and sinc also follows: for $(x,x,x,x)$, $0<x<1/2$, (F) gives $(1-4x^2)/2$, tending to $1/2$. Division by $\sin^4(\pi x)$ as in Sauvaget (8) cannot have a finite limit there. This concerns the inclusion of zero in his (1), not removal of the zeros at positive integral turns.

### Differentiation by saturated cuts

We now derive (C) on the full domain, without any bound of one or two turns. The distinguished leg is $n$. The proof differentiates a finite sum of capacity integrals, not the incidence estimate with its $O(1/k)$ error.

#### Moving facets and their measure

In a fixed stable graph $H$, put $d_A=\sum_{v\in A}d_v$ and let $\partial A$ be the set of edges with exactly one endpoint in $A$. Write $c_e=\sqrt{2x_e}$. The source and sink construction above gives, for every $S\subseteq E(H)$,

$$
 H_S(x)=1\quad\Longleftrightarrow\quad
 d_A+\sum_{e\in\partial A}c_e\ge0\quad\text{for every }A\text{ with }\partial A\subseteq S.
$$

Indeed, to meet all demands the cut separating $A$ on the sink side must accommodate its excess of demand over supply. A crossing edge outside $S$ can be given capacity greater than the total demand. This argument works with real leg data as soon as the total degree is nonnegative. Denote the purely formal graph sum for such data by $G^*$, using the same $\delta$, dimension truncation and (2.1). On bounded parameter sets any bound $c_e$ larger than all possible demands is redundant. The terms with and without that bound cancel. Thus we may difference the alternating sum in a common fixed box, not differentiate separate infinite integrals of $H_S$.

Increasing $t_n$ by $h>0$ decreases by $h$ precisely the $d_A$ with $A$ containing the vertex of $n$. Since $V>0$, the whole-graph inequality stays strict for small $h$. For each $S$, the lost feasible set is a union of slabs, cut out in the originally feasible region by

$$
 0\le d_C+\sum_{e\in\partial C}c_e<h,
 \qquad n\text{ on }C,\quad C\ne V(H),\quad \partial C\subseteq S.
$$

Two different moving cuts have nonproportional normals in $c$-coordinates. Indeed equal supports mean equal edge cuts; the two membership functions then differ modulo two by a constant on the connected graph. The designated side contains $n$ in both cases. Thus intersections of distinct slabs in the box have volume $O(h^2)$, also with our bounded polynomial weights after truncation. An unchanged nontrivial inequality with the same normal can only be the complementary cut. Its slack at equality is $V+2\sum_{\partial C}c_e>0$. All other nontrivial cut equalities are null on the moving facet.

Put $q=|\partial C|$ and $b_e=c_e$ on the cut. Integrate first in any $c_{e_0}$ on the cut: the derivative of the cut sum in this coordinate is one. The slab integral divided by $h$ tends by bounded convergence to the integral over the feasible part of

$$
 \sum_{e\in\partial C}b_e=-d_C,\qquad b_e>0,
 \qquad \text{with weight }\left(\prod_{e\in\partial C}b_e\right)db,
 \qquad db=\prod_{e\in\partial C\setminus\{e_0\}}db_e .
$$

Here $dx_e=c_e\,dc_e$; the other edges retain $dx_e$. There is no Euclidean surface factor $\sqrt q$. The eliminated variable contributes its factor $b_{e_0}$ even for $q=1$, when $db$ has unit mass. A zero capacity contributes nothing: for a single edge at first contact the integral of $c_e\,dc_e$ in the slab is $O(h^2)$. The same calculation on the opposite slab gives the left derivative where applicable. The contribution to the derivative of feasibility is **negative**. No assumption of a generic angle off the walls was made.

#### Factorization along the cut

If $C$ is disconnected, each component inequality must be an equality, a null subset of the facet since the component cuts are nonempty and disjoint. Otherwise the total initial mass in $C$ is exactly minus the total available inflow. Every crossing edge must be saturated inwards and the final mass on $C$ must be zero. For each such edge add $b_e$ to the incident degree on $C$ and subtract it on the other side. The remaining independent problems are internal feasibility on $C$ and on each connected component $W$ of the complement. Conversely their solutions glue by putting the saturated flows on the cut. The adjusted degree of $W$ must satisfy

$$
 d_W-\sum_{e:C\leftrightarrow W} b_e\ge0.
$$

For one component this is $V>0$. For several components, equality imposes another independent affine equation on the cut. Thus in the integral each outer degree can be required to be **strictly** positive. This argument does not delete endpoints in a finite sum.

In inclusion and exclusion every crossing edge must be in $S$, giving $(-1)^q$. All remaining subsets can be summed independently on the connected pieces. The adjusted data are bounded, so the original box can be chosen large enough for the internal alternating sums as well. They then integrate over their full orthants. A piece with no edges contributes the empty capacity integral $1$. Contracting each connected piece to a vertex, assigning it its arithmetic genus including cycles, yields a stable star $\Gamma$: the stability number of a piece is the sum of the old vertex stability numbers. Its center $c$ carries $n$, and its possible twists are precisely $P_\Gamma(t)$ in the statement.

On gluing, log $\kappa_1$ splits into the sum of the vertex log classes, by normalization of the log dualizing line with the two node flags included. The old cotangents restrict to their respective vertices. For a cut edge, $\exp(b_e^2X_e/2)$ supplies $\exp(-b_e^2\psi/2)$ at each new flag. Thus the restriction of $e^\delta$ times the cut exponential gives exactly the vertex exponentials. The leg signs are $-b_e$ at the center and $+b_e$ outside, as required by the adjusted degrees. Only the center uses a formal zero-total class with possibly negative legs.

For the symmetry factor, summing marked cuts on $H$ with weight $1/|\operatorname{Aut}H|$ gives each orbit weight the reciprocal of its stabilizer order. Such a marked graph is a star expanded by connected graphs at its vertices, with the incident flags distinguished. The stabilizer maps onto the subgroup of star automorphisms preserving the isomorphism type of the expansion, with kernel the product of the flag-fixing automorphism groups of the pieces. Summing all ordered expansions for a fixed representative star and dividing by $|\operatorname{Aut}\Gamma|$ therefore gives exactly these orbit weights with the internal factors. This includes permutations of parallel edges, with no further factorial.

Gluing maps compose. Applying the projection formula and differentiating $e^\delta$ gives

$$
\begin{aligned}
 \partial_{t_n}G={}&-t_n\psi_nG\\
 &+\sum_\Gamma\frac{(-1)^{q+1}}{|\operatorname{Aut}\Gamma|}
 \int_{P_\Gamma(t)}\!\left(\prod_e b_e\right)
 \zeta_{\Gamma*}\left(G_c^*(t_c)\boxtimes\mathop{\boxtimes}_{w}G_w(t_w)\right)\,db .
\end{aligned} \tag{C}
$$

The two signs in the boundary coefficient come from inclusion and exclusion and the loss of feasibility. Passing to $s_d=(-1)^dG_d$ costs another $(-1)^q$ on the boundary, since the gluing raises codimension by $q$. Thus the interior term becomes $+t_n\psi_n s$ and **every** boundary term in the signed-class equation has a minus sign.

#### A rational center contributes the unit

Take any real list $u$ of length $m\ge3$ with $\sum_i u_i=m-2$. Set $w_i=1-u_i$, $w(A)=\sum_{i\in A}w_i$, so $\sum_i w_i=2$. Every genus-zero graph is a tree. Since the total degree is zero, all final masses must vanish. The net flow through the edge for the split $A\mid A^c$ is fixed up to the orientation convention by the degree $w(A)-1$ on its side. These flows solve all balances, by removing leaves successively. Feasibility therefore tests exactly the separate bounds on their absolute values. The alternating integral is a product of $(e^{c_AX_e}-1)/X_e$ with $c_A=(w(A)-1)^2/2$, the same for either side.

For each stable unordered split let $\Delta_A$ denote its divisor. As in the rational-tail calculation, compatible splits meet in the unique labelled tree, incompatible splits do not meet, and repeated factors restrict by the normal class $X_e$. Hence

$$
 G^*_{0,m}(u)=\exp\left(\delta(u)+\sum_{A\mid A^c}c_A\Delta_A\right).
$$

In genus zero we use

$$
 \kappa_1=\sum_i\psi_i-\sum_{A\mid A^c}\Delta_A,
 \qquad \psi_i+\psi_j=\sum_{A\mid A^c\text{ separating }i,j}\Delta_A .
$$

Both identities follow from the three-point case by adding one mark. A pulled-back boundary split places the new mark on either side. The remaining new splits are the two-leg tails pairing it with one old mark, exactly the cotangent corrections. For the second identity only the two tails with $i$ or $j$ separate them; for the first the new cotangent is accounted for by $\kappa_1^{\rm new}=F^*\kappa_1+\psi_{\rm new}$. Consequently twice the exponent is

$$
 \sum_i w_i(2-w_i)\psi_i-\sum_{A\mid A^c}w(A)w(A^c)\Delta_A=0,
$$

by summing the pair identity with weights $w_iw_j$ over unordered pairs. This proves $G_c^*=1$ for a rational center, without using a geometric continuation to negative turns.

#### The smaller domain and (11)–(13)

Let $n\ge1$, $t_n\le2$ and $0\le t_i<1/2$ for $i<n$, with $V>0$. A contributing center with old legs $I_c$ has

$$
 d_c=2g_c-2+q+1-t_n+\sum_{i\in I_c\setminus\{n\}}(1-t_i)<0 .
$$

This requires $g_c=0$ and $q\le2$. For $q=1$ stability requires at least one other old leg, so $b=t_n-\sum_{i\in I_c\setminus\{n\}}(1-t_i)<3/2$. For $q=2$ the sum of both positive twists is at most one. At most one is at least $1/2$, except for a null tie at $1/2,1/2$. Thus after relabelling the outer factors are all in the smaller domain almost everywhere, with continuous traces available at a tie.

The central equality, positivity and strict outer inequalities in $P_\Gamma$ are precisely the constraints of Sauvaget (10). There is only **one** equality: a nonempty region has dimension $q-1$, not in general $h^1(\Gamma)$. In particular two distinct outer vertices with one edge each give an interval, even though the star is a tree. This differs from the flat problem with equalities at every vertex. Our measure is the lattice measure on the sum hyperplane: eliminating an edge identifies the integral tangent lattice with $\mathbb Z^{q-1}$. It agrees with the $dy$ in the two-edge formulas and the lattice scaling of the Riemann sums in the cone paper. The outer inequalities can shorten the interval. For example in genus zero at $(.4,.4,.4,.1,.1,1.9)$, with only mark 6 at the center and outer sets $12\mid345$, the sum is $.9$ and the upper bounds are $.2$ and $1.4$; the first edge ranges over $(0,.2)$, not $(0,.9)$.

Now $s_0=1$. If $t_n\le1/2$ every original vertex degree is nonnegative: in particular a rational one-edge tail has at least two other flags from the old marks and their turns sum to less than one in the two-mark case. For an isolated vertex use $V>0$. The zero flow works, all nonempty edge sets cancel and $s=e^{-\delta}$. Finally (C), the sign change and the rational center computation give

$$
 \partial_{t_n}s=t_n\psi_n s-
 \sum_{\Gamma}\frac{1}{|\operatorname{Aut}\Gamma|}
 \int_{P_\Gamma(t)}\!\left(\prod_e b_e\right)
 \zeta_{\Gamma*}\left(1\boxtimes\mathop{\boxtimes}_{w}s_w(t_w)\right)\,db .
$$

These are (11)–(13) with the central unit and the measure just specified. In codimension $d$ the right side uses $d-1$ on the original type and outer codimensions summing to $d-q$. Thus induction on $d$ simultaneously for all types gives uniqueness: integrate in the last variable from the small-angle value, keeping the other coordinates fixed. For continuous functions piecewise $C^1$ on finite polyhedral subdivisions, generic segments break into finitely many smooth intervals, with the endpoint values fixed by continuity. Approximation by these segments gives the remaining segments and traces, including zero angles and $t_n=2$ where $V>0$. Existence follows from the graph formula and its regularity. This recovers (7) on its stated domain because $(-1)^{g-1+n}\int s_D=\int G_D$.

For larger angles the rational-center restriction itself can fail. In type $(2,1)$ at $t_1=5/2$, a separating edge between two elliptic vertices gives $d_c=2-5/2$, $b=1/2$ on the marked side. The mark prevents interchanging the vertices. The term in $\partial_{t_1}s_1$ is $-\zeta_*1/2$ in addition to $t_1\psi_1$. It is nonzero by pairing the effective boundary divisor with an ample power. A rational one-edge center with this mark alone would be unstable. Thus (C), rather than an unrestricted use of the rational-star rule, is needed.

### Supplementary calculation: shortening the differential system

The differential identity just proved is the unshortened one. Two simplifications used after (13) in the cone paper are that the center has at most four flags and that a four-flag center has only small-angle outer factors. Both can affect a top intersection.

Take genus zero and

$$
 t=(.4,.4,.4,.1,.1,u),\qquad 0\le u\le1.9,\qquad z=(u-1.8)_+,
$$

with all decimals exact. Set $e=\exp(-\delta)$. A one-edge center containing 6 and a set $I$ of other legs has twist $u-\sum_{i\in I}(1-t_i)$. To have five or more flags and positive twist requires $I=\{1,2,3\}$. In that case the remaining two legs $4,5$ give the outer degree $.8-b>0$ when $b=u-1.8>0$. For two edges the sum of twists is $u-1-\sum_{i\in I}(1-t_i)$, so at most one other old leg can be central. Thus pairing the derivative of $s-e$ with $\psi_6^2$ leaves exactly the above five-flag term: $u\psi_6^3(s-e)$ integrates to zero since the units cancel, and on the center $\int_{\overline{\mathcal M}_{0,5}}\psi_6^2=1$. Integrating from $u=0$ gives

$$
 \int_{\overline{\mathcal M}_{0,6}}\psi_6^2(s-e)=-\frac{z^2}{2},
$$

contrary to (14). For a four-flag center with legs $1,2,6$, at $u=1.9$ the twist is $.7$, and the exterior pair consisting of leg 3 and the new flag has sum $1.1$.

To quantify the effect without assigning a numerical meaning to inconsistent indices, define a specific shortened rule $\widetilde s$. Keep (11)–(13) with the true domain (10), but retain only three- and four-flag centers. For three flags use the recursively computed $\widetilde s$ outside and for four flags use $e$ outside. This isolates the simplifications behind (14)–(16). In the genus-zero types of at most five marks used here, this rule is exact: there cannot be more than four central flags, and with four all exterior factors have dimension zero. Equivalently the total dimension is the sum of the vertex dimensions plus $q$. The three-flag calls go to smaller types.

Put $F_j=\int_{\overline{\mathcal M}_{0,6}}\psi_6^j(s-\widetilde s)$. The same five-flag term gives $F_2=-z^2/2$. In $F_1'$ that center has dimension two but only one cotangent insertion and a unit, so it contributes nothing directly. A four-flag center with two edges leaves only three-point factors. With one edge, choosing two of the three $.4$ legs gives three centers with $b=u-1.2$ when active. On the exterior four-point space $\int(s-e)=-z^2/2$ by (F), since only the pair $.4+b$ can exceed one. Choosing at least one $.1$ instead gives $b\le.4$ when active, so there is no exterior correction. The integrals of $\psi_6$ on the four-flag centers are one. Finally only a three-flag center can contribute directly to $F_0'$, and its outer factors are computed exactly. We obtain

$$
 F_1'=uF_2+3(u-1.2)z^2/2=z^3,\qquad F_1=z^4/4,\qquad F_0'=uF_1 .
$$

All initial differences vanish. Hence

$$
 F_0(1.9)=\frac14\int_{1.8}^{1.9}u(u-1.8)^4\,du=\frac{113}{120000000}.
$$

This is the difference of the **class integrals** for the stated shortening; the difference of the numbers in (7) has the opposite sign. It is not an evaluation of a formula with unmatched indices or an omitted domain restriction. Independently, integrating a derivative must retain the initial value as in (17): the integral alone in (36) is zero at the starting point, whereas the initial class integral need not vanish. Take $(g,n)=(0,4)$ in Section 5 of the cone paper, with all four old turns and the new turn zero. The initial value on the five-pointed sphere is

$$
 \int_{\overline{\mathcal M}_{0,5}}s_2
 =\frac18\int_{\overline{\mathcal M}_{0,5}}\kappa_1^2
 =\frac18\left(\int_{\overline{\mathcal M}_{0,7}}\psi_6^2\psi_7^2
                 -\int_{\overline{\mathcal M}_{0,6}}\psi_6^3\right)
 =\frac{6-1}{8}=\frac58 .
$$

Indeed, on forgetting point 6 the pullback of $\kappa_1$ is $\kappa_1-\psi_6$; the second pushforward uses the fact that $\psi_7$ restricts to zero on the three-pointed tail carrying 6 and 7. The two descendant integrals are the genus-zero multinomials.

### Supplementary calculations at finite order

We next relate the finite intersections to the recursions. These calculations do not enter the proof of (A) or (C).

#### Small angles on the actual grid

Take a rational pair $t_i=m_i/k$ **itself** in the domain of (12), $k\ge2$. The order bound requires the minus sign in $L_k$ relative to the log line. On a component of genus $h$ with $q_v$ node flags the degree divided by $k$ is

$$
 2h-2+q_v+\sum_{i\mapsto v}(1-t_i).
$$

It is positive: for a one-node rational tail use the two or more old legs with at most one equal to half a turn; for two node flags on a rational component use stability; for a smooth fiber use $V>0$. In the other cases stability and the bounds give the inequality directly. Multiplication by $k$ makes the degree strictly greater than $2h-2+q_v$, the component dualizing degree. Duality and base change therefore give $R^1\pi_* L_k=0$ and an actual section subbundle on the compactification.

Write $\lambda=c_1(\omega_{\log})$. Grothendieck–Riemann–Roch for the universal nodal curve gives $\operatorname{ch}_j(\pi_* L_k)=O(k^{j+1})$: only powers through $j+1$ of $k\lambda-\sum m_i x_i$ can contribute, the Todd factor being independent of these data. In degree one the leading term is

$$
 \frac12\pi_*\left(k\lambda-\sum_i m_i x_i\right)^2=k^2\delta(t),
$$

since the log line restricts trivially at a section, distinct sections are disjoint, and $\pi_*x_i^2=-\psi_i$. Thus $c_1=k^2\delta+O(k)$. In the logarithm of the inverse total Chern class the character of index $j$ has coefficient $(-1)^j(j-1)!$. Since $j+1<2j$ for $j\ge2$, the leading term in $\mathsf S_d$ is $k^{2d}(-\delta)^d/d!$ with error $O(k^{2d-1})$. In particular the sign in the last line of (30) must include $(-1)^d$; a degree-$j$ formula as in (29) needs $\kappa_j,\psi_i^j$, not fixed degree-one indices. Classes at real parameters take values in real cohomology with rational tautological polynomial coefficients.

The component argument does not apply just because the **target** angles are small. At $g=0,n=5,k=5$, rounding $(.49,.49,.1,.1,.1)$ upwards gives $N=6$, but on the $12$ tail the degree $5-3-3=-1$ equals the dualizing degree. This disproves strict comparison there, not necessarily global vanishing of $H^1$. For such roundings it is the admissible-grid estimate that controls the error.

#### Labelling zeros and pushing a cotangent class

Upon forgetting a new mark $y$, let $c$ be stabilization of the family, with base change understood. Then

$$
 \omega_{\log}^{\rm new}(-y)=c^*\omega_{\log}^{\rm old}.
$$

Away from contraction this is immediate. In codimension one on the total curve the exceptional case is the collision of $y$ with an old section: the exceptional divisor in the relative canonical line cancels the correction to the proper transform of the old section. A contracted bridge requires two nodes and adds no such divisor. Normality extends the identity. Taking powers gives an inclusion of the pulled-back old ambient bundle in the new one, a subbundle by base change and fiberwise injectivity on the retained components. On smooth curves a labelled free zero has order one, so the labelled incidence belongs to this projectivized subbundle; the same holds by closure. Iterating gives a proper map $\rho$ from the all-labelled closure to $\mathsf X_k$ preserving $\mathcal O(1)$.

For $N\ge2g+1$ the ordinary open gives generic stack degree $N!$, since we simply label the $N$ distinct further zeros. Consequently $\rho_*(\xi_{\rm lab}^j\cap[\mathsf X_{\rm lab}])=N!\,\xi^j\cap[\mathsf X_k]$; finiteness over every collision is not needed. This is the hyperplane calculation of (23). In contrast, marking **one** simple zero gives degree $N$ and new residual degree $N-1$. The equal hyperplane powers give the single-mark identity of the incidence estimate,

$$
 F_*\mathsf S_d^+(\boldsymbol m,k+1;k)=N\mathsf S_{d-1}(\boldsymbol m;k)
 \qquad (N\ge\max(0,2g-1)+1,\ 1\le d\le D+1),
$$

where the final order is $k+1$ and $F$ forgets that mark. Neither computation disposes of cotangent corrections.

In fact the new $\psi_n$ on the labelled space is the pullback of the old one plus the collision divisors where $n$ and a nonempty subset of the free labels lie on a contracted tail. This follows by iterating the one-point cotangent pullback formula. Thus the old term pushes to $N!\,p^*\psi_n$ **in addition** to the collisions. Over the smooth base at a generic single collision the residual section has a simple root at $x_n$. Its location relative to $x_n$ is a transverse parameter for the next-order divisor $\mathsf X'_k$ by simple vanishing and surjectivity of evaluation. Each specified colliding label leaves $(N-1)!$ choices; a multiple collision at this point requires at least two residual jet conditions for large $N$.

For a complete example take $g=0,n=4,k=10$, all $m_i=1$, so $N=16$. Both the original and next-order systems are bundles by the component test. Over a boundary point the original component degrees are $8,8$. A divisor in the incidence over that point would have to be the entire projective fiber. But a labelled zero stabilizing to $x_n$ forces the old residual evaluation there to be zero: evaluation at the image of the labelled mark is a closed vanishing condition, and the old residual bundle extends here. A general line on the two components is nonzero at the old marks and node, by generation on each component with matching nodal value. Hence there is no additional divisorial image there. The generic singleton collisions account for the entire correction and

$$
 \rho_*\psi_n^{\rm lab}=16!\left(p^*\psi_n+[\mathsf X'_k]\right)
$$

on fundamental cycles. Pairing with $\xi^{16}$ detects $16!$ from the first term alone. Thus (24) does not give the omission of the pullback in (26) or a unit coefficient for a specified singleton before counting labellings in (25). In a pushforward as in (22)–(28), the singleton contribution multiplied by $m_n$ would subtract from $m_n+1$ on the opposite side, leaving the old cotangent in place.

#### A forward difference

The leading coefficient at $x_n$ is a section on $\mathsf X_k$ of

$$
 \mathcal O(1)\otimes p^*(x_n^*\omega_\pi)^{m_n} .
$$

The earlier jets vanish by closure; the log residue trivializes the log line there, and the $m_n$th coefficient brings the indicated cotangent power. Suppose the next rank drops from $r\ge2$ to $r-1$ and evaluation cuts the next incidence with multiplicity one over the smooth base. Write $Z$ for the remaining divisor cycle. Its sum with the next incidence represents $\xi+m_n p^*\psi_n$. Multiply by $\xi^{r-2+d}$ with the **old** rank $r$ and push forward. Then

$$
 \mathsf S'_d-\mathsf S_d=m_n\psi_n\mathsf S_{d-1}
 -p_*(\xi^{r-2+d}\cap Z),\qquad \mathsf S_{-1}=0. \tag{D}
$$

An exponent $r+d-1$ in this step would use the **new** rank. For a rational star with $q$ edges and $h$ outer vertices let $N_w$ be the adjusted outer residual degrees. If the outer systems have the expected ranks, then $\sum N_w=N$ and $g=\sum g_w+q-h$ give

$$
 R=\sum_w(N_w+1-g_w)=r+q-1,\qquad r-2+d=R-1+d-q .
$$

For full outer cones take the product of their Grassmannian models, then the **one common projectivization** of the direct sum. Over the ordinary base this gives the full projectivized sum, and it maps birationally onto its closure. Multiplying inverse Chern classes gives exactly the convolution of outer Segre indices totalling $d-q$ in (32), with the central unit. Replacing the closure of a non-power locus by the full cone requires density. An ordinary member with a free simple zero cannot be a $k$th power for $k\ge2$; this reasoning need not apply in every low rank.

If the stars of (21) accounted for the whole $Z$, each tuple would thus enter the forward difference with a **minus** sign and weight $k^q\prod b_e/|\operatorname{Aut}\Gamma|$. Telescoping must start with the last turn zero, keeping the other turns unchanged, and use the lower class at the current last turn $\ell/k$ at step $\ell$. The plus sign and missing weights of (33) do not give this difference. After division by $k^{2d}$ the power per boundary tuple would be $k^{q+2(d-q)-2d}=k^{-q}$, matching $q-1$ free twist variables and one varying angle. This explains the lattice scale but does not establish a finite divisor formula. In particular the argument that the completed list has no integral entries except possibly a last turn of one in Lemma 3.1 does not cover zero turns. The next calculation uses only positive turns.

### Supplementary calculation: the five-point lattice endpoint

Take

$$
 g=0,\qquad n=5,\qquad k=10,\qquad \boldsymbol m=(4,4,1,1,15),\qquad N=5,\quad r=6,\quad d=D=2 .
$$

These data have $t_n<2$, all other turns strictly below $1/2$, and $k>4(g+1)$. The incidence has dimension $2+5=7$; over smooth curves evaluation is surjective and the next rank is five. We compute the boundary quantity **before** its subtraction in (D):

$$
 B_Z=\int_{\mathsf X_k}\xi^6\cap Z.
$$

We will get $-274$ from the incidence and $-280$ from the sum in (31) with the lattice specified before (21), namely the integral twists in the **strict** region (10). This requires computing the components over boundary curves as well as those over points: $\xi$ is a hyperplane over a point but the integrated contributions over curves need not be positive.

#### One-node multiplicities and a four-point formula

At a general one-node curve write $C$ for the component carrying the mark whose order is to increase. In the five-point example the opposite degree is positive. If $\deg_C L_k\ge0$, the nonnegative degrees give generation at mark 5 and no vertical divisor over this boundary curve. If $\deg_C L_k=-c<0$, work over the transverse smoothing trait with parameter $\tau$. Twisting by $-cC$ changes the degrees from $(-c,N+c)$ to $(0,N)$: $C$ has degree $-1$ on itself and $1$ on the opposite component in this family. The twisted sections form a rank-$(N+1)$ bundle by vanishing of $H^1$. Its inclusion into the old ambient log bundle is fiberwise injective, also at $\tau=0$: the degree-zero section on $C$ is determined by the opposite nodal value. Its projectivization is closed and agrees with the incidence on the generic fiber, hence gives the closure.

At mark 5 the leading coefficient has a factor $\tau^c$ times a generically nonzero evaluation on the twisted bundle. Thus the vertical multiplicity is precisely $c$. The special image is zero on $C$ and has vanishing order at least $c$ in the opposite nodal log frame. Conversely any such opposite section determines the twisted section, so this is the one-edge cone with $kb=c$. Its hyperplane line is the exterior hyperplane line, since the image is given by extension by zero of the opposite differential in the log bundle. Taking the closure gives the full cycle dominating the boundary curve: gluing the center and the opposite incidence is proper, generically one-to-one here and preserves that line also over degenerations. The opposite residual degree is $N=5$, with a general simple zero, so the non-power locus is dense. This computes all boundary-curve contributions with exactly the one-edge coefficients of (21).

For clarity we compute the needed four-point intersections independently. In genus zero with four marks and final $N\ge1$ one has

$$
 \int_{\overline{\mathcal M}_{0,4}}\mathsf S_1
 =-\binom{k}{2}+\sum_i\binom{m_i}{2}
 -\sum_{i<j}\binom{(m_i+m_j-k)_+}{2}. \tag{R}
$$

At all orders zero, the degree-one character of the full log bundle integrates to $\binom{k}{2}$ by Grothendieck–Riemann–Roch. Indeed the log square integrates to $1$ and the product of log and relative canonical classes has the same integral, since the log class restricts trivially to the sections. They have coefficients $k^2/2$ and $-k/2$; the constant Todd term is zero since $R\pi_*\mathcal O=\mathcal O$ in genus zero. The first Segre class is the negative of the first character. Increase one order at a time. In (D) the old order contributes its value since $\int\psi_i=1$. At a split, if the side carrying this mark is deficient, subtract its old deficit by the one-node argument. If the opposite side is deficient, twisting it down instead leaves the evaluation at the current mark generically nonzero. The four-point base has no deeper boundary. Each pair's combined order increases in unit steps, so the deficits subtracted are $1,\ldots,(m_i+m_j-k)_+-1$ when nonempty. Summing proves (R).

For our five marks the only deficient sides carrying mark 5 are $15,25,35,45,125$. The first two have deficit $9$ and the exterior four-point orders $(4,1,1,9)$; the next two have deficit $6$ and exterior orders $(4,4,1,6)$. Formula (R) gives, respectively,

$$
 -45+6+36-3=-6,\qquad -45+6+6+15=-18 .
$$

The $125$ side has deficit $3$ and a one-dimensional central moduli factor. Its exterior orders are $(1,1,3)$, and $\xi^6$ comes from the exterior projective space of dimension five, so the contribution vanishes. The common one-edge total is therefore

$$
 2\cdot9(-6)+2\cdot6(-18)=-324 .
$$

#### Two nodes with mark 5 on an end

The remaining possible images of vertical divisors are points. Over the one-node open boundary the same transverse constructions work locally all along it, giving only five-dimensional fibers. At a two-node curve the labelled tree is a chain. If mark 5 is on an end $A$ of $A-C-B'$, the degrees are $-c,d_C,d_{B'}$ with $c>0$ and $d_{B'}>0$. In the two-parameter smoothing family twist down the $A$ side of the first node $c$ times to obtain $(0,5-d_{B'},d_{B'})$. If $d_{B'}>5$, twist down the $A+C$ side of the second node $d_{B'}-5$ times to obtain $(0,0,5)$. Each side here is the closure in the total curve of the corresponding side over a one-node divisor, Cartier in the local smoothing chart. Its twist transfers degree only across that node.

The new multidegrees on all nearby fibers are nonnegative, since smoothing adds the degrees of the merged components. Sections form a rank-six bundle. On every fiber the map to the ambient system is injective: any lost degree-zero chain is determined by the nodal value on the retained part. This again gives the closure as a projective bundle locally. Its fiber $\mathbb P^5$ cannot support a six-dimensional divisor component.

#### Two nodes with mark 5 in the middle

There are three pairings of the remaining four labels into tails. The middle degree is $-5$ and the two tail degrees $d_1,d_2$ are $(2,8)$ for $12\mid5\mid34$ and $(5,5)$ for the other two pairings. In each case $d_1+d_2=10$. We prove that all six-dimensional components over the point are the projective spaces of tail sections with nodal log vanishing at least $u,v$, where

$$
 u,v\in\mathbb Z_{>0},\qquad u+v=5,\qquad u\le d_1,\quad v\le d_2,
$$

and that each has evaluation multiplicity $uv$.

Place mark 5 at $z=1$, the first pair at $0,\lambda$ and the second at $\infty,1/\mu$. Blow up the two collisions in the trivial projective line family. The parameters $\lambda,\mu$ are independent smoothing coordinates: on forgetting one colliding mark from the opposite pair the corresponding four-point cross ratio is $\lambda$ or $\mu$, up to choice of ordering, and the two exceptional nodes have the usual simple smoothings. Each component at the intersection is three-pointed, so there are no additional parameters. For the blowdown $f$ and exceptional divisors $E_1,E_2$, the residual bundle is, up to a base line,

$$
 f^*\mathcal O(5)\otimes\mathcal O(-d_1 E_1-d_2 E_2).
$$

Indeed the blowdown degree and the exceptional degrees determine these coefficients (the quotient has degree zero on each component and is pulled back by base change). Trivialize base lines locally. Over $\lambda\mu\ne0$ write the polynomial as $\sum_{j=0}^5 c_j z^j$. In the exceptional coordinates $z/\lambda$ and $1/(\mu z)$ the coefficients of powers $j$ and $5-j$, respectively, are

$$
 l_j=c_j\lambda^{j-d_1},\qquad r_j=c_j\mu^{5-j-d_2} .
$$

These are regular functions on the incidence cone, not merely formal limits with possible poles. In each indicated tail chart take six distinct fixed finite coordinates away from special points. Evaluation in the corresponding frames is regular there, and a constant invertible Vandermonde matrix recovers the coefficients. Marked jet vanishing persists on the closure, so these are sections of the residual line. The interpolation identity at any further finite general coordinate persists by closure. In particular even a tail of degree eight has a limiting polynomial of degree at most five in this chart.

The middle section is zero because its degree is negative; the two tails must vanish at their nodes. On the reduced closure we also have, by the formulas on the dense open,

$$
 l_j r_i=(\lambda\mu)^{j-i}l_i r_j\quad (j>i).
$$

Thus over $\lambda=\mu=0$, if both tails survive, the greatest nonzero left index is at most the least nonzero right index. With only one surviving tail the projective dimension is at most five. With strict index separation there are at most six free coefficients before projectivizing, again giving dimension at most five. There are only finitely many index choices. Therefore a six-dimensional component must generically have a common index $a$, $0\le a\le5$, with $l_a r_a\ne0$. The two polynomial degrees are $a,5-a$ and hence the nodal orders are

$$
 u=d_1-a,\qquad v=d_2-5+a .
$$

Both are positive, sum to five and satisfy the asserted upper bounds. This excludes missing components outside the following charts.

Conversely fix one such tuple. Near the locus where $l_a,r_a$ are units, the chart, modulo simultaneous scaling of the coefficients, is

$$
 (l_0,\ldots,l_a,r_a,\ldots,r_5,\lambda,\mu),
 \qquad \lambda^u l_a=\mu^v r_a . \tag{E}
$$

To see sufficiency put $c_j=\lambda^{d_1-j}l_j$ for $j\le a$ and $c_j=\mu^{d_2-5+j}r_j$ for $j\ge a$. The two prescriptions agree at $a$. For $j<a$ we have $r_j=(\lambda\mu)^{a-j}(r_a/l_a)l_j$, and for $j>a$ we have $l_j=(\lambda\mu)^{j-a}(l_a/r_a)r_j$. Thus all coefficients are regular. More explicitly each monomial $c_j z^j$ belongs to $(z,\lambda)^{d_1}$ and in the infinity frame $c_j(1/z)^{5-j}$ belongs to $(1/z,\mu)^{d_2}$, by the two expressions for $c_j$ using the recovered coefficients. They give a section on the blown-up family, hence a map into the ambient cone. After setting $l_a=1$, the binomial in (E) is primitive linear in the unit ratio variable $r_a$, with coprime coefficients $\lambda^u,\mu^v$. Its algebraic chart is irreducible with $\lambda\mu\ne0$ dense. Thus this map lands in the closure; the inverse is coefficient recovery, since the two compositions agree with the identities on the dense open of the reduced charts.

Over the origin the chart describes an open part of the projectivization of the two independent tail systems. Its vector dimension is $(d_1-u+1)+(d_2-v+1)=7$. The closures are distinct linear $\mathbb P^6$'s in the ambient fiber, each of hyperplane degree one. At the general point of each, the leading coefficient at mark 5 is, up to a unit, $\sum_j c_j$. The $a$th term is $\lambda^u l_a=\mu^v r_a$ and every other term has that factor times at least one more $\lambda$ or $\mu$. Consequently evaluation is $\lambda^u$ times a unit there. Modulo evaluation and (E), the two transverse variables have ideal $(\lambda^u,\mu^v)$ over the function field of the component. The monomials $\lambda^i\mu^j$ for $0\le i<u$, $0\le j<v$ give length $uv$. This establishes both smoothability and the full multiplicity, without any assumption on a single branch of a binomial curve.

#### Strict and actual sums

A two-edge rational star in this type has mark 5 alone in the middle and one pair at each end. The strict region (10) requires $u<d_1$, $v<d_2$. Each allowed tuple in (31) contributes $10^2(u/10)(v/10)=uv$: the exterior systems on three-pointed curves have positive residual degree and ordinary non-power members, with one common projectivization. The labels forbid a tail exchange. The comparison is

$$
\begin{array}{c|c|c|r|r}
 \text{tails}&(d_1,d_2)&\text{strict }u\ (v=5-u)&\text{strict sum}&\text{incidence sum}\\ \hline
 12,34 &(2,8)&1&4&10\\
 13,24 &(5,5)&1,2,3,4&20&20\\
 14,23 &(5,5)&1,2,3,4&20&20
\end{array}
$$

The extra tuple is $a=0$, $(u,v)=(2,3)$ for $12\mid5\mid34$. Its first tail has residual degree zero, **not** a zero vector space: the rank is one. The three log orders $4,4,2$ are not all multiples of ten, so this is not a tenth power of a one-form. The second tail has all five free zeros. Thus the boundary term is exactly

$$
 B_Z=-324+50=-274,\qquad B_{\rm strict}=-324+44=-280.
$$

This distinguishes both the divisor claim (21) and its push (31) with the specified strict lattice from the incidence calculation. It does not assert that changing strict to weak inequalities repairs every finite case. The missing endpoint has measure zero in (C).

#### Zero and one at fixed order

For an independent cusp comparison, take four marks, even $k\ge8$, and start at $(0,0,0,3k/2)$. Raise the three zero orders to one successively. At each step only the split pairing the current mark with the last one is deficient on the current side, by $k/2$. The smooth evaluation term has coefficient zero. By (R), after $j$ changes,

$$
 \int\mathsf S_1=\frac{k^2}{4}+\frac{k}{2}-\frac{jk}{2} .
$$

The signed normalized numbers are initially $-1/4-1/(2k)$ and finally $-1/4+1/k$. They differ by $3/(2k)$ although both limits are $-1/4$.

### Supplementary calculation: the multiplier for labelled flat volumes

#### The period convention

The phrase “limit of Masur–Veech volumes” needs a measure, labelling and a multiplier. Here we give the conversion in the convention of (2), (8), (9) and (13) of Sauvaget's **flat** paper, not a multiplier specified by Chen and Mullane. Work at $k\ge2$ with positive orders, every $m_i/k$ nonintegral and $N\ge2g+1$. Label all $N$ free zeros and set

$$
 A=(\boldsymbol m/k,\underbrace{1+1/k,\ldots,1+1/k}_{N}),\qquad
 M=K+N,\qquad \ell=M-1=r-1+D .
$$

The sum of these flat turns is exactly $M=2g-2+n+N$, unlike the strict inequality for the original hyperbolic data. Write $\operatorname{Vol}_{\rm flat}(A,k)$ for the labelled flat cone mass up to area one, projected to the ordinary projectivized stratum, with the period volume element normalized as in the flat paper's (9). In this convention the area Hermitian matrix $H$ on $M$ period variables has determinant relative to the chosen element

$$
 \det H=\frac{\pi^M}{M!}q(A),\qquad
 q(A)=\frac{(-1)^{g-1+n+N}M!}{4(2\pi)^M}
 \prod_{j=1}^{n+N}2\sin(\pi A_j).
$$

This specification matters: the determinant in arbitrary coordinates cannot be used with an independently chosen Lebesgue measure.

To check the direction of the factor, use a volume-normalized chart and set $h=H((1,z),(1,z))>0$. In cone coordinates $\rho e^{\mathrm i\varphi}(1,z)$, integrating out scale and phase gives density

$$
 2\pi\int_0^{h^{-1/2}}\rho^{2M-1}\,d\rho=\frac{\pi}{M}h^{-M}
$$

against the coordinate volume in $z$. In the basis consisting of $(1,z)$ and the $\ell$ coordinate tangent vectors, the Gram matrix has first entry $h$, off-diagonal blocks the first derivatives of $h$, and lower block its complex Hessian. The basis change has determinant one. Its Schur complement is $h$ times the complex Hessian of $\log h$. Thus $\det(\partial_j\partial_{\bar l}\log h)=\det H/h^M$. With $dd^c=\mathrm i\partial\bar\partial/(2\pi)$ the density of $(dd^c\log h)^\ell$ is $\ell!\det H\,h^{-M}/\pi^\ell$. The ratio **curvature power over cone mass** is $M!\det H/\pi^M=q(A)$. This agrees with Lemma 1.1, (9), (13) and the use in §1.6, not the reversed direction printed in (10).

The dual area curvature for the $k$-differential is $k\,dd^c\log h$, since the norm squared uses the $k$th power of area. Integrate the chart identity with stack multiplicities. By (B) and the degree-$N!$ calculation for labelling, the result in the flat paper's (13) convention is

$$
 q(A)\operatorname{Vol}_{\rm flat}(A,k)
 =\int_{\mathsf X_{\rm lab}}(\xi_{\rm lab}/k)^\ell
 =\frac{N!}{k^\ell}\int_{\mathsf X_k}\xi^\ell .
$$

This derivation uses the period normalization as a convention and finite-area comparison for the intersection. It does not equate differently normalized flat measures.

#### The signed factor and its range

Solving for the finite number in (A) gives

$$
\begin{aligned}
 W_k(\boldsymbol m)&=C_k\operatorname{Vol}_{\rm flat}(A,k),\\
 C_k&=\frac{(-1)^D k^{\ell-2D}q(A)}{N!}\\
 &=\frac{(N+K)!}{N!\,2^{2g}\pi^K k^{4g-3+n}}
 \left(\frac{k\sin(\pi/k)}{\pi}\right)^N
 \prod_{i=1}^n\sin(\pi m_i/k).
\end{aligned}
$$

Indeed $\ell-2D=N-(4g-3+n)$ and $2^{n+N}/(4\cdot2^M)=2^{-2g}$. Each free sine is $-\sin(\pi/k)$, cancelling the parity from one added label; the remaining parity is even since $D\equiv g-1+n\pmod2$. For unlabelled free zeros, divide the flat mass by $N!$ and multiply $C_k$ by $N!$. There is no extra root count or $D!$ here. The old sines **multiply**; this is not division by them as in the cone paper's (8).

For positive nonintegral limiting turns, $N/k\to V$, the factorial quotient is asymptotic to $N^K$ and the parenthesis raised to $N$ tends to one since its logarithm before exponentiation is $O(k^{-2})$. Hence

$$
 \lim_{k\to\infty}\frac{C_k}{k^{1-2g}}
 =\frac{V^K}{2^{2g}\pi^K}\prod_i\sin(\pi t_i)\ne0 .
$$

For $(.1,.1,.1,1.5)$ in genus zero and $10\mid k$, use exact turns. The multiplier is negative with magnitude of order $k$ and the signed numbers tend to $-1/10$. Thus the raw labelled positive masses tend to zero, not to the positive Weil–Petersson mass. For a positive order tending to zero in turns the corresponding factor instead behaves as $\pi m_i/k$ and cannot be discarded. A zero log order has no ordinary finite-area interpretation of this kind. At a positive integral turn on the grid the top intersection cannot determine a flat mass by division by a zero determinant. At these parameters (A) and the rank statement, not such division, answer the numerical question.

#### Which flat formulas are involved

The older references to Conjecture 1.6 in the survey and Theorem 2.7 in the cone paper match **v3** of the flat paper. The counterparts in **v4** are Conjecture 1.11 and Theorem 2.6. They play different roles from the period convention.

* The conjecture concerns integer coordinates on the flat locus. With $n'$ total flat marks and $m$ integer entries, the printed (20) combines $\xi^{2g-3+n'-m}$ with $n'-m$ cotangent factors, in general not of total degree $2g-3+n'$. We use neither this conjecture for integral turns nor any fixed-marking asymptotic for the growing number $n+N$ of marks.
* The divisor relation, (30) in v3 and (29) in v4, is a sum over irreducible components for two-level graphs with the completed list of labels. It specifies $m_D=k^{|E|}\prod_e b_e$ under the stated conditions $(\star)$ or $(\star\star)$. For comparison, complete the missing five-point tuple above by placing all five labelled simple zeros on the second tail. This gives the positive decorated star with a single non-abelian lower vertex, no abelian vertices and nonintegral edge twists $.2,.3$ of condition $(\star)$. The coefficient $10^2(.2)(.3)=6$ agrees with the local length. Forgetting those labels still requires accounting for the endpoint and the cotangent class; the labelled relation does not by itself give (21) or (31) of the cone paper.

**References**

- [Question + Comparison] [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — pp. 1–5, (1)–(2), the general-volume problem on p. 2, §1.2, (5), Claim 1.3, (6) and Theorem 1.4: order bounds, proposed convergence and smaller domain (not a uniformity input). Include the degree-zero unit in the exponential identity. For the number and orientation see (7) and footnote b, p. 4; for the alternative sine quotient see §1.3, (8), Theorem 1.5 and pp. 4–5, 17. Compare pp. 7–10, (10)–(17), Theorem 2.4 and the shortening; §§3.1–3.3, pp. 10–14, Lemma 3.1, Proposition 3.2, (21)–(28); §4, pp. 15–17, Lemma 4.1 and (29)–(33); (36), p. 18. The finite recursion is not used to infer the limit.
- [Question] [Chen and Mullane, A tale of two volumes of moduli spaces: Weil–Petersson and Masur–Veech](https://arxiv.org/abs/2603.07318v1) — §§2.1–2.2, pp. 2–4, (1), (3), (4): labelled lengths, positive area and volume units. Problem 2.3 on p. 9: extension of volume polynomials and walls to a larger parameter domain. §2.8, pp. 10–11, Problem 2.4(1) on p. 11: “Verify that Sauvaget’s definition of the volume coincides with the Weil–Petersson volume of these moduli spaces.” See also §4, p. 28, on orders strictly above $-k$, simple zeros, the proposal in Sau24a and the conjecture in Sau24b. Not the compactification question 2.4(2) or the flat-volume problem in §3.6.4.
- [Comparison] [Costantini, Möller and Zachhuber, The area is a good enough metric](https://arxiv.org/abs/1910.14151v3) — p. 4, before (1) and Theorem 1.4: strict order bound $>-k$, canonical-cover norm and powers for the tautological line on the multiscale space. Not an area metric at a log order of zero.
- [Comparison] [Sauvaget, Volumes of moduli spaces of flat surfaces](https://arxiv.org/abs/2004.03198v3) — pp. 8, 10, (9)–(10), Proposition 1.3 (13): direction of the volume conversion. Conjecture 1.6 (20), p. 14, and Theorem 2.7 (30), p. 18, match the older citations to Sau24b in the survey and Sau20 in the cone paper, respectively.
- [Comparison] [Sauvaget, Volumes of moduli spaces of flat surfaces](https://arxiv.org/abs/2004.03198v4) — (2), p. 2; pp. 8–10, (8), Lemma 1.1, (9)–(10), Proposition 1.3 (13), and §1.6, p. 12: period normalization and nonintegral labelled volume convention. For the flat equalities at vertices see §§1.5–1.5.1, pp. 10–11. For the renumbered integral-coordinate conjecture and labelled divisor comparison see Conjecture 1.11 (20), p. 15, and §§2.2–2.4, pp. 18–20, especially condition $(\star)$ and Theorem 2.6 (29).
- [Result] [Liu and Xu](https://arxiv.org/abs/2610.33752v1) — (2.4)–(2.7), pp. 4–5: the Witten–Kontsevich descendant recursion in top degree, with the normalization of the one-branch-point formula.
- [Comparison] [Anagnostou and Norbury, Volumes of moduli spaces of hyperbolic surfaces with cone points](https://arxiv.org/abs/2212.13701v4) — Corollary 1.2, p. 5, is the volume formula when each angle and each pair sum is below one turn.
- [Comparison] [Anagnostou, Mullane and Norbury, Weil–Petersson volumes, stability conditions and wall-crossing](https://arxiv.org/abs/2310.13281v1) — Theorem 2 and (27), p. 25: the weighted-curve wall crossing and the light-chamber volume derivative below one turn.
- [Comparison] [Jiang and Liu, Recursion formula for the volumes of moduli spaces of compact hyperbolic surfaces with cone points](https://arxiv.org/abs/2603.11785v1) — Theorem 1.1, p. 2: a different recursion with geodesic boundaries and cone angles at most half a turn.
