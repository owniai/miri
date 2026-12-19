# Proof of boundary tightness and signed intersections on modifications `R-VHGAOMWN.K4`

<!-- navigation -->
[Statement](../README.md) `R-VHGAOMWN.K4` · [T-KZVZAFY2](../../../../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../../../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-RCRJEBTC.1Y](../../../../stable-graph-classes/supporting-results/I-1Y/proofs/main.md) — Compare the determinant order and the hyperbolic weight with the same support function and uniformly bounded mesh potentials.
- [R-VHGAOMWN.D2](../../I-D2/proofs/main.md) — Use the finite horizontal upper bound, the first moment and all local limits before testing the boundary tails.
<!-- /inputs -->

**Argument** **Boundary estimates from the support function.** For a stable dual graph $\Gamma$, put $d_v=2g_v-2+n_v-\sum_{i\mapsto v}t_i$, counting all flags in $n_v$. Write $D_\Gamma b$ for inflow minus outflow. We use both descriptions of the same function from (4.2):

$$
\mathcal F_\Gamma(\ell)=\min_{d+D_\Gamma b\ge0}\tfrac12\sum_e\ell_e b_e^2
=\max_{z\ge0}\left(-\sum_v d_v z_v-\tfrac12\sum_{e=vw}(z_v-z_w)^2/\ell_e\right).
$$

Take positive lengths here, contracting zero lengths first. A vertical divisor realizes the dual bound up to rounding. The cylinder estimate works with any feasible flow in the minimum. Together they control the **first** curvature pushforward; we will need a separate comparison for all higher ones.

**Flow estimates used here.** We spell out the bounds behind the support and weight comparisons of (4.2)–(4.6). In the maximum the common minimum of $z$ must be zero since $\sum d_v=V>0$. A maximum exists by the quadratic cost of differences on a connected graph. Put $b_e=(z_{\rm head}-z_{\rm tail})/\ell_e$. The one-sided derivative conditions give $d+D_\Gamma b\ge0$ with equality where $z_v>0$. Completing squares proves the equality of values. A cut at any intermediate potential shows $|b_e|\le\sum_v(d_v)_+$: all flow across the cut leaves its lower side. Thus $\max z_v=O(\sum\ell_e)$.

In the integral-flow ideal (4.3) the mesh has step $1/a$, the marking ratios rounded down, and exponents $j_e^2$ for integral flows $j$ in units of that step. For its scaled order $F_a$ the bound needed from (4.4) is

$$
|F_a(\ell)-\mathcal F_\Gamma(\ell)|\le (C/a)\sum\ell_e .
$$

Indeed increasing the vertex masses by $O(1/a)$ changes the real optimum by at most the right side by testing the old maximizing potential. At the rounded masses a real optimal flow multiplied by $a$ can be rounded within one on every edge: add edges carrying the nonnegative final masses to a sink so the balances are integral. Fractional edges cannot have a vertex of valence one in their subgraph. Adjust around an undirected cycle of them, respecting the original floors and ceilings, until one more edge is integral; repeat. Boundedness of the initial real flow gives the estimate. For the monomials one can discard directed cycles by subtracting the smallest flow on each cycle (orient edges in the direction of flow). The remaining $|j_e|$ are $O(a)$ by the cut bound in a topological ordering, so only polynomially many monomials are needed. Inverting smoothing coordinates for edges being contracted gives the contracted ideal: a feasible flow on the contraction lifts by distributing the final mass within each contracted block along a spanning tree.

For clarity the weight in (4.5) can be taken locally as $(2a^2)^{-1}\log\sum_j|\prod_e s_e^{j_e^2}|^2$. It is $-F_a(l)+O(1)$ and the weights differ by $O(1)$ on overlaps of smaller charts: after removing invertible factors the ideals agree, and each exponent is $O(a^2)$. To glue these or the local weights $v_i$ in Appendix B use the operation of (4.6),

$$
M^{-1}\log\sum_i \zeta_i^2\exp(M(v_i-p_i)),\qquad M\ge1 .
$$

Use smooth cutoffs equal to one on smaller cores covering the base, with smooth penalties $p_i\ge0$ zero there and larger than the overlap bound plus one wherever the cutoffs vary. On orbifold charts sum over the finite branches with invariant choices. The result differs from each local weight by $O(1)$ and has curvature bounded below by $-C H$. Indeed the log sum has the averaged Hessian plus a nonnegative variance. The possibly singular Hessian of $\log\zeta_i^2$ multiplied by $\zeta_i^2$ is bounded below by a smooth negative form and its exponential factor relative to a core term is at most $e^{-M}$ where needed. This estimate extends at cutoff zeros by continuity. Use $M=2a^2$ for the mesh: on principalization the common logarithmic divisor term factors out leaving a smooth weight, with the same lower curvature bound by continuity. Denote the glued function on $B$ by $\lambda_a$; thus $\lambda_a=-F_a(l)+O(1)$ and the smooth remainder of $dd^c\lambda_a$ represents $-[Z_a]$.

**The determinant gives a lower bound.** On ${\overline B}$ set $\mathcal D_k=\det R\pi_*L_k$ and use the ambient bundle $\mathcal H_k=\pi_*{\omega_{\log}}^k$, locally free for $k\ge2$ by duality. Equivalently $R\pi_*L_k$ is the two-term complex of $\mathcal H_k$ mapping to the bundle of marking jets of lengths $m_i$, by the restriction sequence. This description commutes with base change. Contracting a top wedge in $\mathcal H_k$ against the maximal minors of the jet map extends the determinant inclusion over $B$ to $\mathcal D_k\to\bigwedge^r\mathcal H_k$. Let $\mathcal I_k$ be its coefficient ideal. Write $xy=s_e$ in the node charts.

**Proposition 8.1.** For every divisorial valuation $\nu$ centered over the boundary, with $\ell_e=\nu(s_e)$,

$$
k^{-2}\nu(\mathcal I_k)\ge {\mathcal F_{\Gamma}}(\ell)-C\left(k^{-1}+\|{\boldsymbol{m}}/k-t\|_\infty\right)\sum_e\ell_e .
$$

*Proof.* Work at the generic point of the divisor on a model extracting it, using the graph of the fiber there (and splitting its branches étale locally). Over this DVR the free module $\pi_*L_k$ injects on reduction into sections of the special fiber. Multiplication by the marking equations is generically nonzero on every component, so its image in $\mathcal H_k$ is saturated. By the jet complex and Smith form the order of the determinant map is therefore $\operatorname{length}R^1\pi_*L_k$, each summand $R\xrightarrow{s^a}R$ in degrees zero and one contributing $a$. This computes the order after any modification.

Resolve $xy=s^{\ell_e}$, subdividing each edge into unit edges. The length is unchanged. Indeed for $\ell>1$ blow up $(x,s)$: the two affine charts have $xv=s$ and $uy=s^{\ell-1}$ with $v=s/x$, $u=x/s$. On their overlap every Laurent polynomial in $u$ over the DVR is a sum of functions from the two charts. Thus $R^1$ of the structure sheaf is zero at this step, while the direct image is the structure sheaf by normality. Iterate on the second chart and use local triviality of the pulled-back line bundle. The calculation also holds after étale localization. For an effective vertical divisor $Z=\sum z'_v C_v$ on the regular model, $H^1(L_k)$ surjects onto $H^1(L_k|_Z)$. To compute the Euler characteristic add components one at a time: adding $C_v$ to $Z_0$ contributes $\deg_{C_v}L_k-Z_0\cdot C_v+1-p_a(C_v)$, with $2p_a(C_v)-2=(K_{\rm rel}+C_v)\cdot C_v$. Since the full fiber has intersection zero with each component, this gives

$$
\nu(\mathcal I_k)\ge-\chi(Z,L_k|_Z) =-\sum_v(\deg_{C_v}L_k)z'_v -\tfrac12\sum_{e=vw}(z'_v-z'_w)^2+\tfrac12 K_{\mathrm{rel}}\cdot Z .
$$

Interpolate the maximizer of (4.2) linearly on the chains and take $z'_v=\lfloor kz_v\rfloor$. Before rounding the squared slopes sum to $k^2$ times the dual quadratic sum. Each unit slope is $O(k)$ and changes by at most one. On the added bridges both degrees vanish. On the original vertices use $\deg L_k=kd_v+O(k\|{\boldsymbol{m}}/k-t\|_\infty)$ and $\max z'_v=O(k\sum\ell_e)$. Thus the slope rounding and canonical term each cost $O(k\sum\ell_e)$ and the degree error costs $O(k^2\|{\boldsymbol{m}}/k-t\|_\infty\sum\ell_e)$.

**The hyperbolic metric gives an upper bound.** Use $L=K_\pi+\sum(1-t_i)x_i$ on the stable family. We choose a smooth representative $\delta_0$ of $\delta=\tfrac12\pi_*c_1(L)^2$ and write $\Omega=\delta_0+dd^c\Psi$ on $B$ as follows.

Take smooth background curvatures on the summands of $L$, giving $\theta_0$. The current $\pi_*\theta_0^2/2$ has bounded local potentials even at the boundary. For two summands with curvatures $\theta_1,\theta_2$ use a local meromorphic section $s$ of the first bundle on the family whose zeros and poles are disjoint sections off the nodes (take a difference of sufficiently ample twists with transverse divisors on the central fiber, then shrink the chart). By Poincaré–Lelong,

$$
\pi_*(\theta_1\theta_2)=\pi_*([\operatorname{div}s]\theta_2)-dd^c\pi_*(\log\|s\|^2\,\theta_2).
$$

The first term has a smooth local potential by restriction. The last integral is bounded: the logarithms at horizontal sections are uniformly integrable, and near the nodes the log norm is bounded and smooth curvature has bounded absolute fiber mass by the cylinder estimate below. Patch the bounded potentials by a smooth partition of unity to a function $b_0$. Their differences are pluriharmonic distributions, hence smooth, so $\delta_0=\pi_*\theta_0^2/2-dd^c b_0$ is smooth. Make these choices bilinearly for the fixed summands. Work in finite orbifold charts, averaging over stabilizers. Add $b_0$ to the potential in (6.1) to obtain $\Psi$.

**Proposition 8.2.** Approaching a fixed nodal curve, with $l_e=-\log|s_e|^2$ and $l_*=\sum l_e$, one has $\Psi\le{\mathcal F_{\Gamma}}(l)+o(l_*)$ at arbitrary relative rates.

*Proof.* For a smooth total-space background use the weight difference $w$ of (6.1). Integration by parts gives

$$
\Psi=\int_C w\,\theta_0-\tfrac12\mathcal D(w)+O(1),\qquad \mathcal D(w)=\frac{{\mathrm i}}{2\pi}\int_C\partial w\wedge\bar\partial w . \tag{8.1}
$$

The bounded term is $b_0$. Integration by parts at the cusps follows from the $O(1/l)$ cylindrical gradient and $O(1+\log l)$ weight in the local convergence proof.

Cut each neck at radius $r_0$. Its cylinder has length $T_e=\log(r_0^2/|s_e|)$. On each thick component choose a probability average $a_v$ of $w$ on an interior disk away from the marks. Writing hyperbolic area as $e^w{\,\mathrm{d}} R$ in the background gives $a_v\le C$ by Jensen, since $\int e^w{\,\mathrm{d}} R=2\pi V$ and ${\,\mathrm{d}} R$ dominates smooth area there. The two end means $M_\pm$ differ from the corresponding $a_v$ by $O(\sqrt{\mathcal D(w)})$ by the trace and Poincaré inequalities. On the cylinder

$$
\mathcal D_e(w)=\frac1{4\pi}\int(|w_s|^2+|w_\theta|^2){\,\mathrm{d}} s\,{\,\mathrm{d}}\theta \ge \frac{(M_+-M_-)^2}{2T_e},\qquad 2T_e=l_e+4\log r_0 .
$$

Assign each half-cylinder to its adjacent component. The background masses of the enlarged pieces tend to $d_v$ and sum to $V$. Indeed smooth curvature in $x,y$ has absolute density bounded by $C(e^{-2s}+e^{-2(T_e-s)})$ in the cylinder. The circle mean at distance $s$ from its end changes by at most $\sqrt{2s\mathcal D_e}$, and the mean-zero part is controlled by the angular derivative. Integration with this exponential bound and thick-part Poincaré give

$$
\int_C w\,\theta_0=\sum_v d_v a_v+ (O(1)+o(\sqrt{l_*}))\sqrt{\mathcal D(w)}.
$$

Subtract a common average in the mass errors. By connectedness, each difference is $O(\sqrt{1+l_*}\sqrt{\mathcal D(w)})$.

For an optimal flow use the upper bound on $a_v$ against the nonnegative final masses. Then

$$
\sum_v d_v a_v\le C+\sum_e b_e(a_{\mathrm{tail}}-a_{\mathrm{head}}) \le C+\left(\sqrt{\sum_e2T_e b_e^2}+C\right)\sqrt{\mathcal D(w)} .
$$

The last step uses the cylinder inequality and bounded flows. Since $2T_e=l_e+O(1)$, the coefficient of $\sqrt{\mathcal D(w)}$ after all errors is at most $\sqrt{2\mathcal F_\Gamma(l)}+O(1)+o(\sqrt{l_*})$. Maximize the resulting quadratic in $\sqrt{\mathcal D(w)}$ in (8.1). Its leading value is ${\mathcal F_{\Gamma}}(l)$.

**Why the two estimates suffice.** Suppose $D>0$. On a common smooth projective modification principalize the graph ideal $\mathfrak a_a$ and the determinant ideal $\mathcal I_k$ using Bierstone–Milman principalization, without changing $B$. Apply it to the product: each factor then has a fractional inverse. On the compact orbifold take the maximum invariant over all charts at each stage. The centers agree under chart isomorphisms by canonicity; restricted to a chart this is the local construction with empty steps omitted. Termination follows on a finite relatively compact cover (an infinite sequence would visit one compact chart infinitely often). Write $P_k$ for the divisor of $\mathcal I_k$. Dividing the Plücker coordinates by their common factor extends $E_k$ as a subbundle $\mathcal E_k$ of the pulled back $\mathcal H_k$, with $\det\mathcal E_k=\mathcal D_k(P_k)$. Denote the modified base by $B_k$ and keep $p$ for the projection from ${\mathbb P}\mathcal E_k$. All intersection numbers are unchanged by further pullback.

**Four positive forms.** Fix a Kähler form $H$ on $\overline B$, using its pullbacks without changing notation. Take $\tau\ge1$ equal in boundary charts to $\sum_e\log l_e+O(1)$ so that for small $c>0$, $\Lambda=H-c{dd^c}\tau$ is comparable to

$$
H+{\mathrm i}\sum_e\frac{{\,\mathrm{d}} s_e\wedge{\,\mathrm{d}}\bar s_e}{|s_e|^2 l_e^2}, \qquad {\mathrm i}\partial\tau\wedge\bar\partial\tau\le C\Lambda . \tag{9.1}
$$

Indeed patch the local sums by a partition of unity. Replacing $l_e$ by $l_e$ plus a smooth function changes the first and second derivatives of $\log l_e$ by terms of lower order in the cusp directions, absorbed by a small multiple of the cusp form plus a smooth bound. Then $\Lambda^D$ is integrable. To bound the squared Teichmüller norm by $C\Lambda$, interpolate a variation $\dot s_e/s_e$ from one end of the collar to zero at the other linearly in log radius, and use smooth trivializations on the thick pieces.

In the collar the resulting Beltrami coefficient is $O(|\dot s_e|/(|s_e|l_e))$; the complementary pieces, with fixed local coordinates on the boundary circles, cost $O(\|v\|_H)$. For a sufficiently large fixed $C$ put $c_k=Ck/r$. By Lemma 6.2 the form $A=\alpha_k/k+c_k\Lambda$ is positive on $p^{-1}B$. For a positive form $P$ of the same vertical class write

$$
M_j(P)=k^{m-j}p_*P^{m+j},\qquad M_0(P)=1 .
$$

We record exactly what is needed of a smooth comparison metric.

**Lemma 9.1.** There is a Hermitian norm on $\mathcal E_k$ such that $F=k^{-1}{dd^c}\log\|q\|^2+c_k H$ is semipositive on ${\mathbb P}\mathcal E_k$. Over $B$ one has $A-F={dd^c} u$ with $u\ge-C'(1+\tau)$ and

$$
M_1(A)-M_1(F)={dd^c} v,\qquad |v|\le C'(1+\tau), \tag{9.2}
$$

$$
E_j:=k^{m-j-1}\int_{p^{-1}B} u_+\! \sum_{i=0}^{m+j} A^i F^{m+j-i}\Lambda^{D-j}\le C_j \quad (0\le j<D). \tag{9.3}
$$

Here $u_+=\max(u,0)$ and the constants are uniform in $k$.

The proof in Appendix B uses evaluations on the thick part. At a cusp a pointwise upper bound on $u$ can grow like $\log k$. The integral bound (9.3) is what allows us to sum the errors from changing $O(k)$ factors.

**Leading determinant class.** Put $\delta_k=k^{-2}c_1(\mathcal D_k)$ and $\epsilon_k=k^{-1}+\|{\boldsymbol m}/k-t\|_\infty$. We need smooth representatives $\delta_{k,0}=\delta_0+O(\epsilon_k)$ in every fixed norm. Here is a finite-difference computation. Write $W_0=\omega_{\log}$ and $d(k)=c_1(\det\mathcal H_k)$. Restriction of $W_0$ to a marking is trivial by residue. Thus the jet filtration and the self-intersections of the sections give

$$
k^2\delta_k=d(k)-\sum_i\binom{m_i}{2}\psi_i,\qquad
2\delta=\kappa_1-\sum_i t_i^2\psi_i,\qquad \kappa_1=\pi_*c_1(W_0)^2 .
$$

Choose $h$ large so that $W_0^h$ is generated on every fiber. Indeed its degree on every component grows at least as $h$, so on the normalization one can prescribe values at all branches of nodes and at one further point by curve Riemann–Roch, then match the values. Pull back to the total space of $\mathcal H_h\oplus\mathcal H_h$. The two universal sections cut out a complete intersection $Z$ of codimension two on the pulled-back curve, since their evaluations are independent linear coordinates at each point. Over codimension-one points of the new base $Z$ is finite: containing an entire component imposes at least two conditions even over a fixed curve.

Tensor the two-section Koszul resolution of $\mathcal O_Z$ by $W_0^{k+2h}$, $k\ge2$. Its three bundle terms have no higher direct images by duality since each component has negative degree for the Serre dual twist. The pushed complex, ending in degree zero, is generically exact; its determinant has divisor $\pi_*[Z]$. Indeed over each divisorial DVR its only cohomology is the restriction to the finite scheme pushed forward in degree zero, and the determinant order by Smith form is its length, unchanged by the line twist. Hence, omitting pullbacks,

$$
d(k+2h)-2d(k+h)+d(k)=\pi_*[Z]=h^2\kappa_1 .
$$

Pullback is injective by the zero section. Summing on each residue class modulo $h$ gives $d(k)=k^2\kappa_1/2+O(k)$, the error a combination of fixed classes with $O(k)$ coefficients. Taking fixed smooth representatives gives the required estimate.

For $C$ sufficiently large take

$$
W_k=M_1(A)+\Lambda=(C+1)\Lambda-T_{k,1}, W=(C+1)\Lambda-\Omega,
$$

$$
Q_k=S+H,\quad S=M_1(F), G_a=(C+1)H-\delta_0+{dd^c}\lambda_a.
$$

The coefficient $C$ comes from $(m+1)c_k/k=C$. Here $W_k,W\ge\Lambda$ on $B$ by positivity and local convergence and $Q_k,G_a$ are smooth semipositive on the modification. By the normal-frame trace computation of (7.3) and the smooth part of the mesh curvature on the modification,

$$
[S]=C[H]-\delta_k-[P_k]/k^2,\qquad [G_a]=(C+1)[H]-\delta-[Z_a]. \tag{9.4}
$$

In particular $G_a$ uses the normalization of the scaled mesh divisor. The common resolution is for comparing classes only: $W_k,W$ are defined on $B$ independently of $a$ and the norm used for $Q_k$ is restricted from the ambient bundle.

For a strongly positive smooth closed form $\eta$ on ${\overline B}$ of complementary bidegree write $I_j(P)=\int P^j\eta$ on the domain of $P$. We claim that, with a fixed $M$ and $e=a^{-1}+\epsilon_k$,

$$
I_j(W_k)\le I_j(Q_k)\le I_j(G_a+MeH) \le I_j(W+2MeH). \tag{9.5}
$$

In fact the last comparison costs only $M/a$ beyond the common shift on both sides. The constants are uniform on compact angle sets.

**An elementary comparison.** If $P=Q+{dd^c} h$ with $h\to+\infty$ off compact sets and $P,Q$ positive with continuous local potentials, then $I_j(P)\ge I_j(Q)$. Take a decreasing cutoff $\chi$ equal to one below $T$ and zero above $T+1$, with primitive $J$ zero above $T+1$. Concavity gives

$$
{dd^c}\left(J(h)\sum_{l<j}P^lQ^{j-1-l}\right) \le\chi(h)(P^j-Q^j).
$$

Use the continuous product argument preceding (6.4), then integrate against $\eta$ and let $T$ increase. For a compact base use Stokes. Write $L_\partial=-\log\|s_\partial\|^2$ for the reduced boundary in a smooth metric with curvature $\Theta_\partial$. Thus on $B$, ${dd^c} L_\partial=\Theta_\partial$ and $L_\partial=l_*+O(1)$.

**First inequality (in fact equality).** By (9.2), $W_k-Q_k={dd^c} h_k$ with $h_k=v-c\tau=O(1+\tau)=o(L_\partial)$ near the boundary. Compare $Q_k+\gamma M H$ with $W_k+\gamma(MH-\Theta_\partial)$ using $\gamma L_\partial-h_k$ and let $\gamma\downarrow0$. Here $M H\ge\pm\Theta_\partial$, so one may simply drop the extra semipositive term on the smaller side. The same comparison works in reverse with $\gamma L_\partial+h_k$: adding smooth $\gamma M H$ on the $W_k$ side is harmless since $W_k$ dominates a fixed positive multiple of $H$. This argument also applies to positive sums with potentials differing by $O_k(1+\tau)$ when one sum extends smoothly on the modification and the interior sum dominates a multiple of $H$.

**Second inequality.** By Proposition 8.1 and (4.4), the divisor $P_k/k^2-Z_a+C'e\partial$ is effective. Indeed at any prime over the boundary the coefficients of $Z_a$ and of the pulled back $\partial$ are exactly $F_a(\ell)$ and $\sum\ell_e$. Thus $[G_a+MeH-Q_k]$ splits into this effective divisor and the pullback of the class represented by $\delta_{k,0}-\delta_0+MeH-C'e\Theta_\partial$, semipositive for large $M$. Factor the difference of powers against the semipositive mixed factors. This also bounds $I_j(Q_k)$ and $I_j(G_a)$ by a fixed constant, by dropping their respective effective subtractions in (9.4). Local convergence and exhaustion now give $I_j(W)<\infty$. On compact subcharts continuous-potential powers of $W_k$ agree with coefficient powers for large $k$ by convolution in $L^{2D}$.

**Last inequality.** Proposition 8.2, (4.4) and (4.5) imply that for fixed $a$ and sufficiently large fixed $B_0$,

$$
-\Psi-(C+1)c\,\tau-\lambda_a+(B_0/a)L_\partial\longrightarrow+\infty \qquad\text{when }\Lambda=H-c{dd^c}\tau.
$$

The Hessian equals $W-G_a+(B_0/a)\Theta_\partial$ on $B$. Compare $W+(M/a)H$ to $G_a+(MH-B_0\Theta_\partial)/a$ and drop the extra semipositive summand on the latter side. This proves the last inequality even with any common semipositive multiple of $H$ added to both sides.

Taking the upper limit in $k$ and then letting $a\to\infty$, local convergence supplies the reverse inequality by exhaustion. In particular, for $j=D$ and $\eta=1$,

$$
\int_B W_k^D\to\int_B W^D,\qquad \lim_{T\to\infty}\limsup_k\int_{\tau\ge T} W_k^D=0 . \tag{9.6}
$$

Keeping $a$ fixed while $k\to\infty$ also gives $|I_j(W)-I_j(G_a)|=O_\eta(1/a)$ by expansion. The constants are uniform for tests of bounded norm by the preceding mass bounds and domination by powers of $H$.

**Recovering signed intersections.** For every $0\le j\le d$ and smooth closed pure-type test $\eta$,

$$
\int_B W^j(\Lambda^{d-j}-H^{d-j})\eta=0 .
$$

Indeed replace the factors one at a time using $\Lambda-H=-c{dd^c}\tau$. Insert a cutoff equal to one for $\tau<T$ and zero above $2T$. The twice differentiated cutoff is $O(\Lambda/T)$ on the transition band. Moving $dd^c$ to this cutoff costs at most a constant times the tail of $W^D$ there since $\tau\le 2T$. Every real closed test of pure complementary type is a difference of strongly positive ones by adding a multiple of a power of $H$; split complex tests into real and imaginary parts. Expanding $((C+1)\Lambda-W)^d$ therefore yields

$$
\int_B\Omega^d\eta= \int_{B_k}(\delta+[Z_a])^d[\eta]+O_\eta(1/a). \tag{9.7}
$$

The right hand intersection can be taken on any resolution of $\mathfrak a_a$ alone. If every $t_i<1/2$, all $d_v$ are nonnegative: a rational vertex with $h$ incident node branches (counting a loop twice) and $p$ legs has $d_v=h-2+\sum_{i\mapsto v}(1-t_i)$. For $h=1,2$ use $p\ge3-h$; $h\ge3$ is immediate and $h=0$ uses $V>0$. The same holds after rounding $t_i$ down to the mesh. The zero flow then generates the unit ideal in (4.3). Let $a\to\infty$ in (9.7).

**Transferring the tail bound.** Call a family tight if it satisfies the second limit in (9.6). For $R>2$ use one compactly supported cutoff

$$
\chi_R=\chi(\log\tau/\log R),\qquad |dd^c\chi_R|\le C\Lambda/(\tau\log R),
$$

where $0\le\chi\le1$ decreases smoothly from one to zero on $[1,2]$. The bound follows from (9.1); absolute values here mean two-sided form bounds. The factor $1/\tau$ cancels the possible growth of the potentials. For two families with equal finite masses and cutoff integrals differing by $O(1/\log R)$ uniformly in $k$, tightness of one implies tightness of the other: compare their integrals of $1-\chi_R$, which is one for $\tau\ge R^2$.

First compare $P=Q_k+\Lambda$ with $P'=W_k+\Lambda$. The integral of $(P+P')^D$ is uniformly bounded: by the first comparison above it equals that of $(2Q_k+2H)^D$, bounded by (9.4) and effectivity. Indeed the potential difference is $h_k-2c\tau$. In $\int_B\chi_R(P^D-(P')^D)$ telescope, moving $dd^c$ from $-h_k$ to $\chi_R$. By (9.2) the cost is at most $C\int_B(P+P')^D/\log R$. Increasing $R$ to infinity gives equality of total masses for each $k$. Since $(P')^D\le2^D W_k^D$, (9.6) gives tightness of $P^D$.

Now consider

$$
\nu_{j,l}=k^{m-j}p_*(A^l F^{m+j-l})\Lambda^{D-j},\qquad 0\le l\le m+j .
$$

At $l=0$ the Hermitian estimate (B.1) bounds these measures by $S^j\Lambda^{D-j}\le P^D$. At $j=0$ all equal $\Lambda^D$ by the vertical class. Induct on $j$ for bounded total masses and tightness uniformly in $l$. In the cutoff integral replace the $l$ factors one by one and move $dd^c$ from $u$ to $\chi_R$. This is legitimate for continuous local potentials by the defining integration by parts for their products. The negative part of $u$ is $O(\tau)$; for the positive part sum first and use (9.3). Thus

$$
\left|\int\chi_R(\nu_{j,l}-\nu_{j,0})\right| \le \frac C{\log R}\left(\frac{l}{k}\max_{0\le s\le m+j-1}\int_B\nu_{j-1,s}+E_{j-1}\right).
$$

The factor $1/k$ is the ratio of consecutive normalizations. In the positive-part estimate the sum over the $l$ replacements is a subsum of $E_{j-1}$ since $k^{m-(j-1)-1}=k^{m-j}$. Only the negative part incurs the factor $l/k$. The right side is $O(1/\log R)$ by induction since $l/k$ is bounded. Letting $R\to\infty$ for fixed $k,l$ gives finite equal masses by monotone convergence; the uniform estimate then transfers tightness.

Finally expand $\alpha_k/k=A-c_k\Lambda$ to obtain

$$
T_{k,d}=(-1)^d\sum_{j=0}^d\binom{m+d}{d-j} (-c_k)^{d-j}k^{j-d} M_j(A)\Lambda^{d-j}.
$$

The coefficients are bounded, and each positive term has trace against $H^{D-d}$ bounded by a fixed multiple of $\nu_{j,m+j}$. This controls the total variation of every coefficient. Exhaustion and Corollary 7.5 prove global $L^1$ convergence to $\Omega^d/d!$. For $D=0$ the fiber mass computation gives both assertions directly.

**Appendix B. A Hermitian comparison near the boundary.**

**A sphere estimate.** For any semipositive $F=k^{-1}{dd^c}\log\|q\|^2+c_k H$ as in Lemma 9.1, a normal holomorphic frame splits $F$ at a base point into the vertical Fubini–Study form divided by $k$ and a horizontal form $B_z$. In direction $v$ its coefficient is $z^*H_v z$ with $H_v\ge0$ on the unit sphere of ${\mathbb C}^r$. For uniform $z$ we have

$$
M_j(F)=k^{-j}\binom{m+j}{j}{\mathbb E}_z B_z^j,\qquad S(v,v)={\operatorname{tr}}(H_v)/k,\quad S=M_1(F).
$$

For any positive base form $H'$ diagonalize $S$ in an $H'$-unitary basis and apply Hadamard to each principal minor of $B_z$. By spectral decomposition, Hölder and the moment of one coordinate, ${\mathbb E}_z\prod_{i=1}^j(z^*H_i z)\le j!\prod_i{\operatorname{tr}} H_i/(r(r+1)\cdots(r+j-1))$. This cancels the binomial coefficient, giving

$$
M_j(F)(H')^{D-j}\le S^j(H')^{D-j}. \tag{B.1}
$$

If an extra $z^*Jz$, $J\ge0$, occurs inside the expectation on the left, multiply the right by $(j+1){\operatorname{tr}} J/(r+j)$. Both bounds extend by continuity to semipositive $H'$.

**A path of norms.** Work on $\mathcal H_k$ in finitely many charts of ${\overline B}$. On each take holomorphic relative coordinate disks covering the thick part, including the rims of the marked disks and node collars, with slightly larger extensions off the marks and nodes. Shrinking the base gives such disks by compactness on the central fiber. Use the sum of the squared $L^2$ norms of the coefficients there. Its $k$th root is uniformly comparable to the supremum $M(q)$ of the squared norm in a fixed smooth log metric, taken to the power $1/k$. Indeed use submean on the disks and the maximum principle in the frames $dx/x=-dy/y$ and $dz/z$ on the remaining pieces. Each component meets a disk, so the norm is positive.

For $0\le s\le1$ augment this squared norm by

$$
\sum_{\text{marks}}\sum_{p=0}^k (k/\max(1,p))^{4ks}|a_p|^2,\qquad q=\left(\sum_{p\ge0}a_pz^p\right)(dz/z)^k .
$$

At $s=0$ comparability to $M(q)$ persists by Cauchy estimates on fixed circles. At each $s$ the augmented norm still controls $M(q)$ from above in the sense $M(q)\le C\|q\|_s^{2/k}$. For all $s$ the $k$th roots are uniformly comparable on overlaps. The coefficient change is triangular, with entries bounded by $C^k$ by Cauchy's formula on a fixed small circle, and weights decrease with order. This explains the order-zero term on the ambient bundle. It vanishes for our sections over $B$.

Apply (4.6) with $M=k$ to the log squared local norms divided by $k$. They are plurisubharmonic by holomorphic evaluation into fixed Hilbert spaces. This gives weights $b_s$ of Hermitian norms, divided by $k$, with $F_s={dd^c} b_s+c_kH\ge0$ after restriction to $\mathcal E_k$, using one common choice of $C$. In (4.6) keep all cutoffs and smooth penalties independent of $s$, possible by uniform comparability. Exponentiating with $M=k$ gives a positive weighted sum of the **squared** local norms, so the glued metric is Hermitian and the Taylor terms below remain rank one or zero.

**Proof of Lemma 9.1.** Put $F=F_0$, $\Delta=b_1-b_0$. Submean for $|q|^{2/k}$ on the enlarged disks bounds the flat area below by a constant times $e^{b_0}$. Normalize $e^{b_1}=1$ for an upper bound. Then $|a_p|^{2/k}\le C'(p/k)^2$ for $1\le p\le k$. At radius $R e^{-l}$ the initial sum through order $k$ raised in modulus to $2/k$ is at most $C''\max_p(p/k)^2 e^{-2pl/k}\le C'''(1+l)^{-2}$. The rest is $O(e^{-2l})$ by Cauchy's estimate on a larger circle. Thus the marked disks cost bounded area. Each node collar costs $O(1+l_e)$ in the log frame. With $cc_k>2$, this gives

$$
A-F={dd^c} u,\qquad u=\log\int |q|^{2/k}-b_0-cc_k\tau,\qquad -C_0(1+\tau)\le u\le C_0+\Delta-\tau .
$$

As $0\le\Delta=O(\log(2k))$, $u_+$ has compact support over $B$ for each $k$.

On the unit sphere for $b_s$ write $\dot b_s=z^*J_s z$. Each Taylor coefficient contributes a matrix of rank at most one bounded by the identity, multiplied after differentiation by $4\log(k/\max(1,p))$. These factors sum to $O(k)$ per chart and mark, so $J_s\ge0$ and ${\operatorname{tr}} J_s=O(k)$.

Set $P=F+{dd^c} u_+$. This is positive by the local maximum rule, equals $A$ where $u>0$ and extends as $F$ near the boundary. In every integral with factor $u_+$ we may thus replace $A$ by $P$. For $h=m+j$ and a fixed smooth closed positive complementary factor $Z$, put $D_s=b_s-b_0+s C_0$. Then

$$
\frac d{ds}\int(D_s-u_+)\sum_{i=0}^h F_s^i P^{h-i}Z
=(h+1)\int(\dot b_s+C_0)F_s^h Z .
$$

Indeed move $dd^c$ from $\dot D_s$ onto $D_s-u_+$ to obtain $F_s-P$ and telescope. Only the path is differentiated; the fixed continuous potential of $P$ is handled by the definition of its products. The left primitive at $s=1$ is nonnegative by $D_1\ge u_+$, and at $s=0$ is the negative of the energy to be bounded. On each projective fiber this gives

$$
k^{m-1}p_*\left(u_+\sum_{i=0}^m A^iF^{m-i}\right) \le \frac{m+1}{k}\int_0^1({\operatorname{tr}} J_s/r+C_0){\,\mathrm{d}} s=O(1).
$$

The same pushforward with $u$ in place of $u_+$ is the potential $v$ in (9.2) by telescoping. Its lower bound follows from that of $u$ and vertical mass $k^{-m}$. Continuity follows by local uniform approximation on the compact projective fibers as in the proof of (7.3).

For (9.3) replace $\Lambda$ by the smooth semipositive $\Lambda_T=H-c{dd^c} h_T(\tau)$ with $h_T$ increasing concave, equal to the identity below $T$ and constant above $2T$. For fixed $k$ and large $T$ this leaves the integral unchanged. Use the energy comparison on the compact projective bundle with $Z=\Lambda_T^{D-j}$. By the extra-factor version of (B.1) with $J=J_s+C_0{\mathrm{Id}}$, $E_j$ is at most a fixed multiple of

$$
\frac{m+j+1}{k}\int_0^1\int_{B_k}M_1(F_s)^j\Lambda_T^{D-j}{\,\mathrm{d}} s .
$$

The inner intersection is bounded by $\int_{{\overline B}}(CH-\delta_{k,0})^j H^{D-j}$ by (9.4) and effectivity. This proves the uniform bound.

### Controlled truncation on the full bundle at zero angles

#### 1. Orders, factors and strategy

Take $\varnothing\ne J\subseteq\{i:t_i=0\}$, $b=|J|$, $m_i=0$ on $J$ and $m_i\ge1$ off $J$, still with $m_i/k\to t_i$. Use $E=\pi_*L_k$, $N=kK-\sum_i m_i$ and $m=N-g$ for the full bundle over $B$. Raising the orders on $J$ to one gives the subbundle $E_+\subset E$ with $N_+=N-b$ free zeros and projective dimension $m_+=m-b$. We work at sufficiently large finite levels, so in particular $N_+\ge2g+1$, $m\ge2b$ and $N\ge6(g+b)$ since $N/k\to V>0$. No lower bound away from zero on the other ratios is assumed.

An ordinary section at $i\in J$ has the form $(\ell_i+O(z))(dz/z)^k$, $\ell_i\ne0$. Its uncut area there has a divergent term $2\pi|\ell_i|^{2/k}\int dr/r$. For factors as in (C1) put

$$
 p_0=2/k,\qquad I(q)=\int_C w_k|q|^{p_0},\qquad \alpha=k\,dd^c\log I,
 \qquad T_d=(-k^2)^{-d}p_*(\alpha^{m+d}).
$$

Write $p_+$ for the projection on the raised-order bundle of lines, $\alpha_+=k\,dd^c\log\int_C|q_+|^{p_0}$ and $T_d^+=(-k^2)^{-d}p_{+*}(\alpha_+^{m_++d})$. Only this last construction uses uncut finite area. Let $d\nu=w_k|q|^{p_0}/I$, let $d\mu$ be hyperbolic area divided by $2\pi V$, and let $Z_q=\sum_{j=1}^N Y_j$ be the free divisor. The convergence in (C3) will be proved even when $D=0$.

We use the end estimates (6.2), Lemma 6.1, the continuous product rules, (6.7), the fiber energy and independent hyperplane sampling in the proof of Lemma 7.1, and the smooth-family estimates of Appendix A from the local concentration argument. We use its finite-area limits on $E_+$ only. To obtain the cut law and the first moment on $E$ we estimate energy one hyperplane at a time. For higher moments the part of each selected disk beyond its deepest free zero contributes a potentially large constant direction. We keep that direction as one rank-one term and project jointly to retained zeros and leading-coefficient ratios. Finally we compare shifted total masses at each finite level before taking any limit at the stable boundary.

**Examples.** In particular one may take the product of $r_i^2/(r_i^2+e^{-2R_{i,k}})$ with $\min_{i\in J}R_{i,k}\to\infty$. Take $r_i^2$ equal to squared defining norms near the sections, positive elsewhere and one outside disjoint neighborhoods. They may vary with $k$, with uniformly bounded $C^2$ logarithmic units in $r_i^2=|z|^2 e^{u_i}$, and bounded $C^2$ logarithms off smaller disks. At a fixed level the factor decays as $O_k(e^{-2l})$ in its own disk. At fixed $z$ the derivatives of the logarithm of the factor through order two are bounded, so $h_k=0$ works. The same holds for $(r_i^2)^{\epsilon_{i,k}}$ with $0<\epsilon_{i,k}\to0$ at any rates, now with decay $O_k(e^{-2\epsilon_{i,k}l})$.

Another choice is $P(-\log r_i-R_{i,k})$ where $0\le P\le1$ is smooth, one below $-1$ and zero above $1$. Here $|P'|^2\le 2\|P''\|_\infty P$ by Taylor's inequality. The derivative terms in (C1) are bounded and supported in $|l-R_{i,k}|\le C$, including for bounded $C^2$ base perturbations of the depths. Off the selected sections these products tend to one in $C^2$. Fixed finite products of such factors at one mark also work, provided there is an integrable cut there: apply the product rule in (C1), using boundedness and Cauchy–Schwarz. These assertions include arbitrarily slow removal.

#### 2. Differential formula and positivity

Write $dA=|q|^{p_0}=\rho_0\,dx\,dy$ locally, $d\widehat\nu=dA/I$, which need not be finite, and $w=w_k$. Use a lift $X=\partial_s+\xi\partial_z$ of a base disk tangent, equal to $\partial_s$ in product disks about the marks, and denote by $B_X=\partial_{\bar z}\xi$ its Beltrami representative. Write $H_w(X)=(\partial\bar\partial w)(X,\bar X)$ in coefficient notation. Set

$$
 P=Xw/w\quad(0\text{ where } w=0),\qquad
 L_w=\int_C\big(H_w(X)-|Xw|^2/w\big)d\widehat\nu.
$$

As in (C1) interpret $|Xw|^2/w$ as zero where $w=0$. Write the horizontal block of $\alpha/k$ as $-\mathfrak f(G_q)/(2\pi)$ in the notation $\mathfrak f(M)=\mathrm i\sum M_{a\bar b}ds_a\wedge d\bar s_b$, using the orthogonal complement of the vertical tangent space. On ordinary sections,

$$
 G_q(v,v)=\int |B_X|^2d\nu-L_w-\min_F\int |F+P|^2d\nu . \tag{C4}
$$

For a holomorphic lift represented by $q(s,z)(dz)^k$, the variation $F=k^{-1}X\log q(s,z)+\partial_z\xi$ satisfies the unweighted equation (6.7):

$$
 \bar\partial F=\partial_z B_X+a_q B_X+\frac{\pi}{k}\sum_{j=1}^N u_j\delta_{Y_j},
 \qquad a_q=\partial_z\log\rho_0,\quad u_j=\xi(Y_j)-\partial_sY_j .
$$

Indeed the moving poles have coefficients $u_j/k$ and $F$ stays bounded near the markings even at order $-k$. Here the deltas are relative to $dx\,dy$, and $a_q$ is the logarithmic derivative of the **uncut** density. Conversely, a solution with point sources at the zeros differs from a given lift by a meromorphic function with at most simple poles at the free zeros. Multiplying the difference by $kq$ gives an allowed vertical variation. Thus the minimum in (C4) is over solutions with variable tangent vectors $u_j$ subject to the $g$ solvability pairings with holomorphic one-forms, and with a free additive constant.

The first derivative of $I$ integrates $wF+Xw$ against $dA$. Off the divisor $\bar X F=(\partial_z+a_q)(\bar X\xi)-|B_X|^2$. In the second derivative, integration of the divergence contributes $-(\bar X\xi)\partial_z w$ against $dA$, changing $\bar X Xw$ to $H_w(X)$. Thus the second derivative integrates

$$
 w(|F|^2-|B_X|^2)+2\operatorname{Re}(\bar F Xw)+H_w(X).
$$

There is no flux at a marked center since $\xi=0$ on its disk. At a moving simple zero the mixed derivative has the locally integrable $|z-Y|^{p_0-2}$ singularity of (6.4), with flux tending to zero. For an ordinary section shrink the disks around the centers to avoid free zeros locally; fixed-level domination in (C1) justifies differentiation there. Completing the square gives

$$
 (\log I)_{s\bar s}=\operatorname{Var}_\nu(F+P)-\int |B_X|^2d\nu+L_w .
$$

Here $Xw=0$ at zeros of $w$, but $H_w(X)$ need not vanish there and is retained against $d\widehat\nu$. The vertical Hessian of $k\log I$ is $k^{-1}\operatorname{Var}_\nu(\dot q/q)$, positive modulo scaling since $w>0$ on a thick open set. Minimizing first over constants and then over projective lifts takes the horizontal block and proves (C4).

For clarity about the error in (C4), on a disk in $J$ put $q=f(z)(dz/z)^k$. The circular integral $M(l)=\int |f(z)|^{p_0}d\theta/I$ is nonincreasing by subharmonicity. It is uniformly bounded at the rim (shrink the disks if necessary) by submean on a fixed larger annulus where $w\ge1/2$. Thus (C1) gives a uniform bound for $\|P\|_{L^2(\nu)}^2+|L_w|$ there. Moreover, for every fixed $L>0$ and large enough $k$, $M(L)\le 2/L$ since $w\ge1/2$ for $0\le l\le L$. Thus for any fixed smooth lift agreeing with the product lift on these disks (or lifts uniformly bounded outside them with that same property), on a compact smooth family and for any sequence with $\nu\to\mu$ in variation on a fixed fiber,

$$
 \|P\|_{L^2(\nu)}^2+|L_w|\longrightarrow0. \tag{C5}
$$

Indeed for unit base tangents the error on $l>L$ is bounded by

$$
 C\nu\{l>L\}+C M(L)\int_L^\infty h_k(l)\,dl .
$$

The second term is $O(1/L)$; the first tends to zero in the iterated limit, first in $k$ and then in $L$. On the complement the derivatives converge to zero and $w$ is bounded below. This argument uses no radiality of $w$ and gives uniform boundedness without any convergence assumption on $\nu$.

Globally take the lifts of (9.1), using product lifts in the small disks. Both $\|B_X\|_\infty$ and the smooth total-space norm of $X$ outside the disks are $O(\|v\|_\Lambda)$. For the latter assertion on $xy=s_e$, interpolate $\dot x/x=(a/T)\dot s_e/s_e$, $\dot y/y=(1-a/T)\dot s_e/s_e$ with $a=\log(r_0/|x|)$, $T=\log(r_0^2/|s_e|)$; $|x|a$ and $|y|(T-a)$ are bounded, and one may smooth at the ends with the same bounds. Together with (C1) this gives $G_q(v,v)\le C\|v\|_\Lambda^2$. Thus for a sufficiently large fixed $C_0$ and $c_k=C_0 k/(m_++1)$,

$$
 A=\alpha/k+c_k\Lambda\ge0. \tag{C6}
$$

This same shift works on $E_+$ with uncut area. For fixed $k$ the weights are continuous on the entire projective bundle over $B$ by domination. After adding local base potentials, positivity extends by removability. By the continuous product rules preceding (6.4) the products have no mass on the exceptional analytic loci, and on each fiber $\alpha^m$ has mass one. In particular pushforwards may be computed on the ordinary locus by taking full vertical degree:

$$
 T_d=\binom{m+d}{d}(2\pi k)^{-d}\,\mathbb E[\mathfrak f(G_q)^d] , \tag{C7}
$$

where expectation is under that fiber law. This also gives the degree-zero assertion.

For the rational factors with fixed defining norms the positivity and continuity assertions hold for **all** finite depths $R_i>0$, with the same shift. Indeed in the disks the logarithmic base derivatives through order two are uniformly bounded by differentiating $x-\log(e^x+e^{-2R_i})$ at $x=\log r_i^2$. Off the disks the factors have a uniform positive lower bound and uniformly bounded derivatives through order two. Thus $\|P\|_{L^2(\nu)}^2+|L_w|$ is bounded for unit $\Lambda$-tangents directly by integration against the probability. The same argument works for constant power exponents in $(0,1]$.

#### 3. A hyperplane energy estimate

On a projective fiber of dimension $M$, for continuous semipositive weights on $\mathcal O(1)$ written as logarithmically homogeneous functions on the cone, put

$$
 \mathcal E_M(U,B)=\sum_{i=0}^M\int(U-B)(dd^cU)^i(dd^cB)^{M-i} .
$$

In this energy $B$ denotes a weight. By the integration by parts in (7.1) this energy is additive in successive changes and satisfies

$$
 \int(U-B)(dd^cU)^M\le \frac{\mathcal E_M(U,B)}{M+1}\le\int(U-B)(dd^cB)^M. \tag{C8}
$$

In particular energy is monotone. We need an estimate whose cost per normal coordinate is much smaller than $k^2$.

**Lemma.** Write a point as $(x,y)$ with $y\in\mathbb C$, let $H=\{y=0\}$, and suppose

$$
 U=k\log\big(e^{U_H(x)/k}+L|y|^{2/k}\big),\qquad B\ge\log |y|^2-D_0.
$$

Here $L>0$, $U_H,B$ are continuous weights with positive curvature (semipositive suffices), $M\ge1$, and $e^{U_H/k}$ is extended by zero at $x=0$. Then

$$
 \mathcal E_M(U,B)\le \mathcal E_{M-1}(U_H,B|_H)+D_0+k\left(\log L+\sum_{j=1}^M\frac1j\right). \tag{C9}
$$

*Proof.* Put $a=dd^c U$, $b'=dd^c B$, $h_\varepsilon=\log(|y|^2+\varepsilon\|(x,y)\|^2)$. Telescoping and integration by parts give

$$
 \mathcal E_M(U,B)=\int (U-B)dd^c h_\varepsilon\sum_{i=0}^{M-1}a^i(b')^{M-1-i}
 +\int(U-h_\varepsilon)a^M-\int(B-h_\varepsilon)(b')^M .
$$

For example, subtract $b'$ from $dd^c h_\varepsilon$ in the first integral and transfer $dd^c$ to $U-B$. The first term tends to the restricted energy: $dd^c h_\varepsilon\to[H]$, and wedging successively with continuous-potential factors commutes with this convergence by the recursion $dd^c(uS)$, locally uniform mass bounds (or the common cohomological masses), and continuity of $u$. The resulting products on $[H]$ are the products of the restrictions by the same recursion. On the unit sphere $h_\varepsilon\le B+D_0+o(1)$ for fixed data, so the last term contributes at most $D_0+o(1)$. Finally under $a^M$ the variable

$$
 t= L|y|^{2/k}/(e^{U_H/k}+L|y|^{2/k})
$$

has density $M(1-t)^{M-1}dt$. Indeed project away from $x=0$, set $y=z^k$, and at a point choose $\partial U_H=0$ in the line representative. The vertical form is $k$ times Fubini–Study in $z\sqrt L e^{-U_H/(2k)}$, with radial probability $dt$; the horizontal block is $(1-t)dd^c U_H$. The cover degree cancels $k$ and there are $M$ choices of the vertical factor. This calculation for smooth $U_H$ passes to continuous weights by uniform unitary regularization, since $t$ converges uniformly and the laws are probabilities. This identifies the distribution on continuous tests before computing its logarithmic moment. There is no mass on the omitted analytic loci. Thus $\int (U-\log |y|^2)a^M=k(\log L+\sum_{j=1}^M1/j)$, by integrating $-\log t$ (equivalently integrate $(1-(1-t)^M)/t$). This bounds the second term from above and proves (C9).

#### 4. The cut law and the first moment

**Holomorphic lifts in finitely many degrees.** Work on relatively compact smooth family charts, shrinking them as necessary. The leading coefficients $\ell_i$ in the frames $(dz/z)^k$ are intrinsic, since the transition factors of $dz/z$ are one on the section. We have an exact sequence over $B$

$$
 0\longrightarrow E_+\longrightarrow E\xrightarrow{(\ell_i)_{i\in J}}\mathcal O^b\longrightarrow0 .
$$

Indeed $H^1$ of the smaller line bundle vanishes by the degree bound on $N_+$. In particular a generic section has all these coefficients nonzero. Choose holomorphic lifts $s_i$ of the coordinate vectors with coefficients bounded by $C^k$ in fixed log frames, as follows. Choose numbers $t'_a>t_a$ for **every** $a\notin J$ with $\sum_{a\notin J}t'_a<K$. Fix $h$ so large that in each degree $h\le j<2h$ imposing orders $\lceil jt'_a\rceil$ off $J$ still leaves degree at least $2g+1$ after one additional condition at every point of $J$. In these finitely many degrees lift each coordinate vector holomorphically on a common smaller chart by the same surjectivity. Write $k=uh+j$, $h\le j<2h$. Multiply $u$ copies of the degree-$h$ lift by the degree-$j$ lift for the **same** coordinate vector. The leading coefficients are the required ones, the strict margin ensures orders at least $m_a$ off $J$ for large $k$, and boundedness of the finite list gives the exponential bound.

Put $W_i=1+\int_{|z|<r_0} w\,dl\,d\theta$ in the $i$th disk. By (C1) and Cauchy–Schwarz, $|\partial W_i|\le C(W_i-1)^{1/2}W_i^{1/2}\le C W_i$, so we may use a **base-constant** value $W_i^*$ from a chart center, comparable to $W_i$ throughout a smaller chart. In holomorphic coordinates write

$$
 q=q_++\sum_{i\in J}(W_i^*)^{-k/2} y_i s_i,\qquad Y=\sum_{i\in J}|y_i|^{p_0} .
$$

The following bounds use no size restriction on $W_i$:

$$
 Y\le Ck I(q),\qquad I(q)\le I(q_+)+CkY. \tag{C10}
$$

Indeed submean on a fixed rim gives $|f(0)|^{p_0}\le C I(q)$ and $|f(z)-f(0)|^{p_0}\le C I(q)|z|^{2/k}$ on a smaller disk by Cauchy's formula, using a larger rim. Since $||u+v|^{p_0}-|u|^{p_0}|\le |v|^{p_0}$, the nonconstant part costs $O(k I(q))$ against the bounded cut since $\int_0^\infty e^{-2l/k}dl=k/2$. Therefore $W_i|\ell_i(q)|^{p_0}\le CkI(q)$, giving the first inequality since $|y_i|^{p_0}=W_i^*|\ell_i(q)|^{p_0}$. On a lift $s_i$ the nonconstant parts cost $O(k)$, its one nonzero leading coefficient costs at most $W_i$, and the other marked disks cost $O(k)$ by factoring at least one zero of the log coefficient. Subadditivity proves the second inequality.

**Comparison weights.** Write $a=k\log I$, $a_+^w=k\log I(q_+)$, and $a_+^1=k\log\int |q_+|^{p_0}$; set

$$
 U_w=k\log(e^{a_+^w/k}+CkY),\qquad U_1=k\log(e^{a_+^1/k}+CkY).
$$

Of the two split weights only $U_1$ will be differentiated on the base, using the holomorphic splitting above. Here $a_+^w$ is the restriction of $a$, whereas $a_+^1$ uses uncut area. On the kernel let $\mu_*$ be the hyperbolic probability for angles in turns $m_i^+/k$, where $m_i^+=m_i+\mathbf 1_{i\in J}$. Let $K_L$ omit depths $l>L$ at **all** marks, $s=\mu_*(K_L)$ and $\sigma_L=\mathbf1_{K_L}\mu_*/s$. For fixed large $L$, $s\ge1/2$ by (6.2). For this fixed $L$ and $k\ge k_0(L)$ choose $0<c_{k,L}\le1$ tending to one as $k$ increases with $w\ge c_{k,L}$ on $K_L$. Define

$$
 B_L(q)= k\int_{K_L}\log\frac{|q|^{p_0}}{d\sigma_L}\,d\sigma_L+k\log c_{k,L},\qquad
 B=\max\{B_L,k\log(k^{-3}Y)\} .
$$

Here $B$ denotes a comparison weight, not the moduli space, and the density ratio is between area elements. Both $B_L$ and $B$ are continuous fiber weights of positive curvature: the first is an average of logarithms of linear evaluations plus constants, continuous by the moving-zero argument in the proof of Lemma 7.1, and the maximum has no singularity along $Y=0$. Jensen and (C10) give $B\le a\le U_w$ for large $k$. On the kernel $B|_{E_+}=B_L^+=B_L|_{E_+}\le a_+^w$ and also $B_L^+\le a_+^1$ by Jensen since $c_{k,L}\le1$.

We claim, with estimates uniform on the smaller charts,

$$
 \lim_{L\to\infty}\limsup_{k\to\infty} k^{-2}\mathcal E_{m_+}(a_+^1,B_L^+)=0,
 \qquad \limsup_k k^{-2}\mathcal E_{m_+}(a_+^w,a_+^1)\le0 . \tag{C11}
$$

Here and below an upper-limit bound uniform on a chart means one may insert its supremum before the upper limit. For the second statement use the right side of (C8): $I(q_+)/\int |q_+|^{p_0}$ is the integral of $w$ against the finite-area probability there. Its positive excess above one tends to zero in expectation by boundedness, convergence on compact sets off the marks and Lemma 7.1, using $\log x\le x-1$. Uniformity follows also directly from the uniform entropy estimates in that lemma and (6.2).

For the first statement put $u=\log(|q_+|^{p_0}/d\mu_*)$, $B_*=k\int u\,d\mu_*$. By the **upper** bound of (7.1) and the independent-sampling estimate for $(dd^cB_*)^{m_+}$ in the proof of Lemma 7.1, $\mathcal E_{m_+}(a_+^1,B_*)=o(k^2)$; multiplying area by a fiber-constant normalization changes both weights by the same constant. Put $\Gamma=\mu_*-\sigma_L$. Then

$$
 (B_*-B_L^+)/k=\int u\,d\Gamma-\log(sc_{k,L}).
$$

In the Green representation (7.2) the additive constant drops out, leaving $k^{-1}\sum_{j=1}^{N_+}G_C(x,Y_j)-(N_+/k)\int G_C(x,y)d\mu_*(y)$ inside the integral against $\Gamma$. In each mixed product for $\mathcal E_{m_+}(B_*,B_L^+)$, $m_+$ zeros are specified independently with laws $\mu_*$ or $\sigma_L$, and only $g$ remain. Consequently the absolute value of the **mean** of $\int u\,d\Gamma$ in any such product is bounded by

$$
 C\iint |G_C(x,y)|\,d|\Gamma|(x)d\mu_*(y)+O(\log(2k)/k).
$$

Indeed $\sigma_L\le2\mu_*$ controls the specified zeros, the background obeys the same double-integral bound, and the other $g$ zeros cost only the displayed error since $|\Gamma|\le3\mu_*$ and $\sup_y\int |G_C(x,y)|\,d\mu_*(x)=O(\log(2k))$ by (6.2). The double integral tends to zero uniformly as $L$ increases. In each marked disk the dominating measures have density $C(1+l)^{-2}$ in cylinder coordinates by (6.2); the logarithm is bounded in absolute value by $C+2\min(l_x,l_y)$ plus an angular logarithm with bounded angular integral. The minimum is integrable since its tail is $O((1+l)^{-2})$ for the product measure. Off these ends use local logarithmic integrability. Now $|\Gamma|\le \mathbf1_{K_L^c}\mu_*+2(1-s)\mu_*$ and $1-s\to0$ uniformly. This proves (C11); Jensen gives the nonnegative lower bound for its first energy, not for the second at a finite level.

Apply (C9) successively to the $b$ normal coordinates, with $L$ in that lemma equal to $Ck$. The second weight can be $B$, $a$, or $U_1$: in each case it dominates $\log|y_i|^2-O(k\log k)$ even on every intermediate subspace, by construction and (C10). Since $b$ is fixed and $m=O(k)$, the **total** error is $O(k\log k)$. In particular

$$
 0\le \mathcal E_m(a,B)\le \mathcal E_m(U_w,B)
 \le \mathcal E_{m_+}(a_+^w,B_L^+)+O(k\log k).
$$

By additivity and (C11), the upper limit after division by $k^2$ tends to zero as $L\to\infty$. Also

$$
 \begin{aligned}
 \mathcal E_m(U_1,a)&\le \mathcal E_{m_+}(a_+^1,a_+^w)+O(k\log k)
 \le \mathcal E_{m_+}(a_+^1,B_L^+)+O(k\log k),\\
 \mathcal E_m(a,U_1)&\le\mathcal E_m(U_w,U_1)
 \le\mathcal E_{m_+}(a_+^w,a_+^1)+O(k\log k).
 \end{aligned}
$$

By antisymmetry $\mathcal E_m(U_1,a)=o(k^2)$ locally uniformly. For the sampling estimate the left inequality in (C8) gives

$$
 0\le\mathbb E[(a-B)/k]\le\frac{\mathcal E_m(a,B)}{k(m+1)} ,
$$

which tends to zero in the same iterated sense since $(m+1)/k\to V$. Where $B=B_L$ the relative entropy satisfies

$$
 D(\sigma_L\Vert\nu)=(a-B_L)/k+\log c_{k,L}-\int\log w\,d\sigma_L\le(a-B)/k .
$$

Where $B>B_L$, (C10) gives $(a-B)/k\ge2\log k-\log C\ge\log k$ eventually. Markov's inequality discards this branch. Pinsker's inequality on the other branch, $\mu_*\to\mu$ in variation by (6.2) and the uniform tail bound prove the first assertion of (C3).

**Recovering the zeros.** Scale $q$ so that $k^{-1}\log\|q\|^2$ in a smooth metric on $L_k$ has mean zero for a smooth probability area. Its Green representation has $N$ terms $G_C(\cdot,Y_j)/k$ and a smooth background term with a smooth limit, by choosing smoothly convergent weights on $L_k/k$. Thus it is bounded above and along any weakly convergent sequence of empirical measures it converges in every finite $L^s$ on the curve (the Green kernel depends continuously on the pole into these spaces). Away from the marks the same holds for the physical log area density; the cut tends to one there. Consider such a sequence with $\nu\to\mu$ in variation. On a fixed off-mark disk the exponential has a positive finite limiting integral by the upper bound. Dividing the cut integral there by the disk mass of $\nu$, which tends to the positive $\mu$-mass, determines a positive finite limit of $I$. Hence on the punctured curve the limiting normalized log density is $\log\rho$ for $d\mu=\rho\,dx\,dy$. There $dd^c\log\rho_0=Z_q/k$ and $dd^c\log\rho=V\mu$, so $V$ times the empirical limit equals $V\mu$ off the marks. This exhausts its mass, so there are no atoms at marks. Compactness gives the probabilistic assertion. The same Green argument with the differentiated kernel gives $a_q\to\partial_z\log\rho$ in local $L^s$ off the marks for $1<s<2$ along these deterministic sequences.

**The signed first moment.** For $D>0$ consider $U_1$ in the holomorphic splitting. It has a lower curvature bound by a smooth base form locally at each level, by log-sum positivity after a common shift, with continuous extension across $q_+=0$. The normal coefficients $Ck$ and the rescalings $W_i^*$ are constant on the chart. We compute

$$
 p_*(dd^c U_1)^{m+1}=p_{+*}(dd^c a_+^1)^{m_++1}.
$$

Indeed add one normal variable at a time. For the resulting projective dimension $M$ project away from $x=0$ and use the coordinates of (C9). In full degree $M+1$ the single vertical factor and the remaining $M$ horizontal factors give $(M+1)\int_0^1(1-t)^Mdt=1$ after cancellation of the cover degree. This calculation holds on the ordinary kernel locus away from coordinate hyperplanes; the omitted analytic loci have no mass by the continuous product rules. Telescoping the two powers on the full bundle gives $dd^c\mathcal E_m(U_1,a)$ after pushforward, by the fiber integration argument of (7.3). Thus

$$
 T_1-T_1^+=k^{-2}dd^c\mathcal E_m(U_1,a)\longrightarrow0 \quad\text{in currents on }B. \tag{C12}
$$

Only a scalar potential tending to zero is differentiated distributionally. No fixed-dimensional continuity assertion was used as $m$ grew.

#### 5. Uniform moments without a depth factor

We prove on a relatively compact smooth family chart that for each fixed $s<\infty$, $s\ge1$, and all large enough $k$,

$$
 \sup_C\mathbb E\|G_q\|^s\le C_s. \tag{C13}
$$

Use a smooth probability area $\sigma$, smooth metrics for pointwise norms, and a smooth function $\psi$ positive except at the marks, equal to squared coordinate distance near each. For $g>0$ put

$$
 \lambda=\min_{\|\eta\|_{L^2}=1}\frac1N\sum_j\psi(Y_j)|\eta(Y_j)|^2
$$

over holomorphic one-forms. For $g=0$ set $\lambda=1$. The minimum is positive on the ordinary locus. As in the Green normalization above, the smooth log norm has mean zero. Then $I\ge c>0$ by Jensen on a fixed off-mark disk: the Green kernel has a uniformly bounded absolute integral there for every pole. In each marked disk the uncut density $\rho_0=dA/(dx\,dy)$ is at most $C|z|^{-2}$, and elsewhere it is bounded. Constants here and below are for this normalization, independent of the depths. The logarithmic derivative $a_q$ has bounded local $L^u$ norms for $1<u<2$ by the differentiated Green representation, including the prescribed poles.

**Deterministic estimate.** We have $\|G_q\|\le C(1+\lambda^{-2})$. To see it, choose the representatives $B_X$ supported off all marks. As in Appendix A, impose the $g$ constraints of (6.7) by using the values at the zeros of a linear combination $U$ of the fields $\psi\eta_j^\sharp$ for an orthonormal basis of one-forms (conjugate metric duals). The obstruction before adding the point sources is bounded by the $L^u$ estimate, and the correction matrix is the empirical Gram matrix times $\pi N/k$. Thus the coefficients are $O(\lambda^{-1})$. Set $U=0$ if $g=0$. Then a feasible lift is

$$
 F=\partial_z U+a_q U+R,\qquad
 \bar\partial R=\partial_z B_X+a_q B_X-\partial_{\bar z}\partial_z U-a_q\partial_{\bar z}U . \tag{C14}
$$

The marking delta terms vanish since $U$ vanishes there, and the zero delta terms are exactly those required. The mean-zero remainder has $W^{1,u}$ norm $O(1+\lambda^{-1})$. Near a mark $R=R_0+zR_1$ with $R_0$ bounded and $R_1$ in $L^2$, with this same bound: $\partial_{\bar z}U$ is $z$ times a smooth coefficient, so solve separately for the smooth part and for $z$ times the $L^u$ part by the local Cauchy transform, using the interior estimate on the holomorphic remainder. Since $|z|^2\rho_0$ is bounded and $\nu$ has mass one, this bounds the cost of $R$. For $\zeta$ a smooth nonnegative chart cutoff,

$$
 \int \zeta|U|^2|a_q|^2\rho_0\,dx\,dy=\int \rho_0\,\partial_{z\bar z}(\zeta|U|^2)\,dx\,dy .
$$

Use the **uncut** density in this identity: it holds off the divisor by log harmonicity, at simple zeros by vanishing flux, and at an order-$k$ pole the flux tends to zero because $|U|^2=O_q(|z|^4)$, $\rho_0=O_q(|z|^{-2})$, $|\nabla\rho_0|=O_q(|z|^{-3})$. The integrand on the right is bounded near the marks by $C\lambda^{-2}|z|^2\rho_0$; no unweighted integral of $\rho_0$ there is needed. Together with bounded $w$, (C4) and the uniform bound preceding (C5), this proves the deterministic estimate.

**Ordered zeros and splitting off the innermost disks.** It remains to control $\lambda^{-1}$ if $g>0$. Work on the ordinary ordered Abel fiber $S\subset C^N$ of $L_k$, of dimension $m$, covering the ordinary projective fiber with degree $N!$. The Abel differential is onto since a nonzero one-form cannot vanish at $N>2g-2$ distinct points. All matrix inequalities below are in smooth unit frames; universal form normalization constants may be absorbed in $C$. A tangent vector $\dot Y$ gives, modulo constants,

$$
 \dot q/q=\sum_j K_j(z)\dot Y_j,
 \qquad |K_j(z)|\le C/\operatorname{dist}(z,Y_j),\quad
 |\nabla_z K_j(z)|\le C/\operatorname{dist}(z,Y_j)^2 . \tag{C15}
$$

Use the harmonic-projected right inverse of $\bar\partial$ on each point source as in Appendix A. Equivalently cut off the principal part $-1/(z-Y_j)$ on a fixed coordinate ball and correct the smooth annular error after harmonic projection by the mean-zero inverse. The correction is uniformly smooth by elliptic estimates, and the harmonic obstructions cancel on $TS$. This gives both estimates in (C15).

Fix an off-mark disk of possible anchors $p'$ and use a local log frame there for evaluation $q(p')$. For each normalized $q$ a set of anchors of $\sigma$-measure at least $c>0$ satisfies

$$
 c\le |q(p')|^{p_0}\le C,\qquad \min_j\operatorname{dist}(p',Y_j)\ge1/k. \tag{C16}
$$

Indeed the absolute integral of the normalized logarithm on that disk and the pointwise upper bound are controlled by the Green representation, and the excluded balls have area $O(N/k^2)$. For now work on this good set, with $p'$ fixed when differentiating. Put

$$
 h_i=\ell_i(q)/q(p'),\qquad A_i=W_i |h_i|^{p_0},\qquad 1+A_i\le Ck I . \tag{C17}
$$

The inequality follows from (C10), (C16) and $I\ge c$. The ratios are invariant under scaling of $q$.

In each marked disk let $l_j=l(Y_j)$, taking zero outside that disk, and $l_{\max}=\max_j l_j$ for the disk. Take disjoint disks with slightly larger coordinate extensions. For $i\in J$ let $D_i$ be the inner disk $l>l_{\max}+\log 2$. There every factor $|1-z/Y_j|$ for a zero in the marked disk is at most $3/2$. In particular

$$
 \int_{D_i} w\,dA\le C W_i |\ell_i|^{p_0}\le C A_i . \tag{C18}
$$

For detail, writing $q=f(z)(dz/z)^k$ at this mark of order $-k$, the function $\log|f(z)|^{p_0}$ is a smooth term with uniformly bounded oscillation plus $k^{-1}\sum_{Y_j\text{ in disk}}\log|z-Y_j|^2$ on the half disk; poles of the Green representation outside that disk have uniformly bounded oscillation on the half disk, and $N/k$ is bounded. Compare to the value at its center. This proves (C18) also when there are no zeros in that disk.

Let $O$ be the complement of these $b$ inner disks. Bound the variance in the vertical Hessian by the square after subtraction of the value at $p'$. On $D_i$ split this difference at $x_i$: the constant piece is $d\log h_i$ because the value of the variation at the center in the log frame is $\dot\ell_i/\ell_i$. Put $K(z)\dot Y=\sum K_j(z)\dot Y_j$. On the ambient $N$ coordinates define nonnegative Hermitian forms

$$
 \begin{aligned}
 Q_0(\dot Y)&=k^{-1}\left(\int_O |K(z)\dot Y|^2w\,dA+
 \sum_{i\in J}\int_{D_i}|(K(z)-K(x_i))\dot Y|^2w\,dA\right),\\
 Q_p(\dot Y)&=k^{-1}\left(\int_O w\,dA\right)|K(p')\dot Y|^2,\qquad Q=Q_0+Q_p.
 \end{aligned}
$$

By (C18), on $TS$ the vertical form satisfies

$$
 \alpha_{\rm vert}\ \preceq\ \frac C I\left(Q+\frac1k\sum_{i\in J} A_i |d\log h_i|^2\right). \tag{C19}
$$

The point of (C19) is to retain the singular directions as rank one, not to bound them by their diagonals. The partition into disks is made pointwise after taking the Hessian; no moving disk is differentiated.

**Diagonal bounds for the remaining matrix.** Fix $0<c_1\le1$ with $c_1N/k\le1$. For $y=Y_j$ in a marked disk put

$$
 B_j(L)=\frac{c_1}{k}\sum_{s\ne j}\min(L,l_s),\qquad
 d_j=|y|^{-2}\exp\big(-c_1 l_j/k-B_j(l_j)\big),
$$

and take $d_j=1$ off the disks. Then $d_j\ge c>0$ and

$$
 (Q_0)_{jj}\le C d_j,\qquad (Q_p)_{jj}\le C k^2,\qquad \operatorname{rank}Q_p\le1 . \tag{C20}
$$

Here are the radial details, including the part where an uncut positive order is unavailable. In a disk let $e=1$ at a positive order and $e=0$ at an order zero. Extracting the $j$th zero in the Green representation, and using $|z-Y_s|\le 2\max(|z|,|Y_s|)$ for the others, gives

$$
 \rho_0(z)\le C\operatorname{dist}(z,y)^{2/k}|z|^{-2}
 \exp(-2e l/k-B_j(l)). \tag{C21}
$$

Without extraction use the analogous sum over all zeros. Thus $\int_O w\,dA=O(k)$: for $e=1$ use the radial power; for $e=0$ and $0\le l\le l_{\max}$ the deepest zero supplies $e^{-c_1 l/k}$, and the extra interval has length $\log 2$. This proves the second bound of (C20) by (C16).

For the first bound, on $|y|/2\le|z|\le2|y|$ the integral of $|z-y|^{-2+2/k}$ is $O(k|y|^{2/k})$ and $B_j$ is $1$-Lipschitz. On $|z|>2|y|$, use $B_j(l_j)-B_j(l)\le l_j-l$ and integrate $|z|^{-4+2/k}(|z|/|y|)$ against plane area, giving $O(|y|^{-2+2/k})$ for large $k$, before the common factor $e^{-B_j(l_j)}$. On $O$ with $|z|<|y|/2$ one needs a radial integral of length $O(k)$ **after weighting**. For $e=1$ use the radial power. For $e=0$ the interval is empty if $l_j=l_{\max}$; otherwise a different deepest zero gives $B_j(l)-B_j(l_j)\ge c_1(l-l_j)/k$ up to $l_{\max}$, with only $\log2$ more to integrate. The extracted factor is $O(|y|^{2/k})$ there. On $D_i$ use instead $|K_j(z)-K_j(0)|\le C|z|/|y|^2$ from (C15). Since the inner radius is at most $|y|/2$, the integral there is $O(|y|^{-2+2/k}e^{-B_j(l_j)})$ before division by $k$. Contributions from separated disks cost $O(k)$ before division, using $\int_O w\,dA=O(k)$ and the $O(|z|)$ kernel difference at separated centers. For $y$ near a rim or off the disks use the local extracted factor on a fixed ball off the marks, with integral $O(k)$, and the separated estimates elsewhere. This proves (C20).

For any coordinate set $I'$ the principal determinant of $Q$ on it is bounded by $C^N\prod_{j\in I'}d_j$. Indeed expand the rank-one update: the determinant of $Q_0$ is bounded by Hadamard, and each cofactor by the geometric mean of the two corresponding principal cofactors by positivity of the exterior matrix. With $d_j\ge c$ the loss from the update is at most polynomial in $N,k$, absorbed in $C^N$ since $N/k\to V>0$. This is why the possibly large anchor entries have not been included in every diagonal.

**Joint projections.** For $L'\subseteq J$ put $h=|L'|$ and retain $M=m-h$ zero coordinates indexed by $I'$. Define

$$
 \Pi_{I',L'}=( (Y_j)_{j\in I'}, (h_i)_{i\in L'}),\qquad
 d\gamma_i(u)=\frac{W_i|u|^{2/k}}{(1+W_i|u|^{2/k})^2}\frac{\mathrm i\,du\wedge d\bar u}{|u|^2}.
$$

Let $d_j^{I'}$ omit all indices outside $I'$ in $B_j$. On the good anchor set (C19) implies

$$
 \frac{\alpha_{\rm vert}^m}{N!}\le C^N\sum_{L',I'}
 \Big(\prod_{j\in I'}d_j^{I'}\Big)\Pi_{I',L'}^*
 \left(\sigma^{\otimes M}\otimes\bigotimes_{i\in L'}d\gamma_i\right). \tag{C22}
$$

To check the volume factors, let $P_{I',L'}$ denote the determinant on $TS$ of the $M$ retained unit coordinate differentials followed by $dh_i/h_i$ for $i\in L'$. The ratio block in (C19) is diagonal; the same subset $L'$ occurs on both sides of the Hermitian product, each logarithmic differential at most once. By the exterior-power expansion the term for $L'$ is bounded, apart from the common volume and $C^m$, by

$$
 \frac{m!}{N!}I^{-m}k^{-h}\prod_{i\in L'}A_i
 \sum_{|I'|=|J'|=M}|\det Q_{I',J'}|\,|P_{I',L'}P_{J',L'}| .
$$

Indeed $\binom mh h!M!=m!$ and $N!$ is the covering degree. By positivity of the exterior matrix, the principal bounds and Cauchy–Schwarz, the double sum is at most

$$
 C^N\binom NM\sum_{|I'|=M}\Big(\prod_{j\in I'}d_j\Big)|P_{I',L'}|^2 .
$$

The squared determinant is precisely the joint projection volume density with the factors $|h_i|^{-2}$ included. There is no further factorial for product measure. To insert the denominators of $d\gamma_i$ use

$$
 I^{-m}k^{-h}\prod_{i\in L'}(1+A_i)^2\le C^{2h} k^h I^{2h-m}\le C_1^N,
$$

by (C17), $I\ge c$, $m\ge2b$, and fixed $b$. Omitting interactions increases the bound. This proves (C22) without any lower bound on the distance of a free zero from a mark.

**Sheet count and averaging.** For each fixed anchor, the joint projection has at most $(g+h)!$ regular sheets. In fact given its image, the section satisfies $M$ linear vanishing conditions and $h$ linear equations $\ell_i(q)=h_i q(p')$. At a regular point these $m$ conditions must be independent: otherwise a nontrivial projective variation would preserve them infinitesimally, and by simplicity of the zeros have zero differential under the projection. Thus the projective section is unique and only the omitted $g+h$ zeros can be permuted. Critical points contribute zero projection volume. The integral of each $d\gamma_i$ over $\mathbb C^*$ is $2\pi k$, **independent of $W_i$**, by the substitution $v=W_i |u|^{2/k}$.

To apply (C22), average over the good anchors of (C16), using their uniform positive measure on the left. On the right use Tonelli. For each fixed anchor enlarge the domain by dropping goodness, keeping $q(p')\ne0$, and use change of variables on regular sheets. Thus for an event on the ordered fiber, take in each summand any condition on its retained coordinates **implied by the event**. Its product-volume integral with the displayed $d_j^{I'}$, multiplied by $C^N$ and summed over the choices, bounds the original probability. No independence on the Abel fiber is asserted.

**Tail of the inverse Gram matrix.** We give the last estimates to specify how much of the loss in (C22) is harmless. With $a$ retained points in one disk and $l_1\ge\cdots\ge l_a$, the product bound after angular integration is

$$
 C^a\exp\left(-\frac{c_1}{k}\sum_{j=1}^a(2j-1)l_j\right)\prod_j dl_j.
$$

Indeed the factors $|y|^{-2}$ cancel radial area and the double sum of minima counts $2(j-1)l_j$. Half the exponent, with $\sum(2j-1)l_j=\sum j^2(l_j-l_{j+1})$ and $l_{a+1}=0$, integrates after counting orders to at most $C^a(2k/c_1)^a/a!\le C^a e^{2k/c_1}$. The other half supplies $e^{-c_2 N L}$ if a fixed positive fraction of $N$ has depths above $L$ in this disk. There are only finitely many disks.

Use the uniform sublevel estimate of Appendix A, $\sigma\{|\eta|^2<4\sqrt u\}\le C u^\delta$ for unit holomorphic one-forms and $0<u<1$, obtained by local preparation and integration of a small negative power. If $\lambda<u$, at least half of all zeros satisfy $\psi|\eta|^2<2u$ for one unit form. A net of size $O(u^{-g})$ at radius a small constant times $\sqrt u$ changes this threshold to $4u$ by estimating the error in $\sqrt\psi|\eta|$. Since only $g+h\le g+b$ coordinates have been omitted, at least $N/3$ retained points still satisfy the latter condition for large $k$. Fix $0<\beta<\min(1/2,\delta/2)$. Either a fixed fraction have $\psi<u^\beta$, forcing a fixed fraction in one disk at depths $>(\beta/2)\log(1/u)-O(1)$, or a fixed fraction have $\psi\ge u^\beta$ and $|\eta|^2<4\sqrt u$. In the latter case drop their interactions, use $d_j^{I'}\le C u^{-\beta}$ there, and pay at most $C u^{\delta-\beta}$ per such point; integrate the others as above. Subset choices, disk assignments, and all fixed polynomial losses are absorbed in $C^N$. Thus for some $c_3>0$,

$$
 \Pr(\lambda<u)\le C^N u^{c_3 N-g} .
$$

For any fixed $s$, integrate $2s\,u^{-2s-1}\Pr(\lambda<u)$ below a fixed $u_0$ with $Cu_0^{c_3/2}<1$, using the trivial probability bound above $u_0$. This gives uniformly bounded inverse moments of order $2s$ for large enough $k$. The deterministic bound proves (C13).

#### 6. Horizontal concentration and local powers

We check the one-sided comparison at the level of individual sequences. On a fixed curve suppose (C3) holds deterministically. Fix a smooth lift $X$ as in (C5), use a smooth trial function $f$ supported off all marks and let

$$
 c_*=\pi V,\quad a_\rho=\partial_z\log\rho,\quad A_B=\partial_z B_X+a_\rho B_X,\qquad
 U=(\bar\partial f-A_B)/(c_*\rho).
$$

As in Proposition 7.3, prescribe $U(Y_j)$ in (6.7). The right hand side tends to $\bar\partial f$ by (C3), $\pi N/k\to c_*$ and the local $L^u$ convergence of $a_q$. Make the constraints exact by adding to $U$ an $o(1)$ combination of $g$ fixed smooth vector fields supported off the marks with invertible matrix of $\mu$-pairings with the holomorphic one-forms. Such fields exist by independence on an open disk; their empirical matrices converge. Call the result $U_k$. In (C14) the right hand side for $R_k$ converges in $L^u$, $1<u<2$, to $\bar\partial(f-\partial_z U-a_\rho U)$ since $\partial_{\bar z}a_\rho=c_*\rho$. Fix constants to obtain convergence of $R_k$ to that function in $W^{1,u}$, hence in $L^2$, and uniformly on smaller marked disks by holomorphicity.

On compact sets off the marks let $r=\rho_0/I$. Then $r$ is uniformly bounded, $r\to\rho$ in $L^1$ by (C3), and

$$
 r a_q=\partial_z r,\qquad r|a_q|^2=\partial_{z\bar z}r\rightharpoonup \rho|a_\rho|^2+c_*\rho^2.
$$

The second equality before the limit holds in distributions by the vanishing flux at simple zeros; it gives convergence of positive measures and weak local $L^2$ convergence of the first expression since $\int|ra_q|^2\le\sup r\int r|a_q|^2$ on each compact set. Multiplication by $w\to1$ locally preserves these limits; one must not identify the log derivative of the cut density with $a_q$. Expanding the square of (C14), using the strong convergence of the remainders, their uniform convergence near the marks and the probability mass bound there, gives

$$
 \lim\int |F_k|^2d\nu=\int |f|^2d\mu+c_*\int|U|^2\rho^2 dx\,dy
 =\int |f|^2d\mu+c_*^{-1}\int |\bar\partial f-A_B|^2dx\,dy .
$$

By (C5) adding $P$ costs $o(1)$. Now use (C4) and the approximation in Lemma 6.1, including at cusps. With $\Omega=V\mathfrak f(G)/(2\pi)$ we obtain

$$
 \liminf G_q(v,v)\ge G(v,v).
$$

For any smooth local vector field $v$ the negative part of $G_q(v,v)-G(v,v)$ thus tends to zero in probability on each fiber by (C3) (otherwise choose a violating sequence satisfying the two convergences). By (C13) its expectation tends to zero also after integration against any smooth compactly supported nonnegative density. But (C12), the finite-area first moment of Proposition 7.2 on $E_+$, (C7) and $(m+1)/(2\pi k)\to V/(2\pi)$ show that the **signed** difference tends to zero against the same density. Consequently the joint absolute first moment tends to zero there, since $|Y|=Y+2Y_-$ for the real difference $Y=G_q(v,v)-G(v,v)$. Polarization and interpolation using higher moments in (C13) imply joint convergence of the matrices in every fixed finite $L^p$ locally in base times fiber law. Hölder gives the corresponding convergence for each fixed exterior power. Conditional expectation in (C7) and $\binom{m+d}{d}(2\pi k)^{-d}\to(V/(2\pi))^d/d!$ give the asserted local coefficient convergence. This use of the mean does not require the test formed from $v$ and the density to be closed.

#### 7. Transfer to the stable compactification

For $D=0$ all the mass comparisons are just the fiber mass one and (C2) holds. Take $D>0$. Use $H,\tau,\Lambda$ of (9.1), $A$ of (C6) and $A_+=\alpha_+/k+c_k\Lambda$, with the same $c_k=C_0k/(m_++1)$ throughout. Choose $C_0$ large enough also for the comparisons of the finite-area proof. For projective fiber dimension $m'$ write $M_j(P)=k^{m'-j}p_*P^{m'+j}$ with the appropriate projection. We will prove

$$
 0\le\int_B M_j(A)\Lambda^{D-j}-\int_B M_j(A_+)\Lambda^{D-j}=o(1),\qquad 0\le j\le D . \tag{C23}
$$

**Common flag.** Order the $b$ selected sections. For $0\le i\le b$ impose the first $i$ vanishing leading coefficients. Take a common smooth projective modification $Y$ principalizing the product of the $b+1$ determinant ideals and the mesh ideal, as in the construction before (9.1). Each factor is then invertible, and division by the common Plücker factor for each bundle gives extended subbundles $E'_i$ of the pulled-back $\mathcal H_k$. Their projective dimensions are $m'_i=m-i$. The inclusions extend by closure since the maps into the successive ambient quotients vanish on $B$. They have constant rank as maps of subbundles of the same bundle. For $0\le i<b$ put $J_i=E'_i/E'_{i+1}$. Evaluation of the next leading coefficient is defined on the stable family and kills $E'_{i+1}$ by closure, giving a map

$$
 J_i\longrightarrow\mathcal O_Y .
$$

It is nonzero over $B$ by the simultaneous surjection proved in the holomorphic lifting step. Thus $-c_1(J_i)$ is represented by an effective divisor; no boundary surjectivity is required.

Use the smooth Hermitian norm from Appendix B at path parameter zero on the common ambient bundle. Restrict its shifted form $k^{-1}dd^c\log\|q\|^2+c_kH$ to each $\mathbb P E'_i$, calling it $F_i$. These forms are semipositive by the same gluing bound, independent of any vanishing of order-zero terms. Set $M_{i,j}=M_j(F_i)$ and $S_i=M_{i,1}$. Pullbacks are suppressed. Smooth intersections below do not depend on further principalization.

**Fixed-level comparison of shifted total masses.** With $(P,F)=(A,F_0)$ or $(A_+,F_b)$, for every sufficiently large finite level we have

$$
 \int_B M_j(P)\Lambda^u H^{D-j-u}
 =\int_Y M_j(F)H^{D-j}<\infty,
 \qquad 0\le j\le D,\quad 0\le u\le D-j . \tag{C24}
$$

In particular this includes both $\Lambda^{D-j}$ and $H^{D-j}$. For the rational cuts it holds at every finite choice of depths $R_i>0$ at such levels; it also applies to constant power exponents in $(0,1]$.

To prove this, fix $k$, the factor, and $x,y>0$. On the corresponding projective bundle compare

$$
 P'=P+x\Lambda+yH,\qquad Q'=F+(x+y)H .
$$

Over $B$ the potential of $P'-Q'$ at the full endpoint is

$$
 h=\log I-k^{-1}\log\|q\|^2-c(c_k+x)\tau ,\qquad \Lambda=H-c\,dd^c\tau .
$$

The enlarged thick-part disks of Appendix B have $w_k\ge1/2$ eventually. For all the indicated finite rational and power cuts with fixed norms there is also a uniform positive lower bound there. Thus submean bounds the area below by a positive constant times $\|q\|^{2/k}$. For the upper bound the log-frame supremum estimate of Appendix B gives

$$
 I/\|q\|^{2/k}\le C\left(1+\sum_e l_e+k+\sum_{i\in J} W_i\right).
$$

Indeed the node collars cost their logarithmic lengths, each positive order gives at least the decay $e^{-2l/k}$ by factoring a zero of the log coefficient on a fixed disk, and a zero order costs at most the cut integral on its disk. At fixed $k$ the $W_i$ are bounded over the finite stable cover by (C1); for the explicit cuts this follows directly by their decay. The uncut area on $E_+$ satisfies the same bounds without the $W_i$. Consequently $|h|=O_{k,x}(1+\tau)=o(L_\partial)$ at either endpoint, with constants allowed to depend on the entire factor at that level.

Apply the elementary comparison used to prove (9.5) on the projective bundle in degree $m'+D$. With $M H\ge\pm\Theta_\partial$ compare $Q'+\gamma MH$ to $P'+\gamma(MH-\Theta_\partial)$ by $\gamma L_\partial-h\to+\infty$. The smooth top power has no mass on the exceptional set, so dropping the nonnegative correction on the interior side and letting $\gamma\downarrow0$ bounds the interior mass by the smooth one. Reverse the roles with $\gamma L_\partial+h$; now $P'\ge x\Lambda\ge c_xH$ absorbs the smooth perturbation on the interior side. This gives equality of top masses, taking $\gamma\downarrow0$ with $k,x,y$ and the factor **fixed**. Finiteness at $x=y=1$ bounds every nonnegative coefficient of the two integrated polynomials. Equate the coefficients of $x^u y^{D-j-u}$, cancel the common multinomial factor within this bundle and multiply by $k^{m'-j}$ to prove (C24). In particular, for $\xi=c_1(\mathcal O(1))$ on the corresponding extended bundle the smooth side is

$$
 \sum_{l=0}^j\binom{m'+j}{j-l}(c_k/k)^{j-l} k^{-2l}
 \int_{\mathbb P E'_i}\xi^{m'+l}H^{D-l},\qquad i=0\ \text{or}\ b,
$$

by $k[F_i]=\xi+kc_k[H]$. In general the argument for (C24) needs only continuous local potentials over $B$, shifted semipositivity and the stated $o(L_\partial)$ bound on the potential difference at that level. No cutoff-uniform boundary estimate for $h$ was used.

**Hyperplane restriction and the two endpoints.** In $\mathbb P E'_i$ the divisor $\mathbb P E'_{i+1}$ is the zero locus of the tautological line mapping to $J_i$, hence has class $\xi+c_1(J_i)$. Restriction of $F_i$ is $F_{i+1}$. In the smaller pushforward insert this divisor class in place of one factor of $k[F_i]$, remembering $m'_{i+1}=m'_i-1$. This gives for $j\ge1$

$$
 [M_{i,j}]-[M_{i+1,j}]=D'_i[M_{i,j-1}],\qquad
 D'_i=\frac{c_k}{k}[H]-\frac{c_1(J_i)}{k^2}=[S_i]-[S_{i+1}] . \tag{C25}
$$

Indeed the factor left after subtraction is $kc_k[H]-c_1(J_i)$ with normalization $k^{m'_i-j-1}$, and $M_{i,0}=1$. Each $D'_i$ pairs nonnegatively with semipositive products. Moreover

$$
 \begin{aligned}
 0\le\int_Y D'_i M_{i,j-1} H^{D-j}
 &\le \int_Y D'_i(S_i+H)^{j-1}H^{D-j}\\
 &\le \int_Y\big((S_i+H)^j-(S_{i+1}+H)^j\big)H^{D-j} .
 \end{aligned}
$$

For the first upper bound apply (B.1) on $Y$ to the smooth $H$ part and on the smooth parts of the effective divisors to their contributions, restricting the bundle there. The base dimension there is $D-1$, so degree $j-1$ leaves exactly $D-j$ factors of $H$. For the last inequality factor the difference of powers; the first term gives the preceding upper bound and all others pair nonnegatively.

To see that the telescoped bound tends to zero put $W=(C_0+1)\Lambda-\Omega$. For $1\le j\le D$,

$$
 \limsup_k\int_Y(S_0+H)^jH^{D-j}
 \le\int_B W^j H^{D-j}
 =\lim_k\int_Y(S_b+H)^jH^{D-j} .
$$

In detail, with $P_k^0$ the divisor of the full determinant ideal and $\delta_k^0$ its normalized determinant class as in (9.4),

$$
 [S_0+H]=(C_0+1+bc_k/k)[H]-\delta_k^0-[P_k^0]/k^2 .
$$

The jet complex, Proposition 8.1 and the leading determinant calculation all allow jets of length zero: such summands are absent, their degree corrections and $\binom{m_i}{2}$ are zero, and the argument on vertical components is unchanged. Thus the **second** comparison of (9.5) bounds the full intersection by that of $G_a+(Me+bc_k/k)H$, with $G_a$ formed using $C_0$ and $e=a^{-1}+k^{-1}+\|\boldsymbol m/k-t\|_\infty$. The extra $bc_k/k$ comes from $(m+1)c_k/k=C_0+bc_k/k$. Apply the last comparison of (9.5), first letting $k\to\infty$ and then $a\to\infty$. At the raised endpoint all orders are positive with the same limiting ratios, so (9.5) and local convergence by exhaustion give the equality. This also covers positive orders tending to ratio zero outside $J$. The two endpoint intersections are ordered by (C25); hence their difference tends to zero. Summing the bounds for $D'_i$ and using (C24) proves (C23). Degree zero is identical on both sides by the vertical class.

**No asymptotic boundary loss.** On $B$ expand

$$
 M_j(A)=\sum_{d=0}^j\binom{m+j}{j-d}(c_k/k)^{j-d}(-1)^d T_d\Lambda^{j-d} .
$$

For $A_+$ replace $m,T_d$ by $m_+,T_d^+$. The scalar coefficients are bounded and differ by $O(1/k)$ for each fixed $j$. Thus the positive measures of (C23) differ locally by $o(1)$ in total variation by the local powers just proved and Corollary 7.5. The kernel measures $M_j(A_+)\Lambda^{D-j}$ are tight by the finite-area tail argument after (9.7), taking the pure shifted area term. Subtract the integral of a single compactly supported cutoff from the two total masses in (C23). Tightness therefore transfers to $M_j(A)\Lambda^{D-j}$. Finally

$$
 T_d=(-1)^d\sum_{j=0}^d\binom{m+d}{d-j}(-c_k)^{d-j} k^{j-d} M_j(A)\Lambda^{d-j} .
$$

The coefficients are bounded, and the trace against $H^{D-d}$ of each positive term without its scalar is bounded by a fixed multiple of $M_j(A)\Lambda^{D-j}$. Positive trace controls the absolute values of the chart coefficients. This proves tightness of their total variations. The zero-extended target is integrable by the finite-area proof. Exhaustion and the local $L^1$ convergence now give (C2). In particular the supremum of the errors on tests with bounded coefficient sup norm tends to zero; no derivatives or closedness are needed.

#### 8. Quantifiers and limits of independence

There is no restriction on the relative rates of removal, even for depths growing faster than any prescribed sequence. To prove the compact-uniform assertion for (C2), first note that $U_d(t)=\Omega(t)^d/d!$ with zero extension is continuous in coefficient $L^1$ in the angles. Indeed, given $t^{[a]}\to t$, approximate each $U_d(t^{[a]})$ to within $1/a$ by a finite-area pushforward with positive orders $\max(1,\lceil k_a t_i^{[a]}\rceil)$ and strictly increasing $k_a$. This is possible by the finite-area conclusion above. The chosen ratios tend to $t$, so those same pushforwards converge to $U_d(t)$ by that conclusion for sequences. This proves continuity without a separate identification of $\Omega$.

A contrary sequence for the full ceiling prescription on a compact subset of $V>0$ has a subsequence of angles converging to some $t$ with a fixed set $J$ of actual zero angles along the subsequence. At any additional limiting zeros the orders along this subsequence are positive. With fixed defining norms and minimum depth tending to infinity the rational cuts satisfy (C1) when $J\ne\varnothing$, so (C2) and the continuity just proved contradict the failure. The same argument applies to families satisfying the factor hypotheses with common chart bounds on every such nonempty-$J$ subsequence. If $J=\varnothing$ we take $w_k\equiv1$ and apply the finite-area conclusion directly. This uniformity statement concerns stable-chart $L^1$; it does not require a statement for extra weights when the actual zero set is empty.

**Finiteness alone is not an invariance principle.** If $D>0$ and an admissible weight is multiplied by $e^{f_k\circ\pi}$ for smooth real base functions, the first normalized pushforward changes exactly by

$$
 -\frac{m+1}{k}\,dd^c f_k .
$$

Indeed the curvature gains $k p^*dd^c f_k$ and only one added horizontal factor survives in degree one, by the fiber mass. A fixed compactly supported $f$ with nonzero Hessian changes even the weak limit. In particular, convergence at each fixed angle vector and common constants in (C1) do not suffice for uniformity. Choose distinct vectors $t^{[k]}\to t$ with the same nonempty zero set in a positive-dimensional angle face of positive area. Multiply the rational weight by $e^{f\circ\pi}$ only at level $k$ for the vector $t^{[k]}$. Each fixed vector sees at most one change, but the diagonal sequence acquires the nonzero limit correction $-Vdd^cf$ and fails the required convergence off the sections. Even convergence of the multiplier to one in $C^1$ with bounded second derivatives does not suffice for total variation in general: in a smooth base coordinate patch take $f_k=k^{-2}\zeta\cos(k\operatorname{Re}s_1)$ with $\zeta$ a smooth compact cutoff equal to one on a smaller box. One can work in a chart with no effective stabilizer, or sum the translates of the construction on disjoint copies of the box under the effective chart group. The $s_1\bar s_1$ coefficient of its complex Hessian on that box is $-\cos(k\operatorname{Re}s_1)/4$, whose $L^1$ norm stays bounded below. Since $(m+1)/k\to V>0$, the new sequence cannot have (C2). This concerns uncontrolled base dependence, not the rate of removal of the cuts covered above.

**Why the fixed-level distinction matters.** Take $g=0$, $n=5$ and $t=(0,6/5,1/10,1/10,1/10)$, with ceiling orders. Use the rational cutoff of any finite depth $R>0$ and denote the two degree-one pushforwards by $T^R_{k,1}$ and $T^+_{k,1}$ as in the statement. Then $V=3/2$ and $D=2$. On the boundary divisor with a tail carrying just marks $1,2$, every section of the extended full subbundle vanishes on the tail. Indeed the ambient log power there has degree $k$ and the jet equations at mark $2$ persist by closure, imposing order $\lceil6k/5\rceil>k$. In fact write $a=\lceil6k/5\rceil-k$. On a trait transverse to the generic point of $\Delta_{12}$, the tail $C$ has self-intersection $-1$. For every $0\le h<a$ the restriction to $C$ after twisting by $-hC$ still has negative degree $-a+h$. Successively dividing by $C$ shows that the leading coefficient at the first mark vanishes to order at least $a$. Thus the divisor of $J_0\to\mathcal O$ contains the strict transform of $\Delta_{12}$ with multiplicity at least $a$.

For either endpoint $M_1(P)=-T_1+(m'+1)(c_k/k)\Lambda$ with its own projective dimension and pushforward. By (C24) with $j=1,u=0$, (C25) and $\int_B\Lambda H=\int_{\overline B}H^2$ (the cutoff argument before (9.7)),

$$
\int_B (T^R_{k,1}-T^+_{k,1})H=k^{-2}\int_Y c_1(J_0)H\le -\frac{a}{k^2}\int_{\Delta_{12}}H<0
$$

for every sufficiently large fixed $k$ and every finite $R>0$. The $c_k/k$ terms cancel. In particular removing the cutoff at fixed level on the compactification cannot in general be replaced by taking the finite-area subbundle.

**References**

- [Result] [Bierstone and Milman, Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant](https://arxiv.org/abs/alg-geom/9508005v2) — Theorem 1.10, p. 7, and universality on p. 11. Principalize the product of the finitely many boundary ideals; the individual factors are then invertible, and the canonical centers agree under local chart isomorphisms.
