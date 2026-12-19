# Proof `R-5MII9MRJ`

<!-- navigation -->
[Statement](../README.md) `R-5MII9MRJ` · [Q-9G9I6NJK](../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** Part IV uses actual distances on the surfaces. The path distances on moduli in Part III are auxiliary at high angles. The algebraic obstruction concerns the specified observations, not all compactifications or a numerical intersection on one model.

<!-- inputs -->
**Inputs**

- [R-VHGAOMWN](../../flat-area-comparison/proofs/main.md) — Identify the interior half-square with the relative Goldman pullback in the length–twist normalization, including at cusps and integral turns.
- [R-VHGAOMWN.D2](../../flat-area-comparison/supporting-results/I-D2/proofs/main.md) — Use (6.1), the end estimates and Lemma 6.1 for the energy and the cusp comparison, and the continuous-weight product rule.
- [R-RCRJEBTC.1Y](../../stable-graph-classes/supporting-results/I-1Y/proofs/main.md) — Use the integral-flow ideal, mesh estimate and glued weights (4.3)–(4.6) before principalizing on the chosen model.
- [R-VE5JGQZ4](../../orientation-and-resonance/proofs/main.md) — Determine the signature on the high-angle configuration space in §14.
- [R-RCRJEBTC](../../stable-graph-classes/proofs/main.md) — Compare the two-edge coefficient on the stable base with the capacity integrand in (2.1)–(2.2).
<!-- /inputs -->

**Argument** The same constrained flow determines the component ends and the leading term of a local potential. We first identify the ends and the additional scale data, then compute the finite part of the potential and its consequences for intersections. Part III treats path distances on moduli. For the compactification by area sampling in Part IV the geometric inputs are §§1–4 and 10; §26 also uses the two-edge sector and the resolution argument of §13.

### Part I. Stable components and relative scales

Work in labelled plumbing charts before finite quotient. We use stable conformal compactness and the local deformation of each node by $xy=q_e$ (Hubbard–Koch). On each smooth surface take the unique curvature $-1$ uniformization with the prescribed turns (Mondello, Theorem 2.4; ordinary uniformization without marks).

#### 1. A uniform energy bound

The graph constraints are strictly feasible: route to any positive final masses of total $V$. Strict convexity gives a unique minimizer, continuous for positive lengths and unchanged by common scaling. The multipliers, with sign reversed, give $u_v\le0$ with
$$
c_e=(u_v-u_w)/T_e\quad(e:v\to w),\qquad m=d+Dc\ge0,\qquad u_vm_v=0.
$$
Orient nonzero flows positively. On this support the potential decreases strictly, so each such edge crosses an initial cut of a topological order. Such a cut exports at most $\sum d_v^+$. Thus the flows are uniformly bounded. For $c'=c(T')$ the two minimizing inequalities give
$$
\sum_e(T_e+T'_e)(c_e-c'_e)^2\le\sum_e(T_e-T'_e)((c'_e)^2-c_e^2).
$$
Hence bounded changes of lengths do not affect limiting flows when all lengths diverge. This covers changes of plumbing parameters by units after relabelling.

Use the compact components cut off at the seams as cores. Choose a smoothly varying reference length there by interpolation, equal near their boundaries to $|dz/z|$ on necks and $|z|^{t_i}|dz/z|$ at marks. Continue these formulas along the cylinders with $s=\log(r/|z|)$ inward from each seam and $\vartheta=\arg z$. Write $dR_0$ for reference area, $\theta$ for minus its Gaussian curvature times area divided by $2\pi$. Then $\theta$ is supported on the cores and integrates to **exactly** $d_v$ on each by Gauss–Bonnet: the boundary curvature integrals are zero at necks and $-2\pi t_i$ at marks. For the log length ratio $h$ of the true metric to the reference,
$$
\theta+\Delta h\,dx\,dy/(2\pi)=e^{2h}dR_0/(2\pi),\qquad
\mathcal D(f,k)=(2\pi)^{-1}\int\nabla f\cdot\nabla k
$$
in conformal coordinates. The Dirichlet integral is conformally invariant.

On a fixed marked end the log cylindrical length $U$ is $-t_i s+O(1)$ for $t_i>0$, and $-\log s+O(1)$ for a cusp. We recall a few consequences to specify the regularity needed here. The bounded remainders have gradients tending to zero: translates on fixed strips have subsequential limits harmonic and bounded on the whole cylinder by $\Delta U=e^{2U}$ and interior estimates. Thus angular oscillations vanish. The mean derivative of the remainder is $O(e^{-2t_i s})$ or $O(1/s)$ respectively by integrating the averaged equation. At positive turns the remainder therefore tends to a constant. Integration by parts against $h$ on truncated ends now gives finite energy for $h$: on the end circle the mean times mean derivative tends to zero, as does the contribution of the oscillation. The same boundary calculation applies when a radial function of at most logarithmic growth is added to the test. These facts are needed fiberwise only.

Let $A$ equal $u_v$ on cores and marked ends and interpolate linearly on each neck. Put $f=A-\log(1+\sigma)$, where $\sigma$ is zero on cores, distance to the nearer seam in cylinder coordinates on necks and $s$ on marked ends. Both $\mathcal D(f-A,f-A)$ and $\int e^{2f}dR_0$ are bounded by integration of $(1+s)^{-2}$. Test the equation by $k=h-f$ and write $E=\mathcal D(k,k)$. Since $-k e^{2k}$ is bounded above,
$$
E\le\int k\theta-\mathcal D(A,k)+O(1+\sqrt E)
  =\sum_v m_v\bar k_v+O(1+\sqrt E).
$$
Here $\bar k_v$ is a smooth core average. Uniform Poincaré and trace inequalities allow replacing $k$ by these averages in the curvature integral and in the seam averages at cost $O(\sqrt E)$: the neck term $\mathcal D(A,k)$ is the sum of $c_e$ times initial minus final seam averages. If $m_v>0$ then $f=0$ on that core, and Jensen and the total area $2\pi V$ bound $\bar k_v$ above. As $\sum m_v=V$, this proves
$$
\mathcal D(h-A,h-A)\le C,\qquad
\bar h_v-\bar h_w=T_ec_e+O(1+\sqrt{T_e}) . \tag{1}
$$
The second estimate follows by trace and Cauchy–Schwarz. This error is too large to determine finite nonzero ratios between collapsing lengths.

#### 2. Component metrics and topology

Ahlfors–Schwarz bounds the length on a coordinate disk by its complete metric. On a neck the corresponding cylindrical bound is $\pi/(T\sin(\pi s/T))$, on a marked end $1/s$. Thus area beyond distance $R$ from the seams is $O(1/R)$, uniformly in the lengths and twists.

The core means $\bar h_v$ are bounded above by Jensen. Pass to a subsequence with $c\to b$ and all core means converging in $[-\infty,C]$. On compacta of the punctured components, $h-\bar h_v$ is bounded in $W^{1,2}$ by (1), bounded slopes and Poincaré on connected enlargements meeting the core. Disk comparison bounds the right hand side of the curvature equation there. Interior estimates and bootstrapping give smooth subsequential limits after subtracting the averages. Thus on each component either the actual length survives or it vanishes and rescaling by $e^{-\bar h_v}$ gives a nonzero flat limit.

For the limiting log cylindrical length $U$ (rescaled in the flat case), (1) on successively longer fixed strips gives
$$
\int_{s\ge s_0}|\nabla(U+ps)|^2\,ds\,d\vartheta<\infty, \tag{2}
$$
with $p$ as in the statement: the initial and final slopes of $A$ in inward coordinates are $-c_e,c_e$, and the marked powers are in the reference. On a surviving component the mean $-ps+O(1+\sqrt s)$ and $U\le-\log s$ imply $p\ge0$. On a flat component $U+ps$ is harmonic and extends over the puncture by finite energy. Integrate the curvature equation on the exhausted component, taking circles on each end where the mean derivative of the remainder in (2) tends to zero. The flux of the log ratio is $-p$ at a node and zero at a mark. This gives unscaled area divided by $2\pi$ equal to $d_v-\sum_{\rm node\ flags}p=M_v$, counting loops twice; in the rescaled equation the area term is zero. Together with the area bound this identifies survival and rules out lost mass.

For $M_v>0$ compare with the prescribed uniformization, which also satisfies (2). The log length ratio $H$ has finite energy and $\Delta H$ is the difference of area densities, of the sign of $H$. Test by $H/(1+|H|)$ times a cutoff decreasing linearly from one to zero on $[R,2R]$ on each end. The cutoff error tends to zero by Cauchy–Schwarz, since its energy is $O(1/R)$. The gradient and signed area terms must both vanish, so $H=0$. In the flat case the log ratio extends harmonically across the punctures and is constant. This proves uniqueness, and (2) recovers the flow from the component data.

**The two closures.** In submersion boxes of the local universal curve away from the special points record the length coefficient $\ell$ and the fiber one-form $d\log\ell$ as separate fields. On a flat piece use zero and the one-form of any flat representative. A coordinate change multiplies the first field by the absolute length Jacobian and adds its log differential to the second. For the finer closure record also on pairs of boxes over the same base the field
$$
\frac{\ell(z)}{\ell(z)+\ell'(z')}.
$$
Start with smooth fibers and take closure in the stable base and the compact-open smooth topology in fiber variables. The last transition is $x\mapsto ax/(ax+b(1-x))$ for positive Jacobians $a,b$, smooth even at the endpoints. Hence the tests are chart independent and apply also to sequences of boundary points. On a fixed limiting curve the one-forms determine the flat lengths up to constants, and one pair value per pair of components then suffices. Passing to subsequences of the finitely many scale ratios gives smooth convergence of all pair fields by the same fraction formula.

For clarity, countable boxes and compact subdisks suffice. Multiply field coordinates by base cutoffs positive on a smaller cover with closed support inside the box base, extending by zero. Together with the base these embed the local field space into a countable product of second-countable metrizable spaces. For sequences over a smaller closed base neighborhood, first take a base subsequence and lifts. Every interior sequence has a convergent subsequence by the estimates at the limiting curve (use its own nodes); for closure points approximate the $j$th point within $1/j$ by an interior point in the larger chart. Thus preimages of such closed neighborhoods are compact. Finite chart quotients are Hausdorff and second-countable; points over one base point are separated in a common chart. Compactness of the stable base gives compactness and metrizability of both closures. Forgetting records is continuous and onto by density.

Over the smooth locus the no-node argument gives the usual conformal topology. Conversely, even smooth convergence of metrics on compacta of a fixed labelled punctured surface implies convergence of the filled conformal classes when the limit has puncture ends conformally. In fixed disks about the punctures take Riemann maps of the varying filled disks onto the unit disk sending the mark to zero. Interior estimates on compact subannuli give subsequential holomorphic limits, removable at the punctures. A constant limit would shrink an inner circle to zero (its image surrounds zero); the outer annulus would then contain in its image round annuli of unbounded modulus, impossible by smooth convergence on the closed annulus. Winding number gives a simple zero of the limit at the mark. Use the inverse varying map composed with this limiting coordinate on a smaller disk and interpolate to the identity on a surrounding annulus where the maps are smoothly close. This gives degree-one local diffeomorphisms making the structures converge also across the marks. The argument applies to every subsequence.

Every cluster flow over a fixed curve determines exactly one point of the first closure. Conversely take positive length vectors whose flows tend to a given point of the closed image and scale each vector to make its minimum tend to infinity. Plumbing realizes that flow limit. The fiber identification is a homeomorphism: for a converging sequence of flows in the closed image approximate each corresponding decoration by a smoothing within $1/j$ with flow error below $1/j$ and minimum length above $j$. The subsequence argument gives continuity, then use compactness. This also proves the first convergence test. All tests on coarse spaces are understood up to compatible choices of lifts, or equivalently by uniqueness of the orbit of subsequential limits.

#### 3. A graph problem for the relative scales

Fix a labelled limit with $c(T_j)\to b$. Use the actual surviving lengths and choose flat representatives. Denote these by $\ell_v^*$ and write the lengths on compacta as $e^{a_{v,j}}(\ell_v^*+o(1))$, with $a_{v,j}=0$ on survivors. On flat pieces one can fix the multiplier by evaluation on a single nonzero core vector. The normalized convergence follows from uniqueness in §2.

Cut all ends at depth $R$ and denote the mean log cylindrical length of $\ell_v^*$ there by $l_{vf}(R)$ for a flag or mark $f$. Let $K_v(R)>0$ be its area on the enlarged core divided by $2\pi$. The following prescription uses only these constants and the remaining lengths $T_e-2R>0$.

* Fix $x_v=0$ on survivors. At each cut put $z_{vf}=x_v+l_{vf}(R)$. On a remaining neck solve $y''=e^{2y}$ with the two indicated endpoint values. Charge each end the flux $P=-\partial_s y$ there with $s$ into the neck. At a mark charge $P=\sqrt{t_i^2+e^{2z_{vi}}}-t_i$.
* At each flat vertex solve $K_v(R)e^{2x_v}+\sum_f P_{vf}=d_v$.

This is a strictly convex minimization. For each neck take the minimum of $\tfrac12\int(y'^2+e^{2y})$ at fixed endpoints. Existence and uniqueness follow by coercivity on fixed-boundary variations and strict convexity; its endpoint derivatives are the fluxes by first variation (the linearized Dirichlet operator has trivial kernel). Add primitives of the increasing marked charges and $K_v e^{2x_v}/2-d_v x_v$ on the flat vertices. The marked primitives are bounded below, and the squared endpoint differences divided by twice the neck lengths control the variables up to affine terms, since the graph is connected and some vertex survives. Thus the minimum exists and is unique.

We claim that its solution satisfies
$$
\lim_{R\to\infty}\limsup_{j\to\infty}\max_v|a_{v,j}-x_v(R,T_j)|=0. \tag{3}
$$
Thus for a proposed extended ratio $r$ of the scales on $v,w$, put $\chi(r)=r/(1+r)$ with $\chi(\infty)=1$. The necessary and sufficient test is
$$
\lim_{R\to\infty}\limsup_j |\chi(e^{x_v-x_w})-\chi(r)|=0,
$$
since $z\mapsto\chi(e^z)$ is Lipschitz. No choice of a growing cut depending on the unknown metrics is required.

**Proof of (3).** Given $\epsilon>0$, for all sufficiently large fixed $R$ and then large $j$, the actual mean log lengths at cuts are $a_v+l_{vf}(R)$ within $\epsilon$ (suppress $j$). The actual core area divided by $2\pi$ is $K_v e^{2(a_v+\eta_v)}$ with $|\eta_v|<\epsilon$. The angular oscillation of the log length at all cuts is below $\epsilon$ by the end descriptions. It stays so throughout each cylinder: compare the log density to each rotation by the maximum principle for $\Delta U=e^{2U}$, using vanishing oscillation at marked infinity. The actual mean $Y$ therefore satisfies
$$
Y''=B(s)e^{2Y},\qquad 1\le B(s)\le e^{2\epsilon}.
$$
Integration of the core curvature equation gives exactly the vertex equations with actual area and mean fluxes, subtracting $t_i$ at a mark. There $Y'\uparrow-t_i$; integration against $2Y'$ bounds the charge between the model charges at $Y(0)$ and $Y(0)+\epsilon$.

Compare the vertex sums over a cut of the graph. On an internal neck, if $B\ge1$ and both endpoint differences $Y-y$ are nonnegative, the **sum** of the two fluxes of $Y$ is at least the model sum. Indeed first solve the unit-coefficient equation with endpoints of $Y$. This solution lies above $Y$ by the maximum principle, so each flux of $Y$ is at least its counterpart. It also lies above $y$, so its flux sum, the integral of its exponential squared, is at least that of $y$. On a crossing edge, at an endpoint where $Y-y$ is nonnegative and at least the other endpoint difference, its individual flux is at least the model flux: a larger positive interior maximum is impossible. All comparisons reverse for coefficient at most one and reversed inequalities.

Order the numbers $a_v-x_v$, including zero. If the largest exceeds $4\epsilon$ times the number of vertices, there is a gap greater than $4\epsilon$ above or starting at zero. Sum over vertices above that gap. Their core areas are strictly larger than predicted, mark charges no smaller, and the neck contributions no smaller by the two comparisons, even with the endpoint errors. This contradicts the vertex sums. For a negative gap use the lower set and $Y+\epsilon$, whose coefficient is at most one and whose fluxes are unchanged. Its endpoint errors are at most $2\epsilon$ and the marked upper bound applies. This gives the reverse contradiction and proves (3). The bound is uniform in the remaining neck lengths once the cut errors are at most $\epsilon$; it does not use a uniform lower bound for the Hessian. In particular, for every sufficiently large fixed $R$, $e^{x_v}\to0$ on flat components. To transfer an asymptotic equivalent from the model we estimate its logarithmic error first at fixed $R$ and only then let $R$ tend to infinity.

#### 4. Single-valued flows and the obstruction from a variable split

A flow independent of $T$ must minimize the absolute value of each entry separately (send just that length to infinity). Joint feasibility of these choices also suffices. A non-bridge can individually carry zero. On a bridge directed into a side of total degree $s$ the feasible interval is $[-s,V-s]$ by internal routing. Write $[x]_L^U=\min(U,\max(L,x))$. The choice nearest zero leaves that side mass $[s]_0^V$. At a vertex incident only to bridges, with branch degrees $s_j$ excluding the vertex, the proposed mass is therefore
$$
V-\sum_j[s_j]_0^V. \tag{4}
$$

A side of genus $h$ with marks $I$ has degree $2h-1+w(I)$. In genus zero, failure of (4) to be nonnegative requires at least two positive branches with total degree greater than $V$. Take the markings of one as $I$, those of all other positive branches as $J$. Then $w(I),w(J)>1$ and $w(I)+w(J)>V+2=w([n])$. Conversely a forbidden partition gives a stable chain with ends carrying $I,J$ and middle carrying $H$: both end degrees are positive and their sum exceeds $V$, so (4) fails.

For nonnegative weights, every branch degree is at least $-1$. At a vertex of positive genus or with non-bridge flags (necessarily at least two such flags), $d_v$ covers an export of one per bridge. At a rational vertex incident only to bridges, $d_v\ge\#\{j\}-2$. If two or more $s_j$ are positive, $d_v+\sum_{s_j\le0}s_j\ge0$, proving (4) nonnegative; otherwise it is immediate. For $g\ge1$ and $t_i>1$, put just $i$ on a rational vertex with two parallel edges to a genus $g-1$ vertex carrying the other marks. This is stable (for $g=1$ there is another mark by $V>0$). The rational degree is negative and the individual zero choices are infeasible. This proves the flow test. In the single-valued cases $\mathcal H_t\to\overline M_{g,n}$ is a compact-to-Hausdorff bijection.

**A local topological test.** We will describe several closures over a labelled chart by one real coordinate computed on smoothings. It suffices that at every base point the possible limiting coordinates and metric records determine each other. Indeed take the joint closure of the interior graph, then restrict to a smaller closed base neighborhood. Both projections onto the two closures are continuous bijections of compact spaces. This argument requires no uniformity in the stratum parameters beyond the limit test at each curve.

We use the following obstruction, writing $D_0=3g-3+n$. A neighborhood of the form $\mathbb R^k\times\operatorname{cone}(L)$ at the vertex, with $k$ odd and $L$ a closed connected manifold of dimension at least two with $H_1(L;\mathbb Q)\ne0$, cannot occur in a complex algebraic variety. Indeed the non-manifold locus there is exactly the vertex sheet: local homology in degree $k+2$ is $H_1(L;\mathbb Q)$ there, below top degree, and away from it the space is a manifold. For a complex algebraic or analytic variety, the locus with nonzero local homology in this one degree is a union of complex strata. Indeed the rational dualizing complex is Whitney constructible (Maxim–Schürmann, §2.1, Example 2.7(3)). Its stalk in degree $-k-2$ is local homology in degree $k+2$: take the direct limit of Borel–Moore homology over neighborhoods, or use the dual of the constant-sheaf costalk. In this chart that locus is exactly the vertex sheet. In this open set a stratum of maximal dimension in that locus is relatively open in it locally by the frontier condition and local finiteness. Its even real dimension contradicts invariance of dimension. The argument is local and works also in analytic charts of finite-type complex algebraic spaces.

**Two incoming edges.** In the chain or parallel example above orient both edges into the deficient vertex of degree $-m$. The minimizer sends exactly $m$ (any excess can be decreased on a positive entry). Its first entry is
$$
f(\lambda)=[m\lambda]_L^U,\qquad \lambda=T_2/(T_1+T_2),
$$
by quadratic minimization, with $L=\max(0,m-d_2)$, $U=\min(m,d_1)$ for chain end degrees $d_1,d_2$, or $L=0,U=m$ for parallel edges. Always $L<U$. On the two punctured axes the limiting coordinate is the corresponding endpoint, with a unique record since there is one node. At the double zero §2 identifies the whole interval with the first fiber. At an interior split every supplier survives, so the split is read from the surviving densities and there is just one collapsed vertex. Thus the finer projection is also a homeomorphism over this open part of the first closure.

Choose an interior split away from an edge swap fixed point. The chart has $2D_0-4$ real stratum parameters, the free coordinate $\lambda$, radius $1/(T_1+T_2)$ and both phases for positive radius. At zero radius both phases disappear. This gives the preceding model with $k=2D_0-3$ and link a two-torus: off the vertex the radius and split recover both moduli, and at the vertex use compactness of the phase torus. There is no generic ordered-flag stabilizer: for the parallel graph choose general attaching points, in genus one with difference not of order two. An exchange moves the split. This proves abstract non-algebraicity for both spaces in the variable-flow cases.

#### 5. Where relative scales can vary

For the rest of Part I assume that flows are single-valued. Call a bridge side **weak** if its degree is nonpositive. It is a rational tree: this is automatic in genus zero and follows from nonnegative weights otherwise. It has zero final mass. Root the bridge decomposition at a surviving vertex. Weak sides point away from the root, and every descendant side in such a tree is weak since its final mass $[s]_0^V$ is zero. On an edge into a side of degree $-m$ the flow is $m$. The masses on contracting any edges are the sums of the old masses: on remaining bridges the side degrees are unchanged and non-bridges remain non-bridges.

A flat vertex outside all weak sides is a connector after absorbing the weak branches attached directly to it. Indeed let $k$ count remaining flags. Then $k\ge2$: a single bridge would cut off a zero-mass side containing the vertex, and $k=0$ would leave no surviving mass. With $S$ the labels on the vertex and its absorbed branches,
$$
0=M_v=2g_v-2+k+w(S).
$$
For nonnegative weights this forces genus zero, $k=2$ and only ordinary labels. For a rational tree each of the $k$ remaining branches has weight greater than one. If $k>2$, grouping these into two gives the forbidden partition since $w(S)<0$. If $k=2$ then $w(S)=0$; any negative label in $S$ could be left alone after putting the others into a heavy branch, again forbidden. Stability ensures at least one label in $S$. In particular each absorbed branch has degree $-1$.

This reduces the problem to the three graphs in the statement.

* Two disjoint weak sides give the separate-tail graph by contracting all but the two cuts. Contractions preserve stability.
* A zero-flow edge strictly inside a weak tree needs **no further test**. The inner side has labels $B$ of weight one; the rest of the outer side has a nonempty label set $A$ of weight at most zero (contract to a stable chain). In genus zero the labels outside have weight greater than one. Move one of them to $A$ and make this enlarged set and $B$ separate tails. At least one label remains on the middle vertex, and the $B$ tail has degree zero. In positive genus all of $A$ is ordinary: use it on a subdivided loop and attach $B$ as the tail to the genus $g-1$ supplier. In particular both constructions obstruct even the test allowing extra data.
* A connector as above and a weak side not in its absorbed branches give the connector-and-tail test. In genus zero keep the two remaining flags and the tail cut, contracting the rest. Both outer suppliers have positive final mass since the two remaining branches did. In positive genus use a loop with one ordinary label from the connector, put the weak labels on the tail and all other labels on the genus $g-1$ supplier. The supplier is stable even for $g=1$ because of the tail flag.
* Two such connectors give the two-connector test. For positive genus use one ordinary label from each on a subdivided loop; $V>0$ gives another mark if $g=1$. In genus zero take the two outer branches pointing away from the path between the connectors. Both have weight greater than one, and the remaining labels have nonnegative total weight by the partition test. Reserve the two ordinary labels and add the rest to one outer branch.

Thus if none of the three graphs occurs, the weak sides form a chain with strictly positive flows on its internal edges. Any outside flat vertex is unique and, if present with this chain, feeds it by a positive flow. Consequently every pair of flat vertices is ordered along a directed path of strictly positive flows. By (1) its ratio is forced to be zero in one direction. The finer projection is then also a homeomorphism to the stable base. We next prove the converse, including the critical cases where (1) alone gives no scale.

#### 6. Scale laws on the test graphs

We compute with the minimizer of §3 at sufficiently large **fixed** $R$, letting the plumbing lengths diverge first. Put $B_v=e^{x_v}$, so $B_v=1$ on survivors and $B_v\to0$ otherwise by (3). On a flat component write
$$
e^{l_{vf}(R)}=\kappa_{vf}e^{-pR},\qquad C_v=\sum_{i\mapsto v,\ t_i=0}\kappa_{vi}.
$$
The equality is exact by the harmonic mean value property. The core and original marks together contribute $J_v=C_vB_v+O_R(B_v^2)\ge0$ on a flat vertex. For positive $p$ on a survivor write $\kappa_{vf}=\lim_{R\to\infty}\exp(l_{vf}(R)+pR)>0$.

**Positive flow into a weak tree.** Orient the cylinder coordinate for the calculation from child $v$ to parent $u$, opposite the flow $m\ge0$, and let $L=T-2R$. Then
$$
y'(0)=m+O_R(B_v)\ge m,\qquad y'(L)=m+O_R(B_u)\ge m.
$$
Indeed $d_v=\sum_j m_j-m$ over edges from children, so the vertex equation gives $y'(0)=m+J_v+\sum_j(y_j'(L_j)-m_j)$. Induct from the leaves. Monotonicity gives $B_v=O_R(B_u)$ by comparing endpoint densities. The first integral $y'^2-e^{2y}$ then gives the second bound, including for $m=0$ since $0\le y'(L)-y'(0)\le e^{y(L)}$.

If $m>0$, $B_v=O_R(e^{-mL} B_u)$ and $k=\sqrt{y'(0)^2-e^{2y(0)}}=m+O_R(B_v)$. With $H=B_u e^{l_{ue}(R)}$ we have
$$
B_v\kappa_{ve}e^{mR}=\frac{k}{\sinh(kL+\operatorname{arsinh}(k/H))}.
$$
Here $(k-m)L\to0$ even if other necks are arbitrarily long. Dividing by $B_u e^{-mT}$ introduces $e^{mR+l_{ue}(R)}$ since $L=T-2R$. The factor $2k\exp(-\operatorname{arsinh}(k/H))/H$ tends to one as $H\to0$, uniformly for $k$ near $m$. This applies first in the length limit for a flat parent and in the subsequent $R$ limit for a survivor. Thus (3) gives the actual scale law, writing $s_v=e^{a_v}$,
$$
\frac{s_v}{s_u}\sim \frac{\kappa_{ue}}{\kappa_{ve}} e^{-mT}. \tag{5}
$$
This holds on any weak tree in the single-valued cases. For an isolated leaf of degree $-m$ on a surviving parent, the calculation here and for $m=0$ below needs no global flow hypothesis: every minimizing flow sends exactly $m$ into that leaf, since any excess could be decreased.

**Zero flow at a leaf.** For an increasing solution with initial density $Y=e^{y(0)}$, initial derivative $aY$ and final density $H$, the first integral gives
$$
YL=\int_1^{H/Y}\frac{du}{u\sqrt{u^2-1+a^2}},\qquad
F(a)=\int_1^\infty\frac{du}{u\sqrt{u^2-1+a^2}}\quad(a\ge0). \tag{6}
$$
These integrals are continuous even at $a=0$ by integrable domination. For a degree-zero leaf $v$ on a survivor, $Y=\kappa_{ve}B_v$, $a\to C_v/\kappa_{ve}$ and $H/Y\to\infty$. Thus $Ts_v\to F(C_v/\kappa_{ve})/\kappa_{ve}$ by (3). Together with (5) this proves the asserted tail law, so in the separate-tail chart the relative record is equivalent to the extended limit of $E_{m_1}(T_1)/E_{m_2}(T_2)$.

**A mixed-rate example.** On a sphere take the three-vertex chain with turns $(0,0)$, $(5/4)$, $(0,1)$ in order. Its degrees are $1,-1/4,0$. Write $A,B$ for the last two vertices and $T_1,T_2$ for the successive neck lengths. Normalize the flat cylindrical constants at the second node to one. Then
$$
s_A\sim c e^{-T_1/4},\qquad \frac{s_B}{s_A}\sim\frac{1}{1+c e^{-T_1/4}T_2}
$$
for the constant $c>0$ in (5). Indeed the flat length on $B$ is $|dz/z|$ with the mark of turn zero at the opposite end, so $C_B=1$. In (6) we have $Y=B_B$, $H=B_A$ and $a=1+o(1)$. The integrand is $(1+o(1))/u^2$ uniformly for $u\ge1$. Hence $1/B_B-1/B_A\sim T_2$ at fixed $R$; solve for the ratio before applying (3). Taking $T_2=\lambda e^{T_1/4}$ realizes a continuum of ratios with the very same flow and limiting direction of the length vector.

**One or two connectors.** Use $|dz/z|$ on each rational connector with ends $0,\infty$. Its two cylindrical constants are one in any branch coordinates, and all its marks are ordinary. Number the successive neck lengths $T_1,\ldots,T_{p+1}$ with $p=1$ or $2$, let $S=\sum T_i$, $S_i=\sum_{j\le i}T_j$. Then at connector $i$,
$$
s_i\sim \frac{\pi}{S\sin(\pi S_i/S)}. \tag{7}
$$
To see this, concatenate the model cylinders from one surviving end to the other. Their log solution $y$ is continuous with upward derivative jumps $J_i=O_R(B_i^2)$ since $d_i=0$. Let $y_0$ solve the same equation without jumps and with the same two end values on the interval of length $S' = S-2R(p+1)$. With $z_i=S_i-2Ri$, comparison gives
$$
0\le y_0-y\le\sum_i J_i\min(z_i,S'-z_i).
$$
Indeed a positive maximum of $y-y_0$ is impossible, and the upper bound follows from the Dirichlet Green function for $-d^2/ds^2$ since the continuous part of $(y_0-y)''$ is nonnegative. Now $e^{y_0(s)}\le\pi/(S'\sin(\pi s/S'))$ by comparison with infinite end values. Thus $B_i=e^{y(z_i)}=O(1/\min(z_i,S'-z_i))$, so the jump error is $o(1)$ as both distances diverge. With fixed finite end values the exact solution is $e^{y_0(s)}=k/\sin(k(s+\alpha))$, $k=\pi/(S'+\alpha+\beta)$, $\alpha,\beta=O_R(1)$. Indeed the minimum is interior for large $S'$ by the upper bound, and the two shifts are $k^{-1}\arcsin(k e^{-y_0})$ at the respective endpoints. Write $D(S,u)=S\sin(\pi u/S)$. For $0\le u\le S$, $2\min(u,S-u)\le D(S,u)\le\pi\min(u,S-u)$, and both partial derivatives are bounded independently of $S$. Thus bounded shifts cost $O_R(1)$ additively and $o(1)$ relatively at a connector. In the two-connector chart, $|D(S,T_3)-D(S,T_1)|\le\pi T_2$ by reflection. This gives the face value $1$ when only $T_2$ stays bounded; the two other double faces follow from the two-sided bound. Now apply (3).

#### 7. Local topology of the three scale tests

Use the one-coordinate closure argument of §4. Each test chart has just two flat vertices at its deepest stratum. Replacing a plumbing equation by a unit multiple adds a convergent constant plus $o(1)$ to $T_e$ at a fixed limiting curve. In the tests below this has no effect on limits of ratios of diverging lengths, and multiplies $e^{-mT_e}$ by a factor with fixed positive limit. Thus we can use a common chart along the stratum. Away from the deepest stratum some edge has been smoothed, leaving at most one flat vertex by mass addition. There we need only check that the model coordinate has a unique limit at each base point. At the deepest stratum §§5–6 give the equivalence with the metric record for each fixed base point, so no choice of flat normalizations has to be extended to other strata.

For separate tails take $X=E_{m_1}(T_1)/E_{m_2}(T_2)$, a quotient of two positive radial coordinates vanishing at their respective axes. The punctured axes have unique opposite endpoint values. Near any finite positive quotient use it, the sum of the two radii, and the two phases. This gives $k=2D_0-3$ and torus link as before.

For a connector and a tail take $\rho_i=1/T_i$ on the two connector necks and $\rho_3=E_m(T_3)$ on the tail. By (5)–(7) the coordinate is
$$
X=\rho_3/P(\rho_1,\rho_2),\qquad P=\frac{\pi}{(T_1+T_2)\sin(\pi T_1/(T_1+T_2))}.
$$
Here $P$ is homogeneous of degree one in the radii and extends continuously, positive off their common zero, taking the nonzero radius on each axis. This proves the proper-face assertion. Near a finite positive $X$ the first two complex radial coordinates (radii $\rho_1,\rho_2$, original phases) determine $\rho_3$ by $X$. Their norm is a cone radius, with unit direction in $S^3$ and remaining phase in $S^1$. Thus $k=2D_0-5$ and the link is $S^3\times S^1$.

For two connectors (7) gives the coordinate
$$
X=\frac{\sin(\pi T_3/S)}{\sin(\pi T_1/S)}.
$$
If only one length diverges, in order $T_1,T_2,T_3$, the limits are $T_3/(T_2+T_3), T_3/T_1, (T_1+T_2)/T_1$. If just one stays finite, in the same order the limits are $\infty,1,0$. These follow from $\sin u\sim u$ at zero and reflection about $\pi/2$. Work near a fixed $X>1$. For fixed $T_2,T_3$ the equation has a unique $0<T_1<T_3$; indeed $X=\sin(\pi(T_1+T_2)/S)/\sin(\pi T_1/S)$ decreases strictly from infinity to one on this interval. To check the derivative put $a=\pi T_1/S$, $b=\pi(T_1+T_2)/S$; then $a<\pi/2$, $b>a$ and $0<b'<a'$ in $T_1$. At $T_2=\infty$ or $T_3=\infty$ the inverse is respectively $T_1=T_3/X$ or $T_1=T_2/(X-1)$. The face limits and uniqueness show continuity of this inverse, with $T_1\to\infty$ as both others diverge (otherwise $X\to\infty$). Thus use the last two complex radial coordinates of radii $1/T_2,1/T_3$ and the first phase, giving the same $S^3\times S^1$ link. In each description all link coordinates disappear at radius zero. The parametrizations are homeomorphisms locally, by the given inverses off zero and compactness of the links at zero.

**Finite quotients.** Choose general component curves and flags. In genus zero the labels fix the graph and the ordered special points kill all automorphisms. In positive genus a supplier of two separate tails has two ordered flags and no generic stabilizer. For the subdivided loops the supplier has at least two flags and no generic automorphism fixing them individually. The two labelled connectors cannot be interchanged. In the one-connector case a swap of its two edges would have to exchange two flags on the supplier while fixing the tail flag and all remaining marks. Generically this is possible only on a three-pointed rational supplier, and on the connector only if it too has three points. Indeed general marked curves of positive genus with a fixed general point admit no such exchange (on an elliptic curve avoid pairs symmetric about the fixed point), and on a rational curve a transposition fixing at least two other general points is impossible.

In that exceptional case the supplier and connector are rigid and the involution is the identity on the tail. It exchanges the two necks and acts by $-1$ on the tail smoothing line, since its derivative at the fixed flag of the supplier is $-1$. The stratum parameters are therefore fixed. Use invariant extensions of those parameters and equivariant smoothing coordinates: average local equations for each divisor against its stabilizer character, then transport along its orbit. The resulting equations still differ from the original ones by units. Use equal cut radii for exchanged nodes. The quotient link is then a free involution quotient of $S^3\times S^1$ with nonzero rational first homology (the square of the last phase descends and has nonzero winding on a loop). Thus in every case §4 applies with an odd-dimensional vertex sheet. This proves the abstract non-algebraicity assertions.

#### 8. Algebraic models with extra data

**Necessity.** Fix one of the test curves. If a proper model with the prescribed algebraic open interior continuously records the limits, every record obtained by smoothings of this curve must also be obtained by a holomorphic arc. Indeed take a subsequential limit on the proper model, and the reduced closure of the interior graph with $\overline M_{g,n}$. Base change locally to a labelled chart, taking again the closure of the interior. The chosen limit lifts to this analytic closure by taking a subsequence of the given smoothings. A local branch through the lift meets the interior; slice by general hyperplanes through the point down to a curve not contained in the boundary and normalize. The resulting arc has punctured disk in the interior and gives the same record by continuity. Here algebraicity of the open identification ensures an analytic graph closure; the recorded fields need not be algebraic.

On such an arc $T_e=h_e\log(1/|z|)+O(1)$ with positive **integer** $h_e$. In §4 this gives only countably many splits, whereas smoothings realize an interval of distinct interior splits even on the surviving components, up to finite permutations. Indeed if a supplier is lost this is detected by zero density, and otherwise the end parameters recover the split. Thus even requiring a unique unscaled record for each joint limit on the model and stable base is impossible in that case.

In both three-edge tests there are again only countably many arc values: either the exponential dominates a power of the log, or only ratios of orders matter. For separate tails this also holds if one or both exponents vanish, or if both are positive with irrational quotient: in the last case the orders cannot balance. In contrast, in each chart unrestricted smoothings realize a real interval by §7. This proves all the claimed obstructions with extra data.

**Sufficiency for commensurate tails.** Suppose all the required tests pass except possibly separate tails, and every such pair has positive commensurate exponents. On a fixed graph compare any two flat vertices. If they are ordered along a positive-flow path their ratio is forced. Otherwise they lie in weak trees and we can trace both paths back to their last common vertex, or to two distinct surviving parents of maximal weak sides. Indeed §5 excludes two outside connectors and an outside connector with a weak side elsewhere. Any weak edge strictly inside a weak tree has positive flow by the second reduction in §5; a connector feeds its attached branches with flow one. Thus if the two paths diverge, the remaining paths $P,Q$ are nonempty and every side cut off on one is disjoint from each side cut off on the other. By the separate-tail test **all** these exponents have the form $m_e=\delta N_e$ for one $\delta>0$ and positive integers $N_e$ (compare each path with a fixed edge on the other and clear denominators). Multiplying (5), the desired ratio is asymptotic to a positive constant at the limiting curve times
$$
\left|\frac{\prod_{e\in P}q_e^{N_e}}{\prod_{e\in Q}q_e^{N_e}}\right|^{\delta}. \tag{8}
$$
The common scale cancels, or both parent scales are one. The cut radii are included in the constant.

Here is a global algebraic construction recording these comparisons. Each such edge specifies a separating boundary divisor $\Delta_I$ by the labels $I$ of its weak rational side. This side is unambiguous since $V>0$. A given $I$ occurs at most once per graph: disjoint rational tails have disjoint nonempty labels and strictly nested ones differ in labels by stability. Thus over a labelled chart at the graph the divisor has just the local equation $q_e=0$ before quotient. On the coarse stable space a positive multiple is Cartier with pullback a positive multiple of this local divisor. Indeed finite quotient charts give local equations by taking products of the translates of a defining equation, and compactness gives a common multiple (Cartierness can be checked analytically by faithful flatness). Choose effective Cartier multiples $A_I$ of the coarse divisors. In a labelled chart the local equation of $A_{I_e}$ pulls back to a unit times $q_e^{b_e}$ with $b_e>0$; use the pullback order, not just the Cartier multiplier. Take a common multiple $L$ of these orders and use $\sum_{e\in P}(LN_e/b_e)A_{I_e}$ and the analogous divisor for $Q$. Their pulled-back equations give the two monomials to the same power $L$, up to units, so the absolute projective ratio is read with exponent $\delta/L$. One may include all occurring order tuples: a finite cover by small quotient charts suffices, since in each chart a given weak label set specifies at most one node divisor and the order along it is constant.

Blow up the sum of the two invertible ideals for these effective divisors, one divisor for each path, and take the closure of the interior in the fiber product over $\overline M_{g,n}$ for all comparisons. There are finitely many stable graphs and pairs. This proper algebraic compactification is unchanged on the interior. In local frames a point on each blowup records the projective pair of the two local equations. Pulled to the labelled base these are the desired monomials times units, whose limiting absolute values are fixed by the base point. Thus (8), including zero or infinity, is determined. Choices of lifts differ by the finite group of the limiting curve. The joint closure of the interior with $\mathcal H_t^{\rm rel}$ now projects bijectively to the constructed model, so compactness gives the required continuous map. This construction retains extra information; it is not a homeomorphism assertion for the space of ratios.

### Part II. Collisions and the Weil–Petersson form

#### 9. Conventions and curve tests

Return to arbitrary turns with $V>0$. Write $D=3g-3+n$, $D_\Gamma$ for graph divergence with the sign of §1, $B=\mathcal M_{g,n}$ and $\overline B=\overline{\mathcal M}_{g,n}$. A split obstruction is precisely a failure of the flow test in §4. Its witnesses have two nodes, so $D\ge2$ whenever it occurs. We use $dd^c=\mathrm i\partial\bar\partial/(2\pi)$, so $dd^c\log|z|^2=[z=0]$. The flat area comparison identifies $\Omega_t=\omega_t/(4\pi^2)$ with the hyperbolic half-square. This includes its Goldman normalization; the variational formula (6.3) of the concentration result alone does not set that normalization. We use neither a positive Petersson integral at high angles nor a boundary power theorem on modifications.

Work with complex orientation and orbifold multiplicities for intersections. Real cohomology of a finite-stabilizer orbifold agrees with that of its coarse space, by vanishing of higher real cohomology of finite groups in quotient charts. For a form on the interior, superscript $0$ means extension by zero; $[\eta]^0_X$ denotes its resulting class on $X$ when this extension is closed. In particular $[\eta^d]^0_X$ is not defined by powering a current.

For a map from a smooth complete curve to a proper algebraic space compactifying $M_{g,n}$, with generic point in that open, extend the generic coarse stable map across the missing points by properness. Pass to a finite curve cover admitting a stable family and divide the integral upstairs by the degree of the curve cover. Indeed the stable stack has a finite flat scheme cover by Kresch–Vistoli, Theorem 2.1: a frame of the sections of a sufficiently high relative log canonical power determines an embedding and kills inertia, giving the requisite quotient presentation. The cover can be taken smooth, and is projective since it is finite over the projective coarse space. Normalize a dominating curve in its pullback over the coarse space. A lift without base change need not exist: at a smooth elliptic fiber with $j=0$ the positive order of $j$ in a Weierstrass family is divisible by three, unlike the identity map of the coarse $j$-line.

Two choices give the same integral: on a common cover the two families are isomorphic after a further finite cover, by the finite Isom space and equality of geometric coarse points. Once absolute convergence is proved in §13, change of variables applies even with ramification. Degrees of pulled-back real classes scale by the same curve degree. There is no further stabilizer factor on the source curve.

#### 10. Weighted reduction and component records

Take positive rational Hassett weights $A_i\le1$ satisfying
$$
 A(S)\le1\quad\Longleftrightarrow\quad a(S)\le1,\qquad a_i=\max(1-t_i,0).
$$
First take $(1-\epsilon)a_i+\epsilon^2$, then a sufficiently close rational perturbation. All finitely many comparisons are strict after the first step for small $\epsilon>0$, and $2g-2+\sum A_i>0$. Put $X_+=\overline{\mathcal M}_{g,A}$ and use the reduction $\rho:\overline B\to X_+$ (Hassett, Theorems 2.1 and 4.1). This uses no negative stability weights. It is the largest downward-closed collision rule with nonnegative merged turns $1-w(S)$, since $\max_{I\subseteq S}w(I)=a(S)$. The test $w(S)\le1$ alone would admit, for instance, weights $(1,1,-1)$ together but not the first two. For strictly positive $w_i$ the rule gives ordinary weighted stability, including equality at a wall.

On a weighted graph put $d_v=2g_v-2+k_v+\sum_{i\mapsto v}w_i$, with $k_v$ the number of node flags. As in Part I let $T_e=\log(r^2/|q_e|)$. Write
$$
 F(T)=\min_{d+D_\Gamma c\ge0}\sum_e T_ec_e^2,\qquad
 \mathcal F_\Gamma(\ell)=F(\ell/2),\qquad \ell_e=-\log|q_e|^2 . \tag{9}
$$
We often suppress $\Gamma$. The value is concave and homogeneous. Even with zero lengths a bounded box of flows suffices: reverse negative entries and cancel directed cycles before applying the cut bound of §1. This gives Lipschitz continuity. Zero-cost edges allow arbitrary redistribution of mass within their connected blocks, hence give graph contraction.

Reduction removes maximal light rational tails and their internal edges, not arbitrary deficient sides. A rational tree cut off at one point with $a(S)\le1$ is removed from the outside in; every descendant cut is again light. Conversely a rational component with two remaining node flags and any mark is stable, since all auxiliary weights are positive. The successive contractions thus remove exactly those trees. On an edge oriented into a removed side $S$, summing the final masses there gives the inflow minus $m_S=1-w(S)\ge0$. Setting every such flow to its lower bound makes the mass at each removed vertex zero, by subtracting descendant sums. This only increases the available mass at a retained parent. Every positive-length minimizer therefore uses exactly these values. Substitution gives the reduced degrees above and adds $\sum_{\rm removed} m_S^2T_S$ to the reduced cost. No area is forgotten. At the parent, even a flat one, the lost flag has precisely the merged parameter $1-w(S)$.

The contraction to the pulled-back weighted universal curve is an isomorphism off the contracted trees and their images, in particular near the smooth points used in the field tests. At each remaining node the new smoothing equation pulls back to the old one times a unit, since the contraction is an isomorphism there. Take the joint closure of the stable records of §2 and the weighted fields (length and the separate fiber differential of its logarithm) off nodes and marked groups. Over a stable record the weighted fields are uniquely determined, by identifying the relatively compact boxes through this isomorphism. The same subsequence and countable-box argument as in §2 gives a compact joint closure projecting bijectively to $\mathcal H_t$. This gives the continuous forgetful map onto the compact metrizable weighted field closure $\mathcal H_+$. No gluing choice at a merged point is needed.

Over a fixed weighted curve the fiber consists exactly of the closed image of the reduced minimizing flows modulo automorphisms. Necessity follows by taking a stable subsequence and using the calculation above; conversely expand each coincident group on its own fixed stable tail and plumb, choosing arbitrary additional diverging lengths on the removed edges. Bounded shifts from units do not affect the limit by §1. Over a smooth weighted curve this leaves a single hyperbolic metric with merged turns and area $2\pi V$, independently of rates within the groups.

If the split obstruction is absent, expansion to stable graphs gives single-valued flows. Conversely both two-edge witnesses of §4 survive with all marks distinct. The heavy ends of the chain remain heavy, its middle has two flags and a mark, and the deficient rational vertex of the parallel graph also has two flags and a mark. Its other vertex is stable even in genus one by $V>0$. The weighted chart is unchanged there. This proves $1\Leftrightarrow2$ of the five conditions. In the obstructed case the general ordered flags and a free split away from the exchange fixed point still give the vertex sheet of real dimension $2D-3$ with two-torus link. Thus $\mathcal H_+$ itself is not abstractly homeomorphic to a finite-type complex algebraic variety by §4.

If $g=0$ and some $w_i<0$, two disjoint $a$-heavy sets (sum greater than one on each) suffice for the obstruction: retain their positive labels, distribute any remaining positive labels between them and put all nonpositive labels in the middle. The converse follows from $a_i\ge w_i$. Each cut of a nodal weighted sphere has two heavy sides by summing stability on either side. Thus in the unobstructed high-angle case the genus is zero and $X_+$ consists entirely of smooth configurations.

#### 11. A continuous finite part at nodes and collisions

Work in a labelled chart of $X_+$, or of $\overline B$ without reduction. On the universal curve take a smooth background metric on the real combination
$$
 L=K_\pi+\sum_i w_iP_i .
$$
Use trivial weight in the log frame on the full node collars. The reference area $dR$ is cylindrical there; in a disc of moving marks it is a smooth strictly positive factor times $\prod_i|z-z_i|^{-2w_i}dx\,dy$. The background curvature $\theta$ vanishes on the collars. On each core, **including the filled marking discs**, its integral is exactly $d_v$. Indeed the flat unit frames at the seams fix the relative Chern number under transport: apply Stokes to the swept-out core, with zero curvature on its side. Compute on the central normalization. Exactness matters since the multiplier on a core can be unbounded.

Let $h$ be the log **length** ratio of the actual to the reference metric on a smooth fiber. With the Dirichlet pairing of §1 and $\mathcal D(h)=\mathcal D(h,h)$, put
$$
 P(h)=2\int h\theta-\mathcal D(h),\qquad
 J(h)=P(h)-\int e^{2h}dR/(2\pi).
$$
The change of area weight in (6.1) of the concentration result is $2h$, and $\int h\,dd^c(2h)=-\mathcal D(h)$. Thus $P$ is the change in a local half-square potential. The background term has a smooth local potential because its curvature vanishes near the nodes. The actual $h$ maximizes $J$ and $P(h)=J(h)+V$. Indeed $\theta+\Delta h\,dx\,dy/(2\pi)=e^{2h}dR/(2\pi)$; subtract the linear term from the exponential and use convexity. This works against all $W^{1,2}$ competitors of finite exponential integral: truncate the difference to a bounded function, use the weak equation, then pass to the limit. The truncated exponential is dominated by the sum of the endpoint exponentials. Bounded Sobolev tests follow by bounded smooth approximation and almost everywhere convergence for the area density. At a cusp the log ratio has finite energy and no point flux by §1. We need no smooth extension across a nonintegral cone of the factor left after removing its power.

Consider a sequence of interior curves tending to the central curve in this chart, with all nodal lengths diverging and flows tending to $b$. Put $M=d+D_\Gamma b$ and write $p_{vf}$ for the signed limiting parameters at node flags. On each component take the log ratio of the limiting metric (any fixed flat representative if $M_v=0$) to the limiting reference. On each node half-cylinder add $p_{vf}s$, with $s$ the depth from its seam. Call the resulting function $K_v$. It has finite energy on the filled normalization by §2: node powers have been removed, marking powers are in the reference, and the logarithm of log radius at a cusp has finite energy. Put
$$
 L_v(K)=\int_{\rm core} K\theta-\sum_{f\ \mathrm{node}}p_{vf}\,\overline K_f(0),
$$
with bars denoting circle means. With no restriction on the relative speeds of collisions and plumbing we claim
$$
 \boxed{\displaystyle P(h_j)-F(T_j)\longrightarrow
 \sum_v\big(2L_v(K_v)-\mathcal D(K_v)\big).} \tag{10}
$$
Constants on a flat piece do not matter since $L_v(1)=M_v$. A background potential, if included, is added at the corresponding base points on both sides.

**Splitting the functional.** Use the multipliers $u_v$, current masses $m_{v,j}$ and piecewise affine function $A$ of §1. Complementarity and the exact core integrals give
$$
 \sum_v d_v u_v=\sum_e T_ec_e^2=\mathcal D(A)=P(A),\qquad
 \mathcal D(A,k)=\sum_{e:v\to w}c_e(\bar k_{ve}-\bar k_{we}).
$$
For $k=h-A$ this yields the identity
$$
 J(h)-F(T)=2\sum_v L_{v,j}(k)-\mathcal D(k)-\int e^{2h}dR/(2\pi), \tag{11}
$$
where $L_{v,j}$ uses the current seam slopes and moving cores. The slopes are uniformly bounded by the cut estimate. There is no marking boundary term.

**Lower bound: moving singularities.** Fix a large depth $R$, take the family limit first and only then let $R$ grow. Use as trial $k$ the transported $K_v+\eta_v$ up to that depth, with $\eta_v=0$ on survivors and $-R^2$ on limiting flats. The flat translation contributes $-2R^2m_{v,j}\to0$ at fixed $R$. Use smooth core trivializations fixed in the chosen discs and collars. These are trial translations, not estimates of actual scales.

In a disc centered at a limiting group of marks take $r'=e^{-R}$ for **every** group, including singletons. Subtract from the trial $k$ the sum over the group of
$$
 g_i(z)=\log\left(1+\frac{\log^+(r'/|z-z_i|)}{R}\right).
$$
Each correction has energy $1/R$ by radial integration. Their sum has energy at most $n^2/R$ and $L^2$ norm tending to zero uniformly in the centers. Thus both the linear cost and the cross energy with the transported $K_v$ tend to zero, the latter by Cauchy–Schwarz; the translations do not enter that estimate.

Write $P_+=\sum w_i^+\le1$, $N=\sum(-w_i)^+$ in this group. Eventually all centers are in $|z|<r'/2$. On $|z|<2r'$ the negative weights supply a factor $O((r')^{2N})$. If $0<P_+<1$, the weighted arithmetic-geometric mean bounds the positive powers by a convex combination of $|z-z_i|^{-2P_+}$, giving integral $O((r')^{2(1-P_++N)})$ since $e^{2K_v}$ is bounded above. The same bound holds directly for $P_+=0$. For $P_+=1$ the potentially nonintegrable factor after correction is bounded by
$$
 C(r')^{2N}\sum_{w_i>0} w_i |z-z_i|^{-2}e^{-2g_i}.
$$
Each singular integral is $O(1+\int_0^\infty(1+s/R)^{-2}ds)=O(1+R)$. For $N>0$ use the gain $e^{-2NR}$. On a survivor with $P_+=1$ and $N=0$ the merged point is a cusp: $e^{2K_v}=O(R^{-2})$ throughout the disc about the **limiting** center. On $2r'\le |z|\le r_0$ the reference density factor is bounded by $C|z|^{-2(P_+-N)}$, and at fixed $R$ we have ordinary convergence on that annulus. Hence on survivors the limiting core areas are the desired ones as $R$ grows. On a flat critical core there need not be a cusp gain. Even there the entire disc costs $O((1+R)e^{-2R^2})$ after translation, since $u_v\le0$. On flat node strips the integral before translation grows at most exponentially in $R$ by the bounded slopes and the flat end description.

For instance, take $g=1$, $t=(1/2,1/2,2,0)$ and two rational vertices joined by parallel edges, the first three marks on one vertex. The degrees are $0,1$ and the flow is zero. Merging the first two marks gives a cylindrical end on the flat vertex. Sending $r'$ to zero independently at fixed $R$ would leave an annular cost of order $e^{-2R^2}\log(1/r')$. Even on a smooth curve, a cluster of signed weights $(1,-b)$ with $b>0$ has positive merged turn but the bare reference density at the moving cusp is not locally integrable. The moving cutoffs require no separation of the centers.

**Lower bound: middle cylinders.** Interpolate the two endpoint means of $k$ linearly on the remaining middle interval. Add the endpoint oscillations with cutoffs in unit strips and subtract $\log(1+\sigma/R)$ with $\sigma$ the distance to the nearer cut. At fixed $R$ the interpolation energy tends to zero. The added radial energy is $O(1/R)$ and the oscillation costs tend to zero as $R\to\infty$ by vanishing of the limiting end oscillations in $C^1$ (§§1–2). At the cuts the trial log lengths $A+k$ have limsup at most $C-\log R$: on a survivor use the actual end at depth $R$, with $u_v=0$ eventually, and on a flat use $A\le0$ and the translation. The affine part of the total log length is bounded by its endpoint values, up to bounded oscillations. The middle area therefore costs at most
$$
 C R^{-2}\int_0^\infty(1+s/R)^{-2}ds=O(1/R).
$$
On survivor strips at fixed depth $A\to-p_{vf}s$. This accounts for the remaining limiting area. Maximality now gives a lower bound for (11) by the right side of (10) minus $\sum_v M_v=V$.

**Upper bound.** For the maximizer take a mean $a_{v,j}$ of $k$ on a fixed small core disc off special points and put $E_j=\mathcal D(k)$. Uniform trace and Poincaré estimates give
$$
 \sum_v L_{v,j}(k)=\sum_v m_{v,j}a_{v,j}+O(\sqrt{E_j}).
$$
A positive $m_{v,j}$ forces $u_v=0$, so this disc mean is a mean of $h$, bounded above by Jensen and the total area. Otherwise the product is zero. The lower bound and (11) thus give $E_j\le C+C\sqrt{E_j}$. On fixed enlarged cores subtract $a_{v,j}$ only on limiting flats; survivor means have finite limits by component convergence. The normalized functions are weakly precompact in $W^{1,2}$, including on marking discs. Field convergence off special points and the slopes of $A$ identify every weak limit there as $K_v$ with the chosen mean normalization on flats, hence identify it almost everywhere on the filled cores. The curvature integrals and seam means converge by weak convergence and smooth core transport. Discarded mean terms on limiting flats have nonpositive limsup since $m_{v,j}\to0$; no lower bound on these means is needed. Lower semicontinuity of energy on disjoint enlarged cores and then exhaustion give the upper bound for $P-F$, since the true area term in (11) is $V$. This proves (10).

**Continuity at shallower strata.** In a fixed chart some lengths may stay finite and converge to positive limits. Contract just those edges. On the contracted feasible set write $G_j$ for the retained-edge quadratic cost and $B_j$ for the least finite-edge cost of completing a retained flow. The lift cost is jointly continuous in the feasible retained flow and the finite positive lengths. Indeed perturb a minimizing lift in each contracted block by adjusting its nonnegative final mass vector to the new total by scaling, or distribute a new total tending to zero arbitrarily if the old total was zero. Correct the small balance errors on a spanning tree. This gives upper semicontinuity; coercivity gives lower semicontinuity. In particular lift costs stay bounded on bounded retained flows here.

Let $x_j$ minimize $G_j+B_j$ and $y_j$ minimize $G_j$. For a nonempty retained set the variational inequality at $y_j$ and the two minima give
$$
\begin{aligned}
 (\min_{\rm ret}T_{e,j})\|x_j-y_j\|^2
 &\le G_j(x_j)-G_j(y_j)\le B_j(y_j)-B_j(x_j),\\
 B_j(x_j)&\le F(T_j)-G_j(y_j)\le B_j(y_j).
\end{aligned}
$$
Thus $x_j-y_j\to0$ and the additional cost to subtract tends to the lift cost at the limiting retained flow, not necessarily zero. With no retained edges the entire cost is continuous. Apply (10) in the smaller plumbing chart. Changes of retained lengths with limits $\Delta_e$ change $F$ by $\sum b_e^2\Delta_e+o(1)$ by testing both minimizers; the shifts from plumbing units have this form. Smooth changes of background add continuous terms by the change-of-weight formula: the vertical curvature of a smooth metric in a collar is bounded in cylinder coordinates by $C(e^{-2s}+e^{-2(T-s)})$, by writing it in the two plumbing coordinates. Away from collars use smooth convergence. This gives a unique interior limit at each field point, also for subtraction of $\mathcal F(\ell)$ instead of $F(T)$. For convergence between boundary points approximate each by an interior point close both in the field metric and in the just-defined scalar value.

**Separation of records.** Fix the **same total local potential** and vary only the cost subtracted. Independent constant shifts $\Delta_e$ in the diverging $T_e$ change the finite part by $-\sum b_e^2\Delta_e$; if the background is re-adapted one must account for its continuous change of potential. This recovers all the labelled squares. Two distinct limiting flows $b,b'$ cannot have equal squares: if $c_j\to b$ are minimizers, $c_j+(b'-b)/2$ is feasible eventually. At an active constraint at $b$ the change can only relax it; every other constraint has slack at the midpoint. On each changed edge the absolute value strictly decreases, a contradiction. Take the simultaneous orbit on a coarse chart. This separates the records over the given curve, not phases, relative flat scales or the stable expansions forgotten by reduction. For example, in §14 with $a=1$ and $b_1=b_2=1/5$, moving both labels into a fixed point can leave a four-pointed stable tail of varying cross-ratio, invisible on the weighted smooth curve.

#### 12. The current and its degree-two trace

**Calibration at the cusps.** Put $\Omega_*=\Omega_{\mathbf0}$. On $B$ one has the one-sided Hermitian inequality
$$
 \Omega_t\le\Omega_* . \tag{12}
$$
We verify the constant in the convention of Lemma 6.1 of the concentration result. For a tangent to a base disc use a lift that is a product near the marks, with Beltrami coefficient $b$. Write $dA=e^\phi dx\,dy$, $d\mu=\rho\,dx\,dy=dA/(2\pi V)$, $c_0=\pi V$ and $A_b=\partial_z b+(\partial_z\log\rho)b$. Formula (6.3) bounds the coefficient of $\mathrm i\,ds\wedge d\bar s$ by $(4\pi^2)^{-1}\int|b|^2dA$. More precisely one subtracts from this bound
$$
 \frac{V}{2\pi}\left(\int |f|^2d\mu+c_0^{-1}\|g\|_2^2\right),\qquad
 g=\bar\partial f-A_b,\qquad \partial_z g=c_0\rho f,
$$
where $f$ is the logarithmic variation of area and the squared norm of a $(0,1)$-form is integrated in Euclidean coordinates.

For the all-cusp metric take the harmonic representative $b_*=e^{-\phi_*}\bar q$ given by the cusp pairing with integrable quadratic differentials. The pairing is nonsingular by positivity on this finite-dimensional space. Then $A_{b_*}=0$ and $b_*=O(r|\log r|^2)$ near a cusp. Cut it off on annuli of radii $r,2r$ and correct its pairings with a basis of quadratic differentials by fixed smooth tensors supported away from the marks. Such tensors span the dual by separation and the correction coefficients tend to zero. Thus $b_j\to b_*$ in cusp $L^2$ and $A_{b_j}\to0$ in Euclidean $L^2$ for the cusp metric: the squared cutoff error in the latter norm is $O(r^2|\log r|^4)$. The lifts may be taken product in suitable marked coordinates. By the pointed Dolbeault description their difference from a product lift is holomorphic near each mark on the central fiber and vanishes there; absorb its coefficient $\xi(z)$ by the coordinate $z-s\xi(z)$ to first order and extend the lift as a product there.

For these lifts test the equation for $g$ against $\bar f$ as in Lemma 6.1:
$$
 \|g\|_2^2+c_0\int |f|^2d\mu
 =-\operatorname{Re}\langle g,A_{b_j}\rangle\le\|g\|_2\|A_{b_j}\|_2 .
$$
The subtracted cost tends to zero for the all-cusp metric. Thus the coefficient of $\Omega_*$ is exactly $(4\pi^2)^{-1}\int|b_*|^2dA_*$. For $t$ use only the upper bound on the same lifts and $dA_t\le dA_*$ by Schwarz comparison with the complete punctured metric. This proves (12), not positivity of $\Omega_t$.

**Global weights.** Let $X$ for now be the stable space or $X_+$. Write
$$
 \delta_X=\tfrac12\pi_*c_1(K_\pi+\textstyle\sum w_i P_i)^2.
$$
Use **the signed weights also at coincident sections**. Choose a smooth representative $\sigma_t$ of $\delta_X$ and a function $\Psi_t$ on $B$ such that
$$
 \Omega_t=\sigma_t+dd^c\Psi_t,\qquad
 \Psi_t=\mathcal F(\ell)+O(1). \tag{13}
$$
The finite part is as in §11 up to continuous terms and the indicated shifts. For precision, start with a global smooth background on the universal curve. Its half-square pushforward has local continuous potentials: change to the adapted background, whose square pushes forward smoothly, using the smooth difference-of-squares formula, valid as currents by fiber integration. The integral of the smooth weight change against smooth curvatures is continuous by the collar estimate in §11. Differences of local potentials are pluriharmonic distributions and hence smooth. Subtract $dd^c$ of their partition-of-unity average to obtain $\sigma_t$, and include the average in $\Psi_t$. The same calculation shows that in adapted charts a local potential for the interior form is $P(h)$ plus a smooth local potential of the background square. This construction only uses real linear combinations of ordinary line bundles. Equation (10) proves (13), including local boundedness of the error by the subsequence test. For the stable all-cusp metric $\mathcal F=0$ and the potentials are continuous plurisubharmonic extensions (removable across the divisor).

**Stable space and pullbacks.** Let $f:Y\to\overline B$ be a smooth modification or a smooth proper generically finite cover with simple normal crossings inverse boundary. At a boundary divisor $D_i$ take the vector $N_i$ of orders of the smoothing parameters and put
$$
 r_i=\mathcal F(N_i),\qquad R_Y=\sum r_i D_i .
$$
Zero lengths mean contraction. This is intrinsic: near a crossing $q_e$ is a unit times a monomial in the local boundary parameters $z_i$, and deleting edges not vanishing generically gives the same rule. Put $l_i=-\log|z_i|^2$. Concavity and homogeneity give $\mathcal F(\sum l_iN_i)\ge\sum l_i r_i$; units cost $O(1)$. A local potential of the positive difference $f^*(\Omega_*-\Omega_t)$ from (12) is $-\mathcal F(\sum l_iN_i)+O(1)$, including smooth terms. **Subtract** $\sum r_i\log|z_i|^2$. The result is plurisubharmonic on the complement and bounded above across the boundary. Extend it plurisubharmonically. It is bounded on both sides locally along a single branch away from crossings. Its curvature has no mass on that branch: normally, bounded subharmonic slices have no logarithmic atom; tangentially, integrate by parts with a shrinking normal cutoff independent of those directions. Positivity controls mixed coefficients. A positive closed $(1,1)$ current does not charge analytic subsets of codimension at least two: for instance its trace mass in balls is locally $O(r^{2D-2})$ by the Lelong monotonicity formula, and those subsets have zero Hausdorff measure in that dimension. Thus this gives the zero extension of the positive difference. In passing from distributional curvature to zero extension the difference loses the divisorial terms. Subtract it from the continuous-potential cusp current: the trace for $\Omega_t$ gains those terms. Thus
$$
 [f^*\Omega_t]^0= f^*\delta_{\overline B}+[R_Y],\qquad
 (f^*\Omega_t)^0=f^*\sigma_t+dd^c(\Psi_t\circ f)+\sum r_i[D_i]. \tag{14}
$$
Here the last brackets denote integration currents. This is a statement about extending the form on the open set, not formal pullback of a singular current. One may also use labelled normal-crossing charts if the boundary self-intersects.

**Weighted space.** The analogous formula holds on $X_+$, with $r_i$ computed from its one-node graphs and zero correction on collision divisors. To check it, take the local potential from (13) on $X_+$ back to the stable family. By §10 it differs from the corresponding stable local potential by
$$
      +\sum_{\mathrm{removed}\ e}(m_{S_e}^2/2)\log|q_e|^2+O(1).
$$
After removal of these logarithms the difference is bounded pluriharmonic off the stable boundary, hence extends pluriharmonically (by the transverse removable-singularity theorem, or successive disc means). Thus its distributional derivative upstairs is known by (14); the added logarithms cancel the negative divisor terms in the distributional derivative of the stable potential for precisely the removed edges. Push down by $\rho$. Integration of the composed locally integrable function against pulled-back top test forms gives the original function downstairs by change of variables; the zero extension pushes to the zero extension, since no mass was put on the boundary. A divisor not removed maps generically isomorphically to its node divisor. This proves the assertion, including at a codimension-one collision, not just off the multiple diagonals. We did not need continuity of the all-cusp potential on the weighted quotient.

At a point of either base whose graph has a length-independent minimizer, (9) is linear and (10) gives a continuous potential after addition of the divisor logarithms of (14), since the linear part is $\sum r_i\ell_i$. Indeed contractions still have a simultaneous edgewise minimum (remaining cuts are unchanged, and a non-bridge remains a non-bridge or a loop). In particular, summing masses on contracted blocks shows feasibility of the same remaining choices, and the local field closure has a single point over every nearby base point. On smooth configurations this is the ordinary half-square potential of the merged metric: the sections in a coincident group add in $L$ and the same is true in the reference area. Restriction by continuous potentials along a fixed coincidence stratum therefore gives exactly the form for the merged turns by (6.1) of the concentration result and the interior identification for the merged family. Here restriction means applying $dd^c$ after restricting the potentials; no assertion of smooth transversal extension is made.

Conversely a genuinely nonlinear $\mathcal F$ at a point cannot be removed there by a locally bounded potential on that chart. On the complement of nodes and collisions the difference from a putative bounded potential is pluriharmonic of at most logarithmic growth by (13). Away from nodes it extends across the collisions by boundedness; it then has only constant multiples of the individual $\log|q_e|^2$ as possible singular terms. Indeed the residues of its closed holomorphic $\partial$-differential are constant by integration on homologous circles. The punctured-disc harmonic expansion rules out higher singular modes; after subtracting the logarithms extend the differential over crossings by Hartogs and take a local primitive. Testing all positive integral orders and using homogeneity and continuity would force linearity. The collision coordinates can be kept off their diagonals for these tests, or one can use the extension across them and the same uniform logarithmic bound. Linearity is equivalent to a common minimizer, by evaluating the supporting linear cost of a minimizer at an interior length vector.

#### 13. The curve obstruction on arbitrary algebraic compactifications

For a stable family $f:C\to\overline B$ on a smooth complete curve generically in $B$, one has
$$
 \int_{f^{-1}B} f^*\Omega_t=\deg_C f^*\delta_{\overline B}
 +\sum_{x\notin f^{-1}B}\mathcal F_{\Gamma_x}(h_x),\qquad
 h_{xe}=\operatorname{ord}_x(q_e). \tag{15}
$$
All orders are taken on the smooth source in lifted node coordinates, not invariant coarse coordinates. This includes nontransverse families. On a punctured disc at $x$, (13) gives $\Psi_t\circ f=\mathcal F(h_x)\log(1/|z|^2)+O(1)$. A potential of the positive difference from (12), less $\mathcal F(h_x)\log|z|^2$, is bounded subharmonic. Its extension has finite mass near the puncture and no atom. The cusp term has continuous potential. The two positive measures give absolute integrability; $dd^c(\Psi_t\circ f)$ on the compact curve has atom $-\mathcal F(h_x)$ at $x$. Stokes gives (15) with the **plus** sign, without restricting an ambient zero extension as a distribution.

In the absence of a split obstruction the one-edge corrections add. By (14) the stable trace has exactly the degrees (15), and by §9 its coarse class works for all the curve maps of condition 3. Section 12 also gives continuous local potentials on $X_+$ in this case, hence condition 4 on a common resolution.

**A free sector.** Suppose there is a split obstruction. Use the two-edge witness of §§4 and 10, with stratum $S$ of codimension two. For a demand $m>0$ at the deficient vertex, on a nonempty open sector of lengths the optimal incoming pair and cost are
$$
 \left(\frac{m y}{x+y},\frac{m x}{x+y}\right),\qquad
 \mathcal F(x,y)=\frac{m^2xy}{2(x+y)} . \tag{16}
$$
For a chain take the open interval of splits for which neither supplier is exhausted; their sum of degrees exceeds $m$. For parallel edges take all positive directions.

Let $X$ be **any** proper finite-type complex algebraic space with the prescribed open $M_{g,n}$. Take the projective scheme cover of the stable stack from §9, close the graph of its interior map to $X$, apply Chow's lemma and resolve the pair. This gives a smooth projective scheme $Y$ with simple normal crossings inverse boundary and maps $f:Y\to\overline B$, $p:Y\to X$. The inverse interiors agree: over either interior the ordinary coarse graph is closed there by separatedness of the other target. Further domination preserves this property. No map from $X$ to the stable space is required. We use projective resolution and principalization in characteristic zero (Bierstone–Milman, Theorems 1.6 and 1.10); the canonical constructions agree in local charts.

Choose $s$ general in $S$, avoiding images of triple intersections and the proper intersections with $S$ of images of closed double strata not dominating it. Lift a sequence of smoothings approaching $s$ with irrational length ratio in (16) and take a cluster point upstairs by properness. This sequence need not be an algebraic arc. In labelled charts the two squared-log lengths equal $\sum l_iN_i+O(1)$. Each column through the point is nonzero since the inverse boundary is exactly the union of these branches. Dividing by the sum of the target lengths gives a limiting convex combination of the columns normalized by their coordinate sums. There are at most two columns. A single column, proportional columns or a zero coefficient in a two-column combination would give a rational ratio. Thus we have a double locus $W$ with independent columns whose cone meets the free sector in its interior. Both smoothing functions vanish on $W$, so locally it lies over the two-node stratum and its closure dominates the closure of $S$ by the general-point choice. A subsequential branch permutation does not affect this argument. In particular
$$
 J_{12}=\mathcal F(N_1+N_2)-\mathcal F(N_1)-\mathcal F(N_2)>0 . \tag{17}
$$
Equality would force a minimizer of the sum to minimize both endpoint costs, even at zero coordinates. This would make the cost linear throughout the cone, contrary to (16) on an open subcone. Neither endpoint need be free.

**Two curves of the same class.** For a complete intersection $C$ generically in the common interior put $a_i(x)=\operatorname{ord}_x(D_i|_C)$. The excess of (15) over $\deg_C(f^*\delta_{\overline B}+[R_Y])$ is
$$
 \sum_x\left[\mathcal F_{\Gamma_{f(x)}}\Big(\sum_i a_i(x)N_i\Big)-\sum_i a_i(x)r_i\right],
$$
where the sum runs over boundary contacts. Single-branch terms vanish by homogeneity, regardless of ramification of $f$.

Take a general point of $W$. High multiples of a very ample bundle separate first jets there and are base-point free away from it even with these jets imposed. Choose $D-1$ independent linear parts whose common kernel lies in neither branch tangent hyperplane. Bertini off the point, also on the smooth boundary strata, gives a smooth complete-intersection curve transverse to both branches there, otherwise transverse to the boundary and avoiding all other points of the multiple loci by dimension. Compare it with a general smooth complete intersection of the same multidegree avoiding every double locus. For $D=2$ take a single divisor in each case. The first excess is $J_{12}$ from the combined order $N_1+N_2$, the second zero. These curves are homologous on $Y$, hence pair equally with **every** $p^*\alpha$ for $\alpha\in H^2(X,\mathbb R)$. Their maps to $X$ already have stable lifts. There is no division of the jump by a graph automorphism order. This contradicts condition 3 even for this restricted family of tests.

For condition 4 take the common source also dominating the asserted resolution, by closing the corresponding graph and resolving again. A bounded potential composes on the inverse interior. On one neighborhood of the double point, the pluriharmonic difference argument of §12 forces the two generic logarithmic residues along the single branches. Those cannot account for the additional coefficient (17) on a diagonal disc of orders $(1,1)$. This rules out condition 4 and proves the equivalence of conditions 1–4. This reasoning does not treat a cohomology class on a singular $X$ as a current with pullback.

#### 14. A high-angle family on a collision quotient

Take genus zero and signed weights $(1,1,a,-b_1,\ldots,-b_r)$, $0<a\le1$, $b_j>0$, $\sum b_j<a$. The turns are $(0,0,1-a,1+b_1,\ldots,1+b_r)$ and $V=a-\sum b_j$. No two disjoint sets are $a_i$-heavy. The three positive labels must be distinct; fix them at $0,1,\infty$. All others range freely, across one another and these three points. Thus $X_+=(\mathbb P^1)^r$, with trivial stabilizers. Every limit is a genuine hyperbolic sphere with the labels retained at coincidence, including collisions of positive weight sum exactly one.

On the product universal curve write $H$ for the fiber hyperplane and $H_j$ for the base hyperplanes. The $j$th moving graph has class $H+H_j$, so $c_1(L)=VH-\sum b_j H_j$. With $H^2=H_j^2=0$ and no node corrections, the half-square and the power identity in §15 give
$$
 [\Omega_t]^0_{X_+}=-V\sum b_j H_j,\qquad
 \int_B \Omega_t^r/r!=(-1)^r V^r\prod_j b_j . \tag{18}
$$
Here $0<b_j<1$ for every $j$ and there are no positive integral turns. The interior signature formula gives $(0,r,0)$, so one can also compute the integral using the continuous potentials of $-\Omega_t$, plurisubharmonic by removability. Their products represent cup products and give no mass to the diagonals by the continuous-weight rule following (6.3). Neither calculation asserts a smooth symplectic extension across the diagonals.

#### 15. Zero-extended powers on modifications

Let $f:Y\to\overline B$ be a smooth projective modification unchanged over $B$, or a smooth projective generically finite cover, with simple normal crossings inverse boundary. Set $U=f^{-1}B$. We may also work with local normal crossings and branch permutations on the stable orbifold. For $k\ge1$ put $t_i^{[k]}=\lfloor kt_i\rfloor/k$ and use the corresponding $d^{[k]}$. On $Y$ principalize the pullback of the boundary ideal
$$
 \mathfrak a_k=\left(\prod_e q_e^{j_e^2}\ \bigg|\ j\in\mathbb Z^{E(\Gamma)},\quad
 k d^{[k]}+D_\Gamma j\ge0\right).
$$
This is rounding for the graph constraints, not an order prescription for finite-area differentials. Let $\nu_k:Y_k\to Y$ be a smooth principalization unchanged on $U$, with divisor divided by $2k^2$ denoted by $Z_k$. For $0\le d\le D$ the interior powers have locally integrable coefficients, their zero extensions are closed and
$$
 \boxed{\displaystyle B_{d,Y}=[(f^*\Omega_t)^d]^0_Y=\lim_{k\to\infty}
 (\nu_k)_*\big((f\nu_k)^*\delta_{\overline B}+[Z_k]\big)^d .} \tag{19}
$$
The error on each fixed smooth closed test is $O_Y(1/k)$ with a test-dependent constant. We prove this on the chosen model: convergence on tests downstairs would not allow pullback of an $L^1$ limit or of a zero extension. Nor is (19) a convergence assertion for pulled-back flat-area currents.

**Positive forms on the fixed source.** Use a smooth Kähler form $H$ on $Y$. For an orbifold with projective coarse space, the pulled-back Fubini–Study form need not itself be positive definite. In a centered linear chart its kernel at the center is the complement orthogonal to the stabilizer-fixed directions, since invariant linear forms separate the latter. To correct it, build a smooth potential with $dd^c$ positive on unit kernel vectors, descending in stabilizer order. The set of these vectors over orders at least a given integer is compact. At each step the remaining bad vectors form a compact set over points of exactly the current order. Cover their projections by finitely many centered charts. Add the squared distance to the fixed subspace multiplied by invariant nonnegative cutoffs equal to one on smaller covering sets. All points of this order in each chart lie on that subspace, so the additions have semipositive Hessian there, positive on kernel vectors where the cutoff is one. No higher orders occur in the charts. A sufficiently small common multiple of the final correction gives positivity by compactness of the unit tangent bundle.

Suppress pullbacks from $\overline B$. For $L$ sufficiently large set on $U$
$$
 \begin{aligned}
 P&=LH+\Omega_*-\Omega_t=\tau+dd^c\psi,&
 \tau&=LH+\sigma_*-\sigma_t,\quad \psi=\Psi_*-\Psi_t,\\
 Q_k&=\tau+dd^c\lambda_k,&
 R&=LH+\Omega_*=\tau_R+dd^c\Psi_*,\quad \tau_R=LH+\sigma_* .
 \end{aligned}
$$
Here $P$ denotes a form, not the fiber functional of §11. Use the integral-flow estimates (4.3)–(4.5) and the glued mesh weight (4.6) with $M=2k^2$. Namely $\lambda_k=-F_k(\ell)+O_k(1)$, where $F_k(\ell)$ is the minimum of $\tfrac12\sum_e\ell_e(j_e/k)^2$ with the rounded integral constraints above. We have $|F_k-\mathcal F|\le(C/k)\sum\ell_e$ and the curvature of $\lambda_k$ is bounded below uniformly by a fixed negative multiple of a Kähler form on the stable space. By (12) and compactness all three forms and their smooth references dominate $H$ on $U$ after increasing $L$. These lower bounds are on the **fixed** $Y$.

On $Y_k$ write the pulled-back local generators as $s a_j$ where $s$ generates the entire pulled-back ideal. On each contributing chart the $a_j$ have no common zero. In (4.6) the exponential of $2k^2$ times the glued weight is a sum of squared monomials with smooth positive factors and square cutoffs. At each point some cutoff is one. Hence locally
$$
 \exp(2k^2\lambda_k\circ f\circ\nu_k)=|s|^2 B_k,\qquad B_k>0\ \text{smooth},
$$
where $\lambda_k$ inside the composition denotes the original stable weight. This needs neither flatness of $f$ nor a map to a preselected principalization upstairs. Removing the divisor leaves smooth curvature in class $-[Z_k]$ for the weight. After adding $\nu_k^*\tau$ the smooth remainder of $Q_k$ is semipositive by continuity from the dense open, in class $\nu_k^*[\tau]-[Z_k]$.

Let $h=\log\|s_{\partial Y}\|^2\le0$ for the reduced boundary with a smooth norm. On $U$, $dd^c h$ extends smoothly, bounded by $CH$ in either sign. Formula (13) and the mesh estimates give
$$
 \psi\le C,\qquad |\Psi_*|\le C,\qquad
 |\psi-\lambda_k|\le C_k+(C/k)(-h). \tag{20}
$$
Indeed $\sum\ell_e\le C(1-h)$ by monomialization on the fixed model. The weights $\lambda_k$ are bounded above for each $k$; we need no uniform bound on additive constants.

**Comparison and masses.** Let two smooth positive forms on $U$ have the same smooth reference and potentials $u,v$ with $u-v\to+\infty$ at the boundary. The integral of the first against any smooth positive closed complementary product $W$ on $U$ is at least that of the second. Replace $u$ by a smooth convex regularized maximum of $u-M$ and $v$, equal to the larger entry outside a unit transition. Positivity is preserved and the difference from $u-M$ has compact support, so Stokes preserves the first integral. On every compact subset of $U$ the maximum equals $v$ eventually. Exhaust and use positivity. Only the upper integral needs to be finite.

For $S=\tau_u+dd^c u\ge H$ with $u$ bounded above, take a fixed small $\epsilon>0$ so $-H/2\le\epsilon dd^c h\le H/2$ on $U$. Compare $0$ with $u+\epsilon h$ for the same reference:
$$
 \tfrac12\int_U S\wedge W\le\int_U(S + \epsilon dd^c h)\wedge W
 \le\int_U\tau_u\wedge W\le C\int_U H\wedge W .
$$
Induction from smooth factors gives finite, uniformly bounded masses for all mixed products in the fixed degrees against powers of $H$, including factors $Q_k$.

**Closedness after extension by zero.** It suffices to treat the positive products below top degree; top-degree currents are already closed. Locally let $s$ cut out the boundary with $|s|<1$, and take $\chi_j=\chi(j^{-1}\log|s|^2)$ for a nonnegative smooth convex increasing function zero below $-1$ with $\chi(0)=1$. For a positive closed product $T$ of finite mass the integrals of $i\partial\chi_j\wedge\bar\partial\chi_j$ against $T$ and complementary Euclidean powers are bounded on smaller balls: dominate by a constant times $dd^c\chi_j^2$, move derivatives to a compact cutoff. Cauchy–Schwarz controls the differentiated cutoff term on a small boundary neighborhood by the square root of its $T$-mass, arbitrarily small. Away from the boundary the derivatives tend uniformly to zero on compacta. Testing $d(\chi_j T)$ proves the assertion, and signed products follow by expansion.

**Closed tests.** In (20) choose $\epsilon_k=(C+1)/k$. Both $\psi-(\lambda_k+\epsilon_k h)$ and $\lambda_k-(\psi+\epsilon_k h)$ tend to $+\infty$ at the boundary. For large $k$ the perturbed forms remain positive and the two comparisons give
$$
 \left|\int_U(P-Q_k)\wedge W\right|\le C'\epsilon_k\int_U H\wedge W .
$$
For a real smooth closed test $\eta$ of degree $2j$ apply the inequalities separately with $CH^j+\eta$ and $CH^j$ among the factors, choosing $C$ large. Only the $(j,j)$ component needs to be weakly positive, but use the **full closed form** in Stokes. Treat the imaginary part likewise. The uniform mass bounds control the telescoping sum even with other factors depending on $k$. Likewise $R$ can be replaced by $\tau_R$ at zero cost using arbitrarily small $\epsilon$ in both directions since $\Psi_*$ is bounded. Expand $(R-P)^d$. The resulting smooth computation on $Y_k$ uses
$$
 \big(\nu_k^*([\tau_R]-[\tau])+[Z_k]\big)^d
 =\big((f\nu_k)^*\delta_{\overline B}+[Z_k]\big)^d .
$$
The omitted analytic set has zero mass for smooth top forms there. This proves (19), including the sign and the rate.

**When the flow is single-valued.** If there is no split obstruction, $\psi+\sum r_i l_i$ is bounded by linearity. Remove the divisorial logarithms using smooth defining norms: $\psi-\sum r_i\log\|s_i\|^2$ is bounded and now has smooth reference in class $[\tau]-[R_Y]$. Increase $L$ if needed. The same comparison with arbitrarily small $\epsilon$ gives
$$
 B_{d,Y}=(f^*\delta_{\overline B}+[R_Y])^d . \tag{21}
$$
This applies on the stable orbifold itself; for permuted local branches take the global divisor and its norm. On $X_+$ the corrected current has continuous potentials by §12. Write it using (13)–(14) as a smooth representative plus $dd^c$ of the global continuous corrected weight, using norms on node divisors. Pull this expression back to $\overline B$. The local continuous potentials so obtained differ from the corrected stable potentials by pluriharmonic functions on the interior, hence across the boundary by removability. Thus the weighted trace pulls back to the stable trace. Push (21) down by $\rho$ and use the projection formula: the zero extension pushes to the zero extension since no boundary mass was inserted. This proves the equality of all powers on $X_+$ without multiplying arbitrary differences of continuous potentials there. In particular condition 1 implies condition 5.

#### 16. Pushforward and the square obstruction

**Common sources.** Let $X$ be any smooth proper algebraic orbifold with finite stabilizers, prescribed interior $B$ and projective coarse space. Write $\Theta_X=[\Omega_t]^0_X$, $B_{d,X}=[\Omega_t^d]^0_X$ and, for $D\ge2$, $\Delta_X=\Theta_X^2-B_{2,X}$. We first justify these extensions and the comparison with §15.

Take the integral reduced closure of the graph image of the interior in $X\times\overline B$. Its coarse image lies in the ordinary graph closure; as in §13 the two inverse interiors agree. The coarse map of the closed substack to the product of coarse spaces is proper and quasi-finite, hence finite. One can resolve the pair in orbifold charts. We describe also how to take a smooth projective **scheme** source, without assuming a global quotient presentation of $X$ or that taking the graph image preserves inertia.

Normalize the graph stack. Its coarse space $T$ is normal, as is seen locally by finite invariants. Choose finitely many separated normal integral étale scheme charts $U_i$ jointly covering the stack. They are quasi-finite and separated over $T$, so by Zariski's main theorem each is open in the normalization of $T$ in its function field. Take a finite Galois extension of $\mathbb C(T)$ containing these fields and large enough to identify the generic objects from all their embeddings with one chosen object. This is possible since there are finitely many embeddings and their Isom spaces are finite and geometrically nonempty. On the normalization $T'$ in this extension, inverse images of the $U_i$ under all embeddings cover: the finite maps to the intermediate normalizations are surjective and the Galois group acts transitively on each geometric fiber over $T$. The maps from these opens to the stack glue. Indeed the generic identifications extend uniquely over overlaps by finiteness of the diagonal and normality, and satisfy the cocycle condition by density. Now use Chow's lemma if needed and projective log resolution. This yields maps
$$
 p:Y\to X,\qquad f:Y\to\overline B
$$
of finite generic degree with the same inverse boundary, simple normal crossings on $Y$. The pulled-back forms agree on the dense open of constant generic inertia, hence throughout the common inverse interior by smoothness.

Put $e=\deg p$ in the stack integration convention. For every $d$ the proper pushforward of the zero extension on $Y$ divided by $e$ agrees with the open current on $X$ by change of variables, including for ramification in the interior. It has order zero and charges no boundary since the inverse boundary was not charged upstairs. Thus the powers on $X$ have locally integrable coefficients and closed zero extensions, independent of the source, and
$$
\begin{aligned}
 e(\Omega_t^d)^0_X&=p_*\big(\big((f^*\Omega_t)^d\big)^0_Y\big),\qquad eB_{d,X}=p_*B_{d,Y},\\
 e\Theta_X&=p_*\Theta_Y,\qquad
 e\Delta_X=p_*\Delta_Y-p_*\big(\Theta_Y-p^*\Theta_X\big)^2 . \tag{22}
\end{aligned}
$$
Indeed $E=\Theta_Y-p^*\Theta_X$ satisfies $p_*E=0$ and $p_*E^2=p_*\Theta_Y^2-e\Theta_X^2$ by the projection formula. The last equality in (22) is not an inequality between pointwise squares. Applying (19) with pulled-back closed tests gives the full mesh pushforward and rate in the statement.

**The coefficients on a source over the stable space.** At a general point of an irreducible double stratum $W$ of the inverse boundary on $Y$ use the two order columns $N_1,N_2$ of §12 in the graph at its image. Put
$$
\begin{aligned}
 u_i(c)&=\tfrac12\sum_e (N_i)_e c_e^2,\qquad r_i=\min_{d+D_\Gamma c\ge0}u_i(c),\\
 \mathcal P_W&=\{x\in\mathbb R_+^2:\ \exists c,\ d+D_\Gamma c\ge0,\quad x_i\ge u_i(c)-r_i\ (i=1,2)\}.
\end{aligned}
$$
Here $\mathbb R_+=[0,\infty)$. This is a closed convex upper set by convexity and the uniform box obtained by cancelling directed cycles. It meets both axes at bounded distances. The class is
$$
 \boxed{\displaystyle \Delta_Y=\sum_W 2\,\operatorname{area}(\mathbb R_+^2\setminus\mathcal P_W)\,[W].} \tag{23}
$$
Take closures and orbifold cycle classes, including for locally split branches of a self-intersection. A coefficient is positive precisely when the two costs have no simultaneous minimizer, equivalently when the jump (17) is positive.

To prove this, put $R_{k,Y}=(\nu_k)_*Z_k$. Its finitely many coefficients are the mesh minima on the columns and converge to those of $R_Y$ by (4.4) of the integral-flow estimate. For $D'_k=Z_k-\nu_k^*R_{k,Y}$ we have $\nu_{k*}D'_k=0$, killing the cross term. Expanding (19) in degree two and using (14) therefore gives
$$
 \Delta_Y=\lim_k -(\nu_k)_*(D'_k)^2 . \tag{24}
$$

**Localization on the support.** Let $S_k$ be the cosupport of the ideal after extraction of its divisorial factors. The residual monomial ideal is trivial off multiple crossings. To compute individual coefficients take the residual intersection first **on $S_k$**:
$$
 - (\nu_k|_{|D'_k|})_*\big(c_1(\mathcal O(D'_k))\cap [D'_k]\big).
$$
Use rational divisors, or clear denominators and divide by $(2k^2)^2$. This is a cycle of dimension $D-2$ on a support of dimension at most $D-2$; components of smaller image dimension contribute zero. Its class pushed to $Y$ is the negative square in (24). The coefficient over $W$ is the negative degree of the divisor line on the weighted exceptional curves over its generic point. A common refinement does not change it by the projection formula on the support. Thus one may compute in the regular transverse surface after splitting branches étale locally. This does not infer coefficients by restricting a global cohomology class to an open bidisc.

There the ideal has two-variable monomial generators, since units do not affect the ideal. Its scaled Newton polygon after extraction is the convex upper hull of the pairs $u_i(j/k)$ with rounded constraints, translated by subtracting the two minima **separately**.

Work before quotient on a regular fan subdividing the positive quadrant through the compact-face normals of this polygon. Such a fan is obtained by successive point blowups: insert sums of adjacent basis vectors, using the subtractive Euclidean algorithm on the coordinates of each desired primitive ray. The monomial ideal is then principal on each cone, since one vertex minimizes both bounding costs. Write $s_i$ for the minimum scalar product with successive primitive rays $v_i$, including $s_0=s_{l}=0$ on the axes. This uses the scaled exponents throughout. The residual divisor has coefficients $s_i$; an interior exceptional curve has self-intersection $-a_i$ for $v_{i-1}+v_{i+1}=a_i v_i$ and intersects its neighbors once. These relations also follow inductively by the point blowups. Thus the negative square is
$$
                \sum_{0<i<l}s_i(a_i s_i-s_{i-1}-s_{i+1}).
$$
The parenthesis is the lattice length of the face with normal $v_i$ (zero for a redundant ray). Indeed the difference of its endpoints is a multiple of the primitive tangent $(-(v_i)_2,(v_i)_1)$; pairing with a neighboring unimodular ray gives the absolute multiplier $a_i s_i-s_{i-1}-s_{i+1}$. Multiplying by $s_i$ gives the absolute determinant of the two endpoints, hence twice the triangle area even for rational scaled vertices. These triangles from the origin fill the bounded complement up to edges. On a quotient chart this is the coefficient of the reduced stack stratum, not of its parametrization by ordered branches. The finite quotient is counted in $[W]$ only once.

The shifted polygons have minimum costs on $x,y\ge0$, $x+y=1$ tending uniformly by the mesh estimate to
$$
 \mathcal F(xN_1+yN_2)-xr_1-yr_2,
$$
the support minimum of $\mathcal P_W$. Membership is determined by these half-spaces by separation and upward closure. Indicators thus converge off the limiting boundary, since interior points have a uniform margin. The complements lie in a common bounded square by the acyclic flow box and the two axis minima. Dominated convergence gives (23). The origin belongs to the limiting upper set exactly for a simultaneous minimizer; otherwise closedness gives positive missing area. The equivalence with the strict jump follows by minimizing the sum as in §13. The set used here is the full feasible upper set, not just a curve of optimal flows.

**Two-edge computations.** For a parallel split on the stable chart the lower boundary is $(b^2/2,(m-b)^2/2)$, $0\le b\le m$. Its missing area is $\int_0^m b(m-b)^2\,db/2=m^4/24$. The labelled defect coefficient is $m^4/12$, whereas $J_{12}=m^2/4$. Blow up the double point transversally. For columns $(1,0),(1,1)$ the shifted frontier is $(b^2/2,(b-m/2)^2)$, $0\le b\le m/2$. This chart contributes $2\int_0^{m/2} b(b-m/2)^2db=m^4/96$ and the other contributes the same. Their sum $m^4/48=m^4/12-J_{12}^2$ agrees with (22), since the exceptional curve has square $-1$ and the new trace gains $J_{12}$ times that curve. On the original twice-marked torus the only variable two-edge graph is the parallel one with a deficient vertex. Division by the edge exchange and by $2!$, and reversal of sign for volume minus trace volume, give $-m^4/48$.

For a clipped chain take signed weights $(3/5,3/5;13/20,13/20;-2/5)$ on the two ends and the middle respectively. Here $V=1/10$, $m=2/5$, $1/10\le b\le1/5$. The axis costs are $1/200,1/50$, the cost at $(1,1)$ is $1/25$ and the jump is $3/200$, although equal lengths are at a clipping threshold. The coefficient in (23) is
$$
 \int_{1/10}^{1/5} b\big((2/5-b)^2-(1/5)^2\big)\,db=37/120000 .
$$
The sign on the stable base also follows from the two-edge integrand in the stable graph formula (2.1)–(2.2). Let $H_I$ indicate feasibility of the bounds $c_i^2/2\le x_i$ for $i\in I$. Then $1-H_1-H_2+H_{12}$ is $+1$ in the rectangle below both axis thresholds, $-1$ above both thresholds where the joint bounds are infeasible, and zero elsewhere up to boundaries. The rectangle cancels against the cross term of the trace square divided by two. The remaining region is precisely the shifted missing area, with opposite sign for the power minus the cup product. This comparison on the stable base is not used to infer (23) on modifications.

**Polarization on any model.** For any ample coarse class $H_X$,
$$
 \int_X\Delta_X H_X^{D-2}\ge0 . \tag{25}
$$
Use a smooth projective scheme source as above. Put $N=p^*H_X$ and $N_\epsilon=N+\epsilon H_Y$ with $H_Y$ ample. The term $p_*\Delta_Y$ in (22) pairs nonnegatively by (23) and nefness of $N$. For the real $(1,1)$ class $E=\Theta_Y-p^*\Theta_X$, $E N^{D-1}=0$ as an intersection number. The Hodge index inequality gives
$$
 (E^2 N_\epsilon^{D-2})N_\epsilon^D\le (E N_\epsilon^{D-1})^2 .
$$
The right hand side tends to zero as $\epsilon\downarrow0$ and $N^D=e H_X^D>0$. Thus $E^2 N^{D-2}\le0$ and the second term cannot cancel a strictly positive first term. No positivity of $\Omega_t$ is assumed.

If there is a split obstruction, the irrational-direction argument of §13 on this common source gives a double center $W$ dominating the witness stratum $S$ with positive coefficient in (23). If $X$ maps to $|X_+|$ extending the interior identification, the maps from $Y$ to that coarse space via $p$ and via $\rho f$ agree by separatedness. Reduction is unchanged on a dense open of $S$, so $\dim p(W)\ge D-2$, hence equality. This term pairs strictly positively with $H_X^{D-2}$. In dimension two no domination assumption is needed, since $W$ is already a point. More generally one positive-coefficient center not dropping dimension suffices. This proves the asserted strictness for every such polarization and completes $1\Leftrightarrow5$. In dimension two it rules out computing the signed volume by half the trace square on any smooth projective model in the obstructed case.

**The simultaneous obstruction without domination.** First, the all-cusp trace $A_*=[\Omega_*]^0_{\overline B}=\kappa_1/2$ is ample as a rational class on the coarse stable space. Indeed (14) gives the log half-square, with no node terms since the all-cusp flow vanishes. It is rational Cartier after taking a multiple and descending a power (Kresch–Vistoli, Lemma 3.2). Its pullback to a gluing product is the sum of the component classes, by normalizing the relative log dualizing bundle and integrating over the components. For any positive-dimensional irreducible subvariety lift generically finitely to the gluing product for the stratum of its general point, then take a smooth projective cover and resolve the lift. The sum has continuous plurisubharmonic potentials by §12 and is positive definite in the smooth component moduli by the cusp pairing. The restriction has full rank at general points of the lift. The continuous-weight product rule following (6.3) gives positive products representing the cup powers, so the top degree on the lift is positive. Nakai–Moishezon proves ampleness.

Take a very ample coarse multiple $A=mA_*$. We now use a **different graph**: let $p_0:G\to X$ and $f_0:G\to |\overline B|$ be the graph of the rational map to the coarse embedded stable space, or its principalization. Here $p_0$ is an isomorphism over the generic open **as a stack**, of degree one. Put $M=f_0^*A$. Take a common source also factoring through $q:Y\to G$ with $p=p_0q$ and stable map $f$. Then $\deg q=\deg(p_0q)=e$ and $q^*M=f^*A$. By (21), (22) and the projection formula, for the all-cusp classes on $X$ we have
$$
 m^d B_{d,X}(*)=e^{-1}(p_0q)_*(q^*M^d)=p_{0*}M^d .
$$
Only on this degree-one graph can we omit the factor $1/e$.

Use the projective coordinate ratios as rational functions on the smooth stack $X$ and subtract their common minimum orders along all prime divisors. These divisors are Cartier; normality gives regular sections of a line bundle of class $L$ with no common divisor. On the graph blowup of their base ideal,
$$
 p_0^*L=M+E_0,\qquad E_0\ge0,\qquad L=p_{0*}M=m\Theta_X(*) .
$$
Indeed the fixed part $E_0$ is exceptional over $X$. If the base locus is nonempty let $c\ge2$ be its least component codimension. Then $p_{0*}(E_0M^i)=0$ for $i<c-1$ by dimension. Telescoping gives
$$
 L^c-p_{0*}M^c=p_{0*}(E_0M^{c-1})\ne0 .
$$
On the blowup the effective Cartier exceptional divisor has support the inverse image of the base locus. Over each codimension-$c$ component of the base locus some exceptional component dominates it with generic fiber dimension $c-1$. The moving bundle $M$ is relatively very ample there by the graph embedding. Its degree in dimension $c-1$ on that fiber is strictly positive. The resulting effective class is detected by an ample test on $X$; compute before further resolution or use the projection formula. Thus agreement of **all** cusp powers forces the linear system to be base-point free. The resulting morphism to the coarse stable space, followed by reduction, gives the domination used in (25). With a split obstruction the square identity for $t$ is then impossible. The argument uses the $c$th cusp power, not necessarily the second.

Conversely, absence of a split does not force every contraction to preserve powers. Contract a boundary $(-1)$-curve $C$ on the all-cusp $\overline M_{0,5}$ to a smooth point by $p$. Here $C^2=-1$ from the node normal line and $A_*\cdot C=1/2$ by gluing: on $\overline M_{0,4}$ the log square has degree one (blow up the three intersections of the moving graph with the constant sections in $\mathbb P^1\times\mathbb P^1$, reducing the log square from four to one). Since the exceptional class spans the kernel of pushforward, $A_*-p^*p_*A_*=-C/2$ and the contracted square defect is $1/4$ by (22).

In higher dimensions a positive double center can drop dimension under $p$. The simultaneous obstruction does not imply strictness for a single angle on every contraction. Nor does the curve obstruction preclude a numerical equality for one top intersection on a chosen model. The interior class itself has an ordinary extension, for example $\delta_{\overline B}$ by (13); the trace (14) and the prescription (15) for all curves are distinct requirements. None is imposed by the bare request for a suitable compactification.

### Part III. Length completions and boundary angles

Let $A$ be any strictly positive auxiliary system of Hassett weights at most one, of positive log degree and with the same light subsets as $a=(1-t)_+$. Take $A=1-t$ when all $t_i<1$. The weights may be real. Use the corresponding ordinary cone Weil–Petersson metric $g_A$ (turns $1-A_i$) on the space $B$ of smooth distinct configurations. This gives a reference cost for changing the weighted conformal surface. To measure changes in the angles at the emerging nodes, use the following additional cost.

Choose finitely many relatively compact labelled plumbing charts of the **weighted** space, slightly enlarged for the computations. For each central graph use all its node parameters $q_e$, restricted so $T_e=-\log |q_e|>1$. Take smooth nonnegative cutoffs $\chi$ with compact support in the charts, with positive sets covering the space. In each chart take $c=c(T)$ to be the minimizing signed flow for its central graph, with the **actual** signed weights $w_i=1-t_i$. Let $R=1-\log\|s_{\rm nod}\|$ using the canonical section of the reduced node divisor on $X_+$ with a smooth orbifold norm scaled to be at most one. Thus $R$ is the sum of the actual node lengths plus a smooth term in a chart at a limit point; collisions alone do not enter. If there is no node divisor take $R=1$. For a bounded continuous function $h:[1,\infty)\to[0,\infty)$ use on piecewise smooth interior paths the length

$$
 \int\left( |\dot\gamma|_{g_A}^2+
 \sum_{\rm charts}\chi(\gamma)\,h(R)^2
             |(c\circ\gamma)'|^2\right)^{1/2}ds.                     \tag{L}
$$

Omit charts without edges from the sum. The added term measures changes of node turns as estimated by the cylinder energy; it is not the norm of the derivative of the full hyperbolic metric. It vanishes identically in the absence of the split obstruction, since every graph then has a simultaneous minimizer.

Use the smooth weighted stack for local equations and norms and the coarse space for the completion. In particular the reduced nodal divisor is taken **before** finite quotient: its equation at a labelled curve is a unit times the product of the node parameters, each once. A reduced coarse divisor can have a different pullback order, for instance at an elliptic tail. Use holomorphic branch equations, not arbitrary real changes of the two transverse coordinates. The auxiliary reference metric is the dual of the Petersson cometric (11) of Anagnostou–Norbury. Their Theorem 1.3 states the corresponding completion result; we give the local separation argument needed here independently below.

Use piecewise smooth orbifold paths, with continuous lifts on the pieces. In a uniformizer $U/G$ the contribution before multiplication by $h(R)^2$ is
$$
 |G|^{-1}\sum_{g\in G}\chi(g\tilde\gamma)\,|(c\circ g\tilde\gamma)'|^2,
$$
where $c$ includes the chart length map. Count with multiplicity even at stabilizers. This is independent of the local lift almost everywhere: two lifts agree after some group element at each time, and on each of the finitely many equality sets the corresponding absolutely continuous functions have equal derivatives almost everywhere. We average neither the flows themselves nor derivatives of cutoff-weighted flows. On compact interior subcharts local Lipschitz bounds on the flows give a local upper bound by a constant times ordinary length; the reference metric gives the lower bound.

#### 17. Variation of the flow

We give the variation argument because small oscillation of the endpoint flows alone would not suffice for length. Let $P=\{z:d+D_\Gamma z\ge0\}$ and $c(T)$ be the nearest point of $P$ to zero in the diagonal quadratic norm with weights $T_e>0$. For an arbitrary center $y$, the resulting projection is Lipschitz in $y$ in the **ordinary** Euclidean norm, uniformly over all $T$. Indeed it lies on a face and is the weighted orthogonal projection onto its affine span. There are finitely many such formulas. On a span $p+\operatorname{im} B_0$ with linearly independent columns the formula is

$$
 p+B_0(B_0^t\Lambda B_0)^{-1}B_0^t\Lambda(y-p),\qquad
 \Lambda=\operatorname{diag}(T).
$$

By Cramer's rule and Cauchy–Binet this is a convex combination of the projections interpolating the coordinates on independent row sets $I$, with weights proportional to $\det((B_0)_I)^2\prod_{i\in I}T_i$. Indeed replacing a column by $B_0^t\Lambda(y-p)$ amounts to replacing the same column of the right factor $B_0$ by $y-p$ before expansion. The claim follows on each span, including a point. The continuous selection on a segment of centers is piecewise affine with these slopes, proving the uniform assertion.

If $c(T^j),c(S^j)\to b$, then

$$
 \sup_{0\le u\le1}|c((1-u)T^j+uS^j)-b|\to0.                      \tag{M}
$$

In fact, each inequality active at either minimizer is active at $b$ for large $j$. Thus the two inward normals $\Lambda_{T^j} c(T^j),\Lambda_{S^j} c(S^j)$ are inward normals at $b$. Their convex combination is the normal at $b$ for the interpolated weights with center having entries

$$
 b_i-\frac{(1-u)T_i^j c_i(T^j)+uS_i^j c_i(S^j)}{(1-u)T_i^j+uS_i^j} .
$$

These centers tend uniformly to zero; apply the projection estimate. This argument does not bound any ratio of the lengths.

Here is a second elementary fact. Suppose $T^j(u)=L^j(u)+r^j(u)$, with $L_i^j$ affine, bounded below by a fixed positive constant and $\|r^j\|_\infty+\operatorname{Var}(r^j)\to0$ on the unit interval, the functions being absolutely continuous. Then $\operatorname{Var}(c(T^j))=O(1)$, and if the flow converges uniformly to a constant its variation tends to zero. To see this, at center zero each candidate on an affine span is a convex combination of fixed vectors as above. At $L^j$ the coefficients are bounded rational functions of $u$ of uniformly bounded degrees, hence of bounded variation by splitting at the finitely many extrema (constant functions need no split). Replacing $L^j$ by $T^j$ multiplies each unnormalized coefficient by $\prod_{i\in I}(1+r_i^j/L_i^j)$, which differs from one by $o(1)$ both uniformly and in variation, since $1/L_i^j$ is bounded monotone. The same is true of the normalizing ratio by the product rule for variation. Thus each candidate differs from its unperturbed rational function by $o(1)$ in both norms. At almost every time the derivative of the selected coordinate agrees with the derivative of a coincident candidate, by absolute continuity and differentiation on equality sets. Sum the bounds over the finitely many candidates. For the vanishing assertion integrate each rational derivative in absolute value only where its function is within $o(1)$ of the target coordinate. This costs $o(1)$ on each monotone interval, regardless of how often the active face changes.

#### 18. Local separation for the reference metric

In a sufficiently small weighted uniformizer centred at any $x$, on its smooth distinct locus,
$$
                         g_A\ \ge\ c_x\,|d\zeta|^2                 \tag{S}
$$
for ordinary local coordinates $\zeta$ and some $c_x>0$. This includes collisions of total weight one. No lower bound for a high-angle tensor is asserted.

Keep one representative of each cluster, including singleton clusters. The normalization components pointed by the representatives and node flags are ordinarily stable, since each cluster has weight at most one. Use deformation coordinates for these pointed components, the positions of the other labels in fixed coordinate discs about the representatives, and independent sewing parameters $q$ in disjoint flag discs. These are local coordinates: the other sections move freely near their representatives, and the nodes have independent smoothings. Work before taking the finite quotient.

Write the auxiliary hyperbolic length as $\rho|dz|$. On the compact cores, including the boundary circles of these discs, $\rho$ in smooth local frames is bounded below uniformly near $x$. Indeed for turns $1-A_i$ the weighted degrees on every component are strictly positive, so the reduced minimizer is zero and every weighted component survives. Apply the component convergence and light-tail calculation to any sequence approaching $x$. This uses convergence off special points only.

On a neck of cylindrical length $T=\log(r^2/|q|)$, in the coordinate $s=\log(r/|z|)$, the cylindrical density satisfies
$$
                 \rho_{\rm cyl}\ge (K+\min(s,T-s))^{-1}.
$$
Compare separately with $(K+s)^{-1}$ and $(K+T-s)^{-1}$, choosing $K$ large at the seams. Both solve the curvature equation, so the assertion follows by the maximum principle for the log densities. In each cluster disc, for each label $i$ separately,
$$
                 \rho(z)\ge c|z-z_i|^{-\alpha_i},\qquad \alpha_i=A_i/2>0.
$$
Indeed put $\beta=1-\alpha_i$ and compare with $2k\beta |z-z_i|^{\beta-1}/(1-k^2|z-z_i|^{2\beta})$ for fixed sufficiently small $k>0$. This curvature $-1$ density lies below the true one on the outer circle and is less singular at $i$, also for a cusp. At the other labels the true density diverges. Apply the maximum principle on each individual smooth fibre; the comparison constants do not require a separation of the labels.

We show that a covector of coordinate norm at most one has bounded Petersson norm. Represent it on the smoothing by a meromorphic quadratic differential $\eta$ with at most simple poles at the labels. In a cluster write $\eta=f(z)dz^2$ and let $a_i$ be the coefficients of $(z-z_i)^{-1}$ in $f$. For all nonrepresentatives $a_i=O(1)$ by pairing with the displacement of that label alone. On a neck write $\eta=F(z)(dz/z)^2$; the constant Laurent coefficient of $F$ is $O(|q|)$ by pairing with $q\partial_q$. Indeed the first pairing uses a cutoff translation equal to $\partial_z$ near just that label; the second uses the difference $\pm z\partial_z$ of the product lifts on the two sides of the sewing. Integrating the pairing with the $\bar\partial$ of the cutoff field gives respectively the contour integrals of $f\,dz$ and $F\,dz/z$, up to fixed nonzero factors. The size of the displacement support is immaterial.

Let $M$ be the maximum norm of $\eta$ on the compact cores in smooth frames. The remaining coefficient in each cluster is $O(1+M)$ by integrating $f\,dz$ around the whole cluster. The holomorphic remainder after subtracting the simple fractions is $O(1+M)$ by the maximum principle. On a neck $|F|\le CM$ by the two boundary circles. If $M\to\infty$ along a sequence approaching $x$, divide by $M$. These estimates give normal convergence along a subsequence on compacta off the special points, **including across the core boundary circles**, to a nonzero tuple of quadratic differentials on the normalization. At a cluster there is at most a simple pole by the partial fractions. At either node branch the limiting cylindrical coefficient is bounded and has zero constant term, so again the pole is at most simple. But the pairings with all pointed component deformations tend to zero after division by $M$: use smooth lifts equal to product lifts in the special discs, with Beltrami representatives supported on the cores, keeping the displacements and sewing parameters fixed. At the centre these deformations span the tangent spaces of the components pointed by the distinct representatives and flags. Cotangent duality on those components forces the entire tuple to vanish, a contradiction.

Thus $M$ and all the pole coefficients are bounded. In the integral $\int |f|^2\rho^{-2}dx\,dy$ each simple fraction is controlled in square by $C|z-z_i|^{-2+2\alpha_i}$, uniformly integrable on the disc. On the neck the Laurent bounds from the two circles give
$$
 |F|\le C\big(e^{-s}+e^{-(T-s)}+|q|\big)
$$
by summing the positive and negative modes at distance at least one from both seams and using boundedness elsewhere. Its square times $(K+\min(s,T-s))^2$ has bounded integral in $ds\,d\vartheta$. This proves the uniform cometric bound and hence (S) by duality. Small paths starting near $x$ cannot exit a fixed smaller neighbourhood at vanishing cost: apply (S) up to first exit, in a small invariant ball about the lift of $x$. In particular distinct base points are separated, and paths of length tending to zero starting at points tending to $x$ stay uniformly near $x$.

#### 19. Interior paths and reduction

First take two sequences of smooth surfaces approaching the **same labelled stable curve**. In a stable chart interpolate ordinary base parameters linearly, interpolate the logarithms of the absolute values of the smoothing coordinates linearly and use angular increments bounded by $\pi$. The lengths of these paths in $g_A$ tend to zero. Indeed lifts on the compact cores cost at most a constant times the ordinary parameter variation, using fixed marking and collar coordinates. On a collar of length $T$ implement an infinitesimal change of complex log parameter by interpolating between the two product lifts with a cutoff on the middle third. Its Beltrami coefficient is bounded by $C|\dot{\log q}|/T$; the cylindrical hyperbolic length density there is at most $C/T$ by Schwarz comparison on the annulus, so that its area is at most $C/T$. The sub-turn WP norm is bounded by the area-weighted Beltrami norm of this representative, by duality. Thus a collar costs at most $C\int |\dot{\log q}|T^{-3/2}du$, tending to zero by monotonicity of $T$ and the bounded angular increment. In these assertions the plumbing family is obtained by sewing independent component families in fixed discs. A smooth change of the family coordinates only adds bounded ordinary parameter variations, and the total variation of each smoothing parameter itself tends to zero.

For the stable interpolation let $T_*=\min(T(0),T(1))$ for a single neck, with the fixed radius correction included. Then
$$
 \int |(\log q)'|T^{-3/2}\,du\le 2|T(0)^{-1/2}-T(1)^{-1/2}|+\pi T_*^{-3/2},\qquad
 \operatorname{Var}(q)\le (1+\pi)\max |q|.
$$
Both bounds follow by monotonicity of $T$ and the phase bound. The first controls the collar cost by the middle-third estimate and the dual inequality $|v|_{g_A}\le C(\int |\mu_v|^2\,d\mathrm{area}_A)^{1/2}$ for any representative, by Cauchy–Schwarz in the Petersson pairing. The second bound and the ordinary component variations give vanishing variation after every smooth base change on the chosen compact subcharts.

For paths shrinking to $x$ discard charts whose closed cutoff supports miss $x$. In each remaining enlarged chart take the finitely many germs over $x$ from a small common uniformizer. After shrinking, they are all defined on this same neighbourhood, by the finite quotient chart changes. Use all these germs on the **whole** path piece, even where their cutoffs vanish. This bounds the sum regardless of how often a support is entered. Vanishing branch parameters pull back to the matching retained parameters times units; the other lengths have positive finite limits. After taking out the limiting log units and the finite constants the errors have vanishing supremum and variation. The same argument applies on finitely many pieces along a compact family reducing to $x$.

More explicitly let $E$ be the diverging edges in such a chart, $J$ the finite ones. Contracting $J$ adds the degrees in each connected block, including the genus contribution from cycles. The projection of the feasible set onto $E$ is precisely the contracted feasible set: distribute each nonnegative block total among its vertices and route the discrepancies on a spanning tree. Bounded retained vectors admit bounded lifts. If $z$ is the restriction of the full minimizer, $y$ the contracted minimizer and $B_J$ the least finite-edge cost at fixed restriction, then for $E\ne\varnothing$
$$
 (\min_E T_e)|z-y|^2\le \sum_E T_e(z_e^2-y_e^2)\le B_J(y)-B_J(z)\le O(1).
$$
The least-cost lift is continuous for convergent feasible restrictions and positive finite limiting $J$-lengths. Indeed any limiting feasible lift can be approximated by rescaling its block masses to the new total (distributing the new total arbitrarily if the old one was zero) and routing the small residuals on the same trees. Boundedness, minimality and strict convexity now give convergence. Thus every lifted chart flow has a unique limit at a given labelled weighted field point. Apply this also to arbitrary sequences of times along the interpolations. Combined with (M) and the variation lemma this handles **all** the chart summands.

For two smoothings of the same stable curve with the same labelled weighted flow limit, (M) on the retained lengths gives uniform convergence of the contracted flow along the interpolation: the bounded log units do not change the limit by the minimizing inequalities. The variation estimate therefore gives vanishing extra length for every chart. If the weighted curve is smooth, all relevant lengths have finite positive limits and the same conclusion holds by local Lipschitz continuity.

For **both** regimes first fix a labelled weighted curve $x$ **and** a labelled limiting flow $b$ in the closed image. Plumb any expansion with this retained limit: scale positive vectors approximating $b$ until their minima diverge and let all additional lengths diverge independently. The same-expansion estimate for any two subsequences gives a Cauchy sequence and a well-defined completion point. With the reduction identified with $x$, expansions form the product of the stable pointed rational tail spaces. In particular a label-preserving automorphism of $x$ extends by the identity on these tails, since it fixes each attaching point. No independent edge permutations are allowed. The diagonal approximation for converging expansions can therefore be made with the same identification and flow.

The image of an expansion depends continuously on the expansion in the fibre. Indeed for converging expansions choose a diagonal sequence of approximating smoothings arbitrarily close in the completion, tending to the limiting stable curve with flows approaching the prescribed values in the chart at $x$. The preceding bound again gives convergence to the required image.

The fibre with the base identified is a product of stable rational tail spaces, one for each coincident group of size at least two, up to finite identifications. Its dense locus of single-component tails is path connected. Along any fixed piecewise smooth compact path in this locus keep the base components and all plumbing parameters fixed while the pointed tails vary, using finitely many local family charts. At a chart transition the preceding same-expansion argument identifies the limits. Use the same retained smoothing sequence along each path piece. The Beltrami representatives are bounded and supported on the varying tail cores away from special points. For $g_A$ the area on these supports tends uniformly to zero: every removed tail has total auxiliary weight at most one, hence zero limiting mass by the component theorem for turns $1-A_i$. Uniformity follows by taking a subsequence of parameters along the compact path.

For the additional cost, write $P_T$ for weighted projection. Then
$$
 c(S)=P_T\big((I-\Lambda_T^{-1}\Lambda_S)c(S)\big),\qquad
 |(c(T(u)))'|\le C\sum_e |T'_e(u)|/T_e(u)\quad\text{a.e.}
$$
The first identity is the projection inequality at $c(S)$; compare with $P_T(0)$ using the uniform centre estimate and boundedness of $c(S)$, then take difference quotients. Along a fixed compact smooth tail path reduction is constant at zero sewing parameters, so ordinary variation downstairs is $o(1)$ by smoothness. In each chart the finite lengths therefore have variation $o(1)$; the diverging lengths have variation only $O(1)$ from the log units, but their minima diverge. The displayed bound suffices.

Consequently any two interior sequences tending to the same weighted field point have mutual distance tending to zero: otherwise pass to stable subsequences on both sides and align the limiting records by an automorphism. This defines the map to the completion. For continuity at a converging sequence of boundary records, approximate each by an interior point within $1/j$ in a compatible field metric and within $1/j$ of its image in the completion. Compactness then gives surjectivity by density. Only **after** this construction do we test whether distinct flows have the same image.

#### 20. Separation and the cost of changing split

For positive lower limit choose a lift $p$ of $x$ with $\chi(p)>0$ in one of the contributing charts. Take a small ball about $p$ disjoint from translates with different centres and with $\chi\ge\delta>0$. Paths of vanishing length stay over this ball by base separation. Starting near $p$, glue successive local lifts by constant group elements at subdivision points. The continuous lifted path stays in the ball, and its final labelling relative to another lift near $p$ differs only by an element of $G_p$. Since $R\to\infty$ uniformly, one term of the average bounds the length below by $\inf_{R\gg1}h(R)\sqrt{\delta/|G|}$ times the variation of this lifted flow. By contraction its retained coordinates recover the limiting labelled flow, with the induced orientation signs. Passing to a subsequence fixes the one group element for the entire vector. Thus two different orbits cannot have zero distance.

If the lower limit is zero choose $R_j\to\infty$ with $h(R_j)\to0$. At a fixed nodal $x$ it suffices to identify the images in the completion of any two flows achieved by *finite* positive vectors of lengths, since their closure gives the entire fibre. Normalize those length vectors to have sum one, join them by their affine segment $l(u)$ and in a fixed stable expansion set the log lengths of the surviving nodes equal to $s_j(u)l_e(u)$, with constant phases. Use constant log lengths $R_j$ on the extra tails and keep the other parameters fixed. The equation $R=R_j$ is
$$
                s_j+G(q)=R_j
$$
with $G$ smooth at the stable point, by the unit description under reduction. Since $\min_{u,e} l_e(u)>0$, for $|s_j-R_j|\le C$ with $C$ large enough the left side has $s_j$ derivative $1+O(e^{-cR_j})$. Thus it determines $s_j=R_j-G(0)+O(e^{-cR_j})$ with derivative $O(R_j e^{-cR_j})$ in $u$ for some $c>0$. In every chart in use the lengths are affine up to errors tending to zero uniformly and in variation. Hence the flow variations are bounded. The added length is $O(h(R_j))$; the collar cost is $O(R_j^{-1/2})$ since the log derivatives are $O(R_j)$ and all relevant lengths are comparable to $R_j$. The endpoints approach the prescribed records by homogeneity.

Equality of images extends by continuity to the closed fibre. The continuous surjection consequently factors through $X_+$, since the field projection is a compact-to-Hausdorff quotient. Base separation makes the factored map a homeomorphism.

### Part IV. Distances between area samples

Use $h(d)=1-e^{-d}$, with $h(\infty)=1$, as a coordinate on the extended half-line. The sample measure on a smooth surface is its hyperbolic area divided by $2\pi V$. Distances between regular points are unchanged if paths avoid all marks: detours around finite tips have arbitrarily small length. We first describe limits on compact subsets of the components off the special points.

#### 21. Passage costs and the limiting distance

Pass to a stable subsequence of smoothings $S_j$ and a labelled flow limit $b$ as in §§1–2. Orient edges of nonzero limiting flow positively. Call the components of zero limiting area **collapsed**. On each survivor take its full hyperbolic length space $X_v$ with positive tips filled in, including at nodes, but without adding points at cusps. Represent each collapsed component by a single point $P_v$. On regular compact subsets its length element is $s_{v,j}(\ell_v^*+o(1))$, with $s_{v,j}=e^{a_{v,j}}\to0$ and $\ell_v^*$ the flat representative in §3.

In the cylinders of §1 fix a depth $R>0$ at every end, first taking $j$ large so $T_e>2R$. Write $L_{e,j}(R)$ for the minimum distance **in the closed middle annulus** between its two cut circles, with both endpoints free. Under the component identifications, on pairs of compact subsets of the regular parts the distances converge uniformly in the coordinate $h$ to the following path distance.

* For $b_e>0$ identify the final collapsed point with the initial base: the corresponding tip if the initial component survives, its collapsed point otherwise.
* For $b_e=0$ incident to a survivor make no connection. For $b_e=0$ between collapsed vertices pass to a subsequence with $L_{e,j}(R)\to\lambda_e\in[0,\infty]$. Join their points at cost $\lambda_e$, identifying them at zero and making no connection at infinity.

Take infima of total lengths over all finite chains, using intrinsic distances in each $X_v$. Write $d_*$ for the resulting distance, with $\infty$ between disconnected pieces. This rule applies also to loops and to pairs of points on a single survivor. A passage of infinite cost need not separate its two sides if there is an alternative route.

Write the length in cylinder coordinates as $e^U|ds+\mathrm i\,d\vartheta|$. In the open cylinder $\Delta U=e^{2U}$. The comparisons in Part I, §2 give
$$
 e^U\le \frac{\pi}{T\sin(\pi s/T)}\quad\text{on a neck},\qquad e^U\le 1/s\quad\text{at a mark} .
$$
Thus throughout the discarded ends and middle annuli every circle has circumference at most $C/R$, and their **total** area is $O(1/R)$, uniformly in $j$ and the twists. The same half-cylinder bound holds on limiting hyperbolic ends. At a positive mark of turn $p$, or a limiting positive tip, we also have
$$
 e^{U(s,\vartheta)}\le R^{-1}e^{-p(s-R)}\qquad(s\ge R).
$$
Indeed $U+p(s-R)$ is subharmonic and bounded above near the puncture for the individual metric, so the maximum is controlled on the cut by removability for bounded-above subharmonic functions. In particular the remaining radial distance is at most $1/(pR)$. We do not use such a diameter estimate at a zero turn.

For a positive edge put $A_0=\max_\vartheta U(R,\vartheta)$, $A_1=\max_\vartheta U(T-R,\vartheta)$. The core-mean estimate (1) of Part I, §1 and convergence after normalization on each fixed strip give
$$
 A_1-A_0=-T c_e(T_j)+O_R(1+\sqrt T).
$$
Indeed at each fixed cut the maximum differs from the corresponding core mean by a bounded quantity at fixed $R$. Since $U$ is subharmonic, the linear interpolant of $A_0,A_1$ majorizes it. Its slope is at most $-b_e/2$ for large $j$. A constant-angle crossing therefore has length at most $2e^{A_0}/b_e\le C/(b_e R)$. Thus $\limsup_j L_{e,j}(R)\le C/(b_e R)$; the negative parameter at the other end excludes survival there. At **fixed** $R$ the cost need not tend to zero when the initial end survives: even the band $[R,R+1]$ has a positive limiting crossing cost.

If $b_e=0$ at a surviving end, the limit there is a complete cusp. For any fixed $S>R$ a crossing must cross the band $[R,S]$. Its intrinsic crossing cost converges by smooth convergence on the compact band, and the limiting cost tends to infinity with $S$ (the log cylindrical density is $-\log s+O(1)$). Thus $L_{e,j}(R)\to\infty$ at every fixed $R$ in this case.

Finally, between two collapsed components, changing either fixed cut by a fixed amount costs $o_j(1)$: restriction to the smaller annulus gives the lower bound, and the two omitted compact bands can be appended to any nearly minimizing crossing at vanishing cost. Take a common subsequence in $[0,\infty]$ at a single cut for the finitely many remaining edges. This also proves cut independence under changes of branch coordinates: the new fixed cuts can be bracketed by old fixed cuts on the two compact collars, using the local coordinate isomorphisms and the two-sided nesting of the intervening annuli. The bracketing bands on collapsed components have vanishing diameter. There is no phase matching requirement.

**Cutting rule.** Cut a length surface along finitely many disjoint circles. Regard each circle as a single vertex, and add the two query points as vertices (using the circle vertex if appropriate). In each closed piece put edges of weight equal to the intrinsic set distances between the vertices it contains. Parallel edges are allowed. If $G$ denotes the shortest graph distance between the queries, then
$$
 G\le d_{\rm surface}\le G+\sum_{\rm cuts}\operatorname{length}(\text{circle}). \tag{D}
$$
For the first inequality follow a rectifiable path to the first cut met, skip to its last visit to that cut, then continue in this way. Between successive visits so retained the path is in one piece. This uses only finitely many steps even for a path with infinitely many contacts. For the reverse inequality take a simple shortest graph walk, realize the edges to arbitrary accuracy, and join the two representatives of each visited cut on its circle. The same reasoning works with finitely many prescribed point attachments, with zero switching error there. In particular a one-ended marked disk containing neither query can be dropped from the graph; any saving inside that disk is covered by the error in (D).

**Core queries.** Apply (D) at depth $R$ at every node flag and every mark. The error is $O(1/R)$. Each middle annulus now contributes exactly its restricted crossing cost. Choose the cuts beyond the fixed compact sets of queries. For fixed $R$ trivialize the compact cores with boundary, extending the horizontal lifts from the plumbing collars by a partition of unity. Convergence on slightly larger compact sets gives relative length bounds $1\pm o_j(1)$ on surviving cores, hence uniform bounds of the same kind on intrinsic set distances by taking infima. The diameters stay bounded. On collapsed cores the same argument after normalization gives unscaled intrinsic diameter $o_j(1)$. In a comparison graph $G_R$, not necessarily the limit at fixed $R$, use the limiting core weights, zero for positive passages, $\lambda_e$ for zero-flow passages between collapsed vertices, and infinity for the other passages. Delete infinite links. Then
$$
 \lim_{R\to\infty}\limsup_j\sup_{x,y}
 |h(d_{S_j}(x_j,y_j))-h(G_R(x,y))|=0 . \tag{E}
$$
Indeed the only replacement not already convergent at fixed $R$ has limsup error $O(1/R)$ by the positive-flow estimate above. The number of edges in a simple walk is bounded independently of $R$ and of the queries. Since $1-h$ is multiplicative under addition, the error in a path sum after $h$ is at most the sum of the errors in its transformed weights. Taking minima preserves this bound, including at infinite distance.

Compare $G_R$ with the asserted full path distance. Collapsing each complementary survivor end to its cut vertex, including its positive tip when present, gives $G_R\le d_*$: on each survivor path apply the first part of the cutting rule, with jumps in the discarded disks free. Conversely a simple walk for $G_R$ lifts on the survivors at an extra cost at most the sum of their cut circumferences and twice the sum of the remaining radial bounds above at the positive attachments. All flags at the same collapsed vertex already cost zero. There is no need to go to the end of a cusp. Thus $d_*\le G_R+O(1/R)$ with the extended-distance convention. This and (E) give local uniform convergence. An ambient minimizer need not stay on a single survivor. The finite list of attaching points and the same walk argument justify taking finite chains and show that only the prescribed zero identifications occur.

On a survivor, continuity of the kernel on the regular parts also follows by bounding the change of distance by the sum of the two local displacements, or by applying this bound after $h$. At fixed depth the collapsed cores have vanishing area. The $O(1/R)$ area bound on all discarded parts shows that exactly the hyperbolic area measures of the survivors remain, of total mass $2\pi V$. No area is assigned to a point of identification or to a passage.

Under the reduction in §10 the discarded trees are attached at one point each, and all their vertices are collapsed. A walk entering such a tree and returning can be shortened by deleting the excursion, even before taking zero identifications. Thus one may prune these trees **after** computing the passage costs. On the retained side a positive inflow $1-w(S)$ into a removed tree gives a finite merged tip if the parent survives; zero inflow, meaning $w(S)=1$ and not just $a(S)=1$, gives a cusp there. We neither assume a diameter bound on the removed tree nor recompute retained passage lengths after merging the marks. In particular if the weighted curve is smooth there is one survivor, with its ordinary merged distance, even at a critical collision.

#### 22. Computing the remaining passage lengths

At a zero-flow flag of a collapsed vertex let $\kappa_{ve}$ denote the exponential of the circle mean of the log cylindrical density of $\ell_v^*$. This is independent of depth by harmonic extension and the mean value property; the angular oscillation tends to zero. Use separate flag constants also for a loop. Define
$$
 F(a,b)=\int_0^1 e^{y(t)}\,dt,\qquad y''=e^{2y},\quad y(0)=\log a,\quad y(1)=\log b\qquad (a,b>0).
$$
For a zero-flow edge $e=vw$ with both ends collapsed and any fixed $R_0>0$ one has
$$
 h(L_{e,j}(R_0))-h\big(F(T_{e,j}\kappa_{ve}s_{v,j},T_{e,j}\kappa_{we}s_{w,j})\big)\longrightarrow 0. \tag{F}
$$
In particular it is not the conformal modulus alone, or just the relative scale, that is being measured.

The Dirichlet problem is the strictly convex one in Part I, §3. Log boundary errors at most $\epsilon$ cause log solution errors at most $\epsilon$, by the maximum principle applied to the difference. This comparison works between a radial solution and the true two-dimensional solution as well. On $[R,T-R]$ prescribe endpoint densities $\kappa_{ve}s_{v,j},\kappa_{we}s_{w,j}$. For large fixed $R$ and then large $j$ the log errors on the whole boundary are arbitrarily small by normalized convergence and vanishing limiting oscillation. In the radial metric the crossing cost is exactly the integral of the density (project to the axial coordinate), so the actual crossing is within factors $e^{\pm\epsilon}$. Scaling the interval to unit length multiplies both endpoint densities by $T-2R$ in the unit-interval equation. Replacing this factor by $T$ costs $o_j(1)$ in both logs at fixed $R$. A log error of $\eta$ in the crossing length costs at most $\eta/e$ after $h$ since $|(h(e^u))^{\prime}|\le1/e$. Now change the actual cut to $R_0$ using §21 and let $R$ tend to infinity. This proves (F).

Equivalently use $B_v=e^{x_v(R,T_j)}$ from §3 in place of $s_{v,j}$, prescribing $B_v=1$ on survivors. Then the test for a tuple of proposed passage limits on the same subsequence is
$$
 \lim_{R\to\infty}\limsup_j\max_{e=vw}
 \left|h\big(F(T_e\kappa_{ve}B_v,T_e\kappa_{we}B_w)\big)-h(\lambda_e)\right|=0,
$$
where only zero-flow edges with both ends collapsed are tested (the empty test is vacuous). Indeed the extra error is at most $e^{-1}\max_v|x_v(R,T_j)-\log s_{v,j}|$, which tends to zero in the indicated order by (3). Rescaling the flat representative rescales $\kappa$ and $B_v$ inversely to one another. All edges use a common vector of diverging plumbing lengths, not independent choices of the passage costs. No twists are needed in the test. Once the weighted curve and surviving metrics are fixed, it is the resulting kernel on the surviving regular parts that matters for the sample laws, not necessarily every individual passage length.

**A length not determined by relative scales.** Use a symmetric chain of rational components $U-A-B-W$. Each outer vertex carries two turns $1/4,1/4$; each inner vertex carries one turn $1+m$, $0<m<1/2$. The degrees are $1/2,-m,-m,1/2$. Choose reflected component data, coordinates and flat representatives. Only the model data need this symmetry, not the labelling or the phases of the smoothings. The outer neck lengths are both $N\to\infty$ and the middle length is $P\to\infty$. For all $N,P$ the two inward outer flows are $m$ and the middle flow is zero: take the potentials of Part I, §1 equal to $0,-mN,-mN,0$. The ends survive and the middle vertices are collapsed.

Write $\kappa_-$ for the flat cylindrical constant at the flag of $A$ facing $U$ (geometric mean of the cut density $e^{l_{A,AU}(R)}=\kappa_-e^{mR}$ by harmonicity) and $H_U=e^{l_{U,UA}(R)}\sim\kappa_U e^{-mR}$ as $R\to\infty$, with $\kappa_U>0$. The asymptotic follows from the positive cone end expansion. Write $\kappa_0$ for the zero-flag constant at $A$. By symmetry of the unique model solution $B_A=B_B$. The middle charge at $A$ is between zero and $\kappa_0 B_A$, by symmetry, convexity and the first integral at the minimum. From $A$ toward $U$ the initial derivative in the flux equation of §3 is therefore $m+O_R(B_A)\ge m$ (the mark and core terms are $O_R(B_A^2)$). Integrating gives $\kappa_-e^{mR}B_A\le H_U e^{-m(N-2R)}$, so $B_A=O_R(e^{-mN})$. For $k^2=y'(0)^2-e^{2y(0)}$ we have $k=m+O_R(B_A)>0$, and integration gives
$$
 \kappa_- e^{mR}B_A=\frac{k}{\sinh(k(N-2R)+\operatorname{arsinh}(k/H_U))} .
$$
Since $(k-m)N\to0$, at fixed large $R$,
$$
 e^{mN}B_A\longrightarrow C_R=\frac{2m}{\kappa_-}e^{mR-\operatorname{arsinh}(m/H_U)},
 \qquad C_R\longrightarrow C=\kappa_U/\kappa_- .
$$
For $v=A,B$ and fixed large $R$,
$$
 \limsup_j|\log(s_{v,j}e^{mN_j}/C)|\le
 \limsup_j |\log s_{v,j}-x_v(R,T_j)|+|\log(C_R/C)|.
$$
Letting $R\to\infty$ in (3) gives $s_A\sim s_B\sim C e^{-mN}$.

For $P e^{-mN}\to\theta\in[0,\infty]$, (F) gives $\lambda_{AB}=F(\kappa_0 C\theta,\kappa_0 C\theta)$ with the extended endpoint convention. This ranges over **all** of $[0,\infty]$ by comparison and the equal-endpoint solution: $e^y=k/\cos(k(t-1/2))$ with $a=k/\cos(k/2)$ for $0<k<\pi$ gives $F(a,a)=2\operatorname{arsinh}(\tan(k/2))$. Take $P=N$, $P=\theta e^{mN}$ for $0<\theta<\infty$, or $P=e^{2mN}$ for the three regimes. The stable component data, flow and relative scales are the same. Between fixed points of $U,W$ the distance is the sum of the distances to their respective tips **plus this length**. Thus the missing numerical datum can be visible on positive-area pieces, not just on an unused loop.

#### 23. Sample laws and finite determination

The allowed coincidence sets in §10 are exactly those for which every subcluster, including the set itself, has nonnegative merged turn. Among positive systems with $2g-2+\sum A_i>0$ the coincidence rule determines weighted stability: a rational leaf needs a heavy group, a rational bridge needs a mark, and an isolated rational component uses the total inequality. The other component tests do not depend on the choice. These weights enter neither the lengths nor the sample probabilities.

We use the distance-matrix distributions of metric measure geometry, with locations as marks on the varying weighted curve. In particular the conformal curve and the pairing of its branches are retained, not inferred from an unlocated distance law.

From here on $j$ denotes sample size. All $Z_j$ are compact metrizable by properness and finite local charts; the spaces of probabilities are compact metrizable in the weak topology. The sample laws vary continuously on smooth distinct configurations: exhaust away from the marks, use smooth convergence there and §21, and let the omitted area tend to zero. Thus projection to $|X_+|$ identifies the graph over the interior homeomorphically with that open set. Minimality follows by mapping an extension to the product of the base and probability spaces and using density and compactness.

Pass to a stable subsequence, then to a field limit and a subsequence as in §21. Reduction of light trees preserves the full area and is an isomorphism on the regular pieces used for sampling (§10). The weighted limit carries a probability $\mu$: normalized hyperbolic area on the surviving components and no mass on the other components, nodes or marks. Choose a finite union of compact pieces off the special points with boundary of area zero and omitted mass below $\epsilon$. On these pieces the locations converge in the universal curve, the densities converge smoothly, and the distances converge uniformly after applying $h$. The probability that one of $j$ samples leaves these pieces is at most $j(\epsilon+o(1))$. This proves that the limiting laws are obtained by sampling from $\mu$ and evaluating the limiting extended distance kernel on the survivor regular parts. All sample sizes therefore use the same lifted kernel, not separate choices of lift.

For a fixed weighted curve $C$ with finite automorphism group $G$, let $\sigma$ be the joint law of two positions and their distance on $C^2\times[0,\infty]$ before quotient. Its marginal determines $\mu$, hence by positivity on regular open sets the surviving components. On a fixed conformal curve the area density determines the length element, and the graph law determines the continuous distance kernel on these regular parts by full support. For $j$ disjoint ordered pairs, forgetting the cross distances and symmetrizing the quotient law upstairs gives
$$
 |G|^{-1}\sum_{g\in G}(g_*\sigma)^{\otimes j}.
$$
Indeed the location fibre is $C^{2j}/G$ for the diagonal action, and averaging any continuous test over this **one** action gives an invariant test. Given two putative orbits choose a continuous real function separating the finitely many distinct measures in their union by its integrals: each forbidden equality is a proper linear hyperplane. Testing by the product of $j$ copies of this one function and multiplying by $|G|$ gives the power sums of those integrals with their orbit multiplicities for $1\le j\le |G|$. Newton's identities determine the multiset, hence the orbit. A uniform $M$ exists by a finite cover by orbifold charts. Smaller laws are marginals of the $2M$-point law, which also remembers $C$. Its projection is therefore a continuous bijection onto its image from a compact space to a Hausdorff space. In particular the base is recovered from the Dirac pushforward of $P_{2M}$. The closure in the compact probability space of $Z_{2M}$ gives the claimed metric completion.

#### 24. Algebraic and non-algebraic cases

With nonnegative signed weights, every retained vertex has nonnegative degree. Indeed a retained rational leaf is heavy, a two-node rational component has nonnegative total marking weight, and an isolated vertex has degree $V$. All other stable vertices satisfy the assertion directly. The reduced flow vanishes. After pruning as in §21, the path rule gives the ordinary distance on each survivor and infinity between different survivors, irrespective of zero-area connectors. With a negative signed weight and no split, §10 shows that $X_+$ has no nodes. In both cases every fibre has a unique system of laws. The projection is onto by compactness and density. Hence condition 1 of Part IV implies 2, which gives 3 by projectivity of the weighted space and 4 by taking a marginal.

In a split case choose the chain or parallel witness of §§4, 10, with all marks distinct. Write $m>0$ for the deficit and $p,q=m-p$ for the two incoming flows, varying in the free interval of (16). For the parallel graph the same component supplies both flows. For the chain, the two ends supply them. All suppliers survive in the free interval. On the open part of the central fibre with these flows, the two positive tips on the supplier side are identified in the limiting distance. By §21 this is exactly the quotient length distance: the single collapsed component identifies the two tips and contributes no other passage. This is a description of the distance kernel, not a contraction of two nodes in the weighted universal curve.

Let $J\subset\mathcal H_+\times\mathcal D_t$ be the compact joint closure over the common interior, with projections $a,b$. Take a general two-node curve and a free split with $p\ne q$. In the field chart of §4 choose an open neighbourhood $O$ where the coordinate lies in a smaller interval compactly inside the free interval, taking its full orbit before quotient. Only the smooth distinct locus and the double stratum meet it: the punctured axes have endpoint coordinates. The marks are distinct and there are no contracted tails over these curves. On $a^{-1}O$ each field record has just one sampling record. Conversely each of these sampling records determines its field record even among records outside $O$: the law recovers the weighted curve and all surviving metrics, hence the actual turns at the two supplying flags, not just their values modulo one. Loss of a supplier changes the support. Thus $a^{-1}O$ is open and saturated for both compact quotient maps. Their restrictions are bijective quotient maps onto open images.

Consequently the neighbourhood of §4 occurs also here. The ordered flags have trivial stabilizer for a general choice as there; any exchange moves the chosen record to a disjoint chart after shrinking. The vertex sheet has neighbourhood $\mathbb R^{2D-3}\times\operatorname{cone}(S^1\times S^1)$. The odd-dimensional locus of nonzero local homology in degree $2D-1$ excludes even an abstract homeomorphism as in 3.

#### 25. What two unlocated points detect

To obtain an obstruction it suffices on the parallel graph to restrict the free interval to $0<p<\min(1,m)$. On a sphere one can always choose the chain to have this property as well. Use §10 to make the two end groups positive-weight labels with heavy sums and put the nonpositive labels in the middle. Reduce the first group to a minimal heavy subset, moving its other positive labels to the second end. Since each weight is at most one, the first end has supply at most one. With supplies $d_1,d_2$, the interval $\max(0,m-d_2)<p<\min(m,d_1)$ is nonempty since $d_1+d_2=m+V$, and $p<1$ there. All these witnesses are stable and persist under weighted reduction.

Fix such a two-node curve $s$, with disjoint marked and node flags. We compute on its entire free interval, before the restriction to $p<1$. For a free split the unscaled limit on the area support is a hyperbolic surface or two surfaces with the tips of turns $p$ and $q=m-p$ identified. Denote this space by $W_p$, using its induced length distance. Consider its unnormalized area of ordered pairs of distance at most $r$, denoted $B_p(r)$. We compare **two fixed** free splits $p,p'$ at $s$. For small radii subtract the area $2\pi V$ times the hyperbolic disk area $2\pi(\cosh r-1)$. Outside small disjoint tip and cusp neighbourhoods there is no correction, by positive injectivity radius on compact regular subsets. The end charts are exact by Feng, Shi and Xu, Theorem 1.2 (an ordinary mark is a regular point). At singularities other than the identified tips the corrections agree: use matching embedded cone disks and isometric cusp tails, shrinking to inner neighbourhoods so the balls in question stay in the chosen charts. The compact remainder has a positive uniform disk radius for this pair of surfaces. The two disks at the identified tips may likewise be taken embedded before identification; when both belong to one surface a path leaving their larger neighbourhood cannot create a shortcut at these radii.

For a single turn $b>0$ use hyperbolic polar coordinates with angular period $2\pi b$ and area element $\sinh R\,dR\,d\phi$. For radial coordinates $R,S$, the angular width available to the second point is $2\pi b$ if $R+S\le r$ and zero if $|R-S|>r$. Otherwise it is $2\min(\pi b,\alpha)$ where
$$
 \alpha=\arccos\frac{\cosh R\cosh S-\cosh r}{\sinh R\sinh S}.
$$
In this range a minimizing segment of length at most $r$ cannot hit the tip. A minimizer exists in the proper completed model cone and develops to a hyperbolic chord with lifted angular change of absolute value less than $\pi$. Conversely the chord for such a change lifts. Project the interval of allowed changes modulo $2\pi b$, counting its union, not its multiplicity. For $R+S\le r$ one can go through the tip. Compare with period $2\pi$ for the **second** angle, keeping the actual integration over the first. The full-width correction is $4\pi^2 b(b-1)I(r)$ with $I(r)=\int_{R+S\le r}\sinh R\sinh S\,dR\,dS$. The two cross directions at the identification contribute $8\pi^2pq I(r)$, since distance is the sum of the radii there. The combined term is $4\pi^2(m^2-m)I(r)$, independent of the split.

In the remaining region the correction is
$$
 -4\pi b\int_{|R-S|<r<R+S}(\alpha-\pi b)_+\sinh R\sinh S\,dR\,dS .
$$
This is zero for $b\ge1$. For $0<b<1$ it is $-4\pi r^4 G(b)+o(r^4)$, where
$$
 G(b)=b\int_{|u-v|<1<u+v}\left(\arccos\frac{u^2+v^2-1}{2uv}-\pi b\right)_+ uv\,du\,dv
$$
over positive $u,v$; put $G(b)=0$ for $b\ge1$. Indeed on the support, $(1-\cos(\pi b))\sinh R\sinh S\le \cosh r-1$, and $|R-S|\le r$, so $R,S=O_b(r)$. Now scale by $r$ and use dominated convergence. Consequently
$$
 B_p(r)-B_{p'}(r)=-4\pi r^4\big(G(p)+G(m-p)-G(p')-G(m-p')\big)+o(r^4).
$$

To evaluate $G$ integrate the positive part over angles $\theta\in[\pi b,\pi]$. At fixed $\theta$ substitute $v=tu$ in the ellipse $u^2+v^2-2uv\cos\theta<1$, removing $u+v\le1$. This gives
$$
 G(b)=b\int_{\pi b}^{\pi}\left(\frac14\int_0^\infty\frac{t\,dt}{(1+t^2-2t\cos\theta)^2}-\frac1{24}\right)d\theta,\qquad 0<b<1.
$$
For $0<\theta<\pi$, shifting $t$ by $\cos\theta$ gives
$$
 \int_0^\infty\frac{t\,dt}{(1+t^2-2t\cos\theta)^2}
 =\frac1{2\sin^2\theta}+\frac{(\pi-\theta)\cos\theta}{2\sin^3\theta}.
$$
Integrating in $\theta$ gives
$$
 G(b)=\frac b{16}\big((\pi-\pi b)\csc^2(\pi b)+\cot(\pi b)\big)-\frac{b(\pi-\pi b)}{24},\qquad 0<b<1,
$$
while $G(b)=0$ for $b\ge1$. This truncated function is convex, with $G''(b)>0$ for $0<b<1$. Indeed write $f(z)=\pi z\cot(\pi z)=1-\sum_{n\ge1} c_n z^{2n}$ for $|z|<1$. Then $zf'=f-f^2-\pi^2z^2$, so $c_1=\pi^2/3$ and $(2n+1)c_n=\sum_{j=1}^{n-1} c_jc_{n-j}>0$ for $n\ge2$. In terms of $u=1-b$, the formula for $16\pi G$ becomes $b(-f'(u)-2c_1u)$, hence
$$
 16\pi G(b)=\sum_{n\ge2}2nc_n b(1-b)^{2n-1} .
$$
This gives $C^2$ contact with zero at one. For $1/2\le b<1$ all summands have nonnegative second derivative and those with $n>2$ have positive second derivative: for $k=2n-1$ the factor is $k(1-b)^{k-2}((k+1)b-2)$. For $0<b\le1/2$ expand instead at $b=0$. This gives
$$
 16\pi G(b)=b^{-1}+\sum_{n\ge2}c_n\big((2n-1)b^{2n-1}-2nb^{2n}\big)-c_1 b.
$$
In the second derivative the coefficient of $(2n-1)c_nb^{2n-3}$ is $(2n-1)(2n-2)-4n^2 b$, positive for $n\ge3$ and at least $-2$ for $n=2$. Thus $(16\pi G)''\ge2/b^3-6c_2b\ge16-3\pi^4/45>0$.

On $W_p$ the expectation $Q_r$ is $\int_0^r B_p(s)\,ds/(r(2\pi V)^2)$. Its difference between two free splits is therefore
$$
 Q_r(p)-Q_r(p')=-\frac{4\pi r^4}{5(2\pi V)^2}\big(G(p)+G(m-p)-G(p')-G(m-p')\big)+o(r^4).
$$
For $0<p<m$, put $z=\min(p,m-p)$. Then $G(p)+G(m-p)=G(z)+G(m-z)$ is strictly decreasing as a function of $z$ up to $\min(1,m/2)$, and zero when $z\ge1$. Indeed $G'$ is strictly increasing on $(0,1)$ and vanishes on $[1,\infty)$. Thus for $z<z'$ with $z<1$ we have $Q_r(p)<Q_r(p')$ for all sufficiently small positive $r$. For equality of germs use the **exact** angular widths. After cancellation of the common disk term, the other fixed ends and the combined term depending only on $m$, the remaining correction is a sum of two single-turn corrections. Each vanishes identically for a turn at least one, and for a fixed smaller turn its support lies inside the chosen cone disk for all sufficiently small radii. Hence the germs agree if $z=z'$ or if both minima are at least one. Only the difference needed a fourth-order expansion. These assertions compare free splits at the same fixed witness curve, and the radius for a comparison may depend on the pair. In particular any open free interval with $p<1$ contains two values separated by the test. The limiting statistic varies continuously with the free split: restrict the compact joint graph in §24 over the fixed curve to a closed subinterval of free splits, where the sampling record is unique for each field record. The test is continuous even at infinite distance.

#### 26. The obstruction on an arbitrary algebraic model

Fix two such splits at the same curve $s$ with nonzero fourth-order coefficient in the difference. Thus there is an $r_0>0$, chosen before the algebraic model, for which the two values differ at every $0<r<r_0$. Fix $r$ in that range and suppose $Q_r$ extended continuously to some proper finite-type complex algebraic space $X$ with the given algebraic open identification.

Work in a smooth algebraic étale scheme chart of the stack at a lift of $s$. Cut out a smooth algebraic surface $U$ through the lift by $D-2$ regular functions whose differentials complement those of the two analytic node parameters. Shrink about the lift. The node parameters $z_1,z_2$ restrict to analytic coordinates there, and locally the complement of $U^\circ$ (the preimage of the smooth distinct locus) is $z_1z_2=0$. The map $U^\circ\to M_{g,n}\to X$ is algebraic. Its reduced graph closure in $U\times X$ is proper over $U$ and is the graph over $U^\circ$ by separatedness. As in §13, by Chow's lemma for algebraic spaces and resolution with principalization take a smooth surface $Y$ dominating this graph, proper and surjective over $U$, with reduced inverse boundary simple normal crossings and a map to $X$ agreeing with the given map above $U^\circ$.

For each positive irrational slope $a$ in the free sector take a sequence in $U^\circ$ tending to the lift, with $z_1=e^{-aN}, z_2=e^{-N}$. Lift to $Y$ and pass to a cluster point by relative properness. Each pulled-back $z_i$ is a unit times a monomial in the boundary equations since its zeros lie in the inverse boundary. At a single branch both orders would be positive integers, forcing a rational limiting log ratio. Thus all these cluster points belong to the finite set of crossings over the lift. A continuous extension pulled back from $X$ could have only finitely many limits along these slopes. But $p=m/(1+a)$ ranges over a dense subset of the free interval by (16). A continuous function on this interval taking only finitely many values on a dense subset is constant, a contradiction. A continuous extension of the full unlocated distance law would extend $Q_r$ by integration. This proves the remaining implication and the single-statistic assertion.

**References**

- [Question] [Chen and Mullane, A tale of two volumes of moduli spaces](https://arxiv.org/abs/2603.07318v1) — pp. 6–8 and §2.8, Problem 2.4(2), p. 11: intersection-theoretic motivation and the compactification question.
- [Comparison] [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — p. 3, discussion after Conjecture 1.2: possible extension with singularities.
- [Result] [Mondello, Poisson structures on the Teichmüller space of hyperbolic surfaces with conical points](https://arxiv.org/abs/0812.1602v2) — §2, Definition 2.2 and Theorem 2.4: uniformization for nonnegative turns, including cusps; not the signed flat end parameters.
- [Result] [Hubbard and Koch, An analytic construction of the Deligne–Mumford compactification of the moduli space of curves](https://arxiv.org/abs/1301.0062v1) — §§8–10, Theorems 9.11 and 10.1, Proposition 12.2, Corollary 12.3 and Theorem 13.1: plumbing charts, finite quotients and the analytic identification with the stable-curve compactification.
- [Result] [Maxim and Schürmann, Constructible sheaf complexes in complex geometry and applications](https://arxiv.org/abs/2105.13069v2) — §2.1, pp. 5–8, Example 2.7(3): Whitney stratifications and constructibility of the rational dualizing complex, applied to the local homology of the vertex sheet.
- [Result] [Hassett, Moduli spaces of weighted pointed stable curves](https://arxiv.org/abs/math/0205009v1) — pp. 3–4 and 21–23, Theorems 2.1 and 4.1: positive rational weights, projective coarse space and reduction of families.
- [Result] [Kresch and Vistoli, On coverings of Deligne–Mumford stacks and surjectivity of the Brauer map](https://arxiv.org/abs/math/0301249v1) — Theorem 2.1 and its proof for the finite flat scheme cover of the stable quotient stack; Lemma 3.2 for descent of a line-bundle power.
- [Result] [Bierstone and Milman, Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant](https://arxiv.org/abs/alg-geom/9508005v2) — Theorems 1.6 and 1.10, pp. 5–7, and universality on p. 11: resolution and principalization in characteristic zero.
- [Result + Comparison] [Anagnostou and Norbury](https://arxiv.org/abs/2212.13701v4) — the sub-turn Petersson cometric (11); compare Theorem 1.3 for the reference completion without the flow term.
- [Comparison] [Botero and Burgos Gil](https://arxiv.org/abs/2004.14045v2) — Theorem A, p. 4, on continuous intersections of nef toroidal b-divisors.
- [Comparison] [Botero, Burgos Gil, Holmes and de Jong](https://arxiv.org/abs/2112.09007v1) — Theorem C, p. 8, on the Chern–Weil identity for plurisubharmonic metrics with almost asymptotically algebraic singularities. The signed forms here are treated by differences and mixed comparisons.
- [Result] [Feng, Shi and Xu, Isolated singularities of conformal hyperbolic metrics](https://arxiv.org/abs/1711.01018v2) — Theorem 1.2, p. 2: exact cone and cusp charts in §25.
- [Comparison] [Greven, Pfaffelhuber and Winter](https://arxiv.org/abs/math/0609801v3) — (2.4)–(2.5): distance-matrix distributions in the Gromov-weak topology.
- [Comparison] [Depperschmidt, Greven and Pfaffelhuber, Marked metric measure spaces](https://arxiv.org/abs/1101.4213v1) — Definitions 2.3–2.4 and Theorem 1: marked distance-matrix distributions with a fixed mark space. Here the ordered locations are taken on the varying weighted curve modulo one finite group.
- [Comparison] [Divakaran and Gadgil](https://arxiv.org/abs/1510.05777v1) — §4, especially §4.2 and Theorem 4.8: a distance-measure approach to cusp curves. We keep the weighted curve with its branch pairings and orientation.
- [Comparison] [Odaka, Tropical geometric compactification of moduli, I](https://arxiv.org/abs/1406.7772v3) — Theorem 2.4: Gromov–Hausdorff limits of closed hyperbolic surfaces after normalizing the diameter, unlike the unscaled distances here.
- [Comparison] [Kapovitch, Lytchak and Petrunin](https://arxiv.org/abs/1705.04767v3) — §1.2 and Example 1.14: deviations of ball volumes and nonlinear dependence on the angle at a Euclidean cone. Section 25 includes the cross term between two identified hyperbolic tips.
