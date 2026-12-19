# Proof of a rational wall rule for graph capacities `R-VBJOZC9Q`

<!-- navigation -->
[Statement](../README.md) `R-VBJOZC9Q` · [T-HH6IWLFU](../../../theory/stable-graph-volumes.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Reverse negative flows and cancel directed cycles. In a topological ordering, the flow across any initial cut is at most $\sum_v(d_v)_+$. Every remaining edge crosses such a cut. Thus adding a constraint with $\sqrt{2x_e}$ above this bound changes nothing, and the terms of (2.1) cancel in pairs. This proves bounded support. A loop can always carry zero, so also gives cancellation.

**From capacities to rooted forests.** Put $y_e=\sqrt{2x_e}\ge0$. We may assume the graph is loopless, since a loop gives both cancellation and the empty broken circuit. Parallel pairs count as cycles of length two. Number the vertices from one and the edges from zero. Give edge $e$ cost $c_e=2^e$ and vertex $v$ cost $Mv$, where $M=2^{|E|}$. Write $r_e=\epsilon_u-\epsilon_v$ for an edge oriented from $u$ to $v$.

Use the following forests $F$ on the full vertex set. No omitted edge may have its endpoints joined by a path of smaller edges in $F$ (the no-broken-circuit condition with the largest edge deleted). Root each component at its least vertex. Orient the forest edges arbitrarily. Set $z_v=Mv$ at each root and solve $z\cdot r_e=c_e$ on the forest. Orient all remaining edges from higher to lower $z$. Let $U$ be the square matrix of the oriented forest columns and the unit vectors of the roots. For each fixed $d$ with $V>0$ and for Lebesgue-almost every $y\in\mathbb R_{\ge0}^E$,

$$
\sum_S(-1)^{|S|}H_S(y^2/2)=
\sum_{F,\,\text{orientations of }F}(-1)^{|E|-|F|}
\mathbf1_{U^{-1}(d-\sum_e y_e r_e)>0}. \tag{3.1}
$$

To prove this, for each feasible $S$ minimize

$$
 \sum_e c_e|b_e|+M\sum_v v h_v,\qquad
 h=d+D_\Gamma b\ge0,\quad |b_e|\le y_e\quad(e\in S).
$$

The minimum exists by coercivity and is unique. Indeed at the midpoint of two distinct optima the varying nonzero edge variables, oriented by their signs, and positive $h_v$ would give dependent free columns. A sign reversal is impossible by strict improvement at the midpoint. Regard $\epsilon_v$ as an edge to ground. A dependence contains a cycle, on which one may perturb both ways. The signed cost around a cycle is nonzero: the largest ordinary edge cost dominates all smaller ones, and a cycle through ground contributes a nonzero multiple of $M$ in addition. Thus one perturbation improves the cost. The same argument shows that all free nonzero columns at an optimum are independent.

Write $q_e=|b_e|$ and orient nonzero flows by their signs. Toggle membership in $S$ of the first edge in the entire edge order with $q_e<y_e$, if any. Adding the bound preserves the optimum; after removing it, any improvement would already improve the old solution along a short segment. Uniqueness thus makes this a sign-reversing involution.

For a survivor with $y>0$, all flows are nonzero and $q_e=y_e$ on $S$. Put $F=E\setminus S$. In

$$
d-\sum_e y_e r_e=\sum_{e\in F:q_e>y_e}(q_e-y_e)r_e+\sum_{h_v>0}h_v\epsilon_v
$$

the displayed columns are a subset of the independent free columns. If they do not span, a component $L$ of their augmented graph disjoint from ground gives $\sum_{v\in L}d_v=\sum_{e\in\partial L}(\mathbf1_L^T r_e)y_e$. The full vertex set is excluded by $V>0$; every proper such cut is nonempty by connectivity. These are finitely many proper hyperplanes in $y$. Elsewhere the displayed columns form a basis, leaving no room for any further free column, so $q_e>y_e$ throughout $F$. The basis is a tree with ground, hence a forest with one root per component; leaf elimination gives $|\det U|=1$.

The potentials $z$ match the basic costs. Increasing a zero $h_v$, or decreasing a saturated edge, while rebalancing through $U$, requires respectively $z_v\le Mv$ and $z\cdot r_e\ge c_e$ on $S$. Conversely these inequalities certify optimality: subtract $z\cdot d$ from the cost and minimize each term separately. The first inequalities force precisely the least vertex as root, since every path costs less than $M$. Across different components the potential gap exceeds $c_e$, since the two root paths together cost at most $M-1-c_e$. Within one component the gap exceeds $c_e$ exactly when the forest path contains a larger edge, by dominance of the largest power of two. This gives exactly the listed forests and the forced orientations, all acyclic. After subtracting $y_e$ from each oriented magnitude, the remaining positive variables are the free excesses and the root masses, giving (3.1).

For every $V\ge0$ and $y\ge0$, take the right side of (3.1) at $d+\epsilon\mathbf1$ and let $\epsilon\downarrow0$. Indeed, deleting a tree edge leaves a side $L$ away from ground; the corresponding inverse row is $+\mathbf1_L^T$ if the tail is in $L$ and $-\mathbf1_L^T$ otherwise. Thus a zero coordinate passes exactly for a positive row. For all sufficiently small fixed $\epsilon>0$ none of the finitely many tests vanishes at $y$. Approach $y$ from above through positive vectors where (3.1) holds for this perturbed degree. The right side is locally constant. Each feasibility indicator passes first to this limit and then to the limit in $\epsilon$, by monotonicity and closedness (use the uniform cut bound on witnesses).

For example take one edge, $y=b>0$, and degrees $(-b,b+s)$, $s>0$. Both capacity tests hold, so the alternating sum vanishes. Strict inequalities alone lose the negative empty-forest term at zero root mass. With the degrees reversed, accepting every zero instead adds a spurious positive term at zero excess.

**Computing the moments.** Work first at $V>0$. For a spanning list $A$ in an open half-space, let $T_A$ be the density of Lebesgue measure on the nonnegative orthant pushed forward by $u\mapsto Au$. For each oriented forest above take

$$
A=(U,\ (r_e\text{ repeated }2\alpha_e+2\text{ times})_{e\in E}).
$$

The potential $z$ is positive and pairs positively with every column. Every basis again has determinant $\pm1$. We obtain

$$
[X^\alpha]K_\Gamma=
\left(\prod_e\frac{(2\alpha_e+1)!}{2^{\alpha_e}\alpha_e!}\right)
\sum_{F,\,\text{orientations of }F}(-1)^{|E|-|F|}T_A(d). \tag{3.2}
$$

Indeed $x_e^{\alpha_e}\,\mathrm dx_e/\alpha_e!=y_e^{2\alpha_e+1}\,\mathrm dy_e/(2^{\alpha_e}\alpha_e!)$. The sum of the repeated coordinates has density $y_e^{2\alpha_e+1}/(2\alpha_e+1)!$, and the $U$ coordinates give the simplicial indicator. Cone boundaries have zero measure in $y$: the $r_e$ span the sum-zero hyperplane and its translate through $d$ does not pass through zero. This also gives continuity by dominated convergence, since the half-space bound keeps fibers over compact sets bounded.

Choose auxiliary positive rational costs $w_j$ avoiding the finitely many hyperplanes of the minimal column dependences, including pairs of repeats. For each basis $B$ of column indices put $\lambda_B=w_B A_B^{-1}$, a row vector, and $p=|A|-|V_\Gamma|=2(|E|+|\alpha|)$. Off the walls,

$$
T_A(d)=\sum_B\mathbf1_{A_B^{-1}d>0}
\frac{(-\lambda_B d)^p}{p!\prod_{j\notin B}(w_j-\lambda_B a_j)} . \tag{3.3}
$$

Indeed insert $e^{-\varepsilon w u}$ in the pushforward. Its Laplace transform is $\prod_j(\xi a_j+\varepsilon w_j)^{-1}$. On any minimal dependence a linear combination of the denominator factors is a nonzero constant. Divide by that constant and cancel one factor at a time, preserving rank. Only bases remain. To recover the coefficient of a basis, multiply by its factors and set $\xi=-\varepsilon\lambda_B$. This gives the coefficient $\varepsilon^{-p}/\prod_{j\notin B}(w_j-\lambda_B a_j)$, with nonzero factors by the fundamental circuits. For $\varepsilon>0$ the measures are finite, so inversion follows by uniqueness on imaginary frequencies; the basis density is $e^{-\varepsilon\lambda_B d}\mathbf1_{A_B^{-1}d>0}$ almost everywhere by unimodularity. Against compactly supported tests the original pushforward is analytic at zero, since $z\cdot a_j>0$ bounds all contributing coordinates. Comparing constant terms gives (3.3) as densities, hence pointwise off all candidate basis hyperplanes by continuity there.

**Walls and smoothness.** Removing a tree edge cuts off a component $L$ away from ground. The corresponding basis coordinate is $\pm\sum_{v\in L}d_v$. The full vertex set gives only the boundary $V=0$. For a nonempty proper $L$, stability gives $0<h=\sum_{v\in L}(2g_v-2+n_v)<K$, and the cut can vanish only if $t(I)=h$ for the legs on $L$. To subtract the polynomials on opposite sides of a generic facet use adjacent sample points $t^\pm$ and replace each basis indicator by

$$
\mathbf1_{A_B^{-1}d(t^+)>0}-\mathbf1_{A_B^{-1}d(t^-)>0}. \tag{3.4}
$$

Leave $d(t)$ in the power symbolic. This subtracts polynomials, not sample values.

For any sublist we use $T$ distributionally for the pushforward measure, even if the sublist loses rank; the empty list gives the point mass at zero. Distributionally $\partial_{a_j}T_A=T_{A\setminus j}$ by integration on a half-line. Any hyperplane through zero other than the sum-zero hyperplane misses two copies of some $r_e$ and at least one column of $U$. Thus after deleting at most two columns the list spans, or its image lies in $V=0$. Express each successive derivative in a remaining basis, ignoring distributions supported on $V=0$. Full-rank densities are bounded on compact sets by eliminating a basis, also up to the boundary. Thus the weak Hessian is bounded on bounded parts of $V>0$, giving Lipschitz first derivatives there and unique traces by convexity.

To identify the unique value trace at $V=0$, approach along $d+\epsilon\mathbf1$. At every fixed $x$ each $H_S$ decreases to its value at $d$ by closedness and monotonicity. The alternating sums are bounded by $2^{|E|}$ and supported in one common box for $0<\epsilon\le1$. Dominated convergence in each coefficient gives (2.1).

**Checks.** For a single separating edge with a deficit $b>0$ the integral is $(e^{b^2 X/2}-1)/X$. For two parallel edges either can carry all of $b$ if unconstrained. The alternating sum is therefore $-\mathbf1_{y_1+y_2<b}$, giving $-\int_0^b y_1(b-y_1)^2\,\mathrm dy_1/2=-b^4/24$.
