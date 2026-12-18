# Proof `R-OHBCVKSQ`

<!-- navigation -->
[Statement](../README.md) `R-OHBCVKSQ` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-JVTH2G3M](../../lattice-rank-bound/proofs/main.md) — Select the logarithmic Lie lattice and identify the integral of its projection codimensions.
- [R-F937OM0S](../../total-pivot-length/proofs/main.md) — Bound the total length of the transversal pivots at irrational penalties.
- [R-HS5BF6ZA](../../transversal-basis-minimax/proofs/main.md) — Obtain simultaneous row prices at zero penalty.
<!-- /inputs -->

**Argument** **Uniform approximation.** Write $A$ for log discrepancy, $V_j=H^0(X_b,jP_b)$ and $S_j=S_{jP_b}$. Pass to finitely many smooth locally closed base strata with fixed Hilbert polynomial. The spaces $V_j$ form bundles by klt vanishing and base change. Semistability gives $S_P(v)\le pA(v)$ and the maximal normalized order satisfies $T_P\le(n+1)S_P$. We use

$$
S_j(v)\le S_P(v)+O(A(v)/j),\qquad
0\le S_P(v)-\widetilde S_j(v)\le C A(v)/j.
$$

The latter is Blum–Liu's family approximation using integral closures of powers of base ideals. For the former normalize $A(v)=1$ and choose a flag of general intersections of a common very ample multiple $lP$ down to a curve, then a smooth point. The first $n-1$ normalized flag coordinates sum to at most $1/l$ and the last is at most $(lP)^n/l$ by degrees. The convex region under the concave transform is thus in a fixed box, with height bounded by $(n+1)p$. Its volume is $S_P(v)P^n/n!$. Attach horizontal cubes of side $1/j$ to the vertical intervals at the degree-$j$ flag values. By the flag inequality of Blum–Jonsson their union has volume at least $\dim V_j\, S_j(v)/j^n$. It lies in the horizontal thickening of the region, which increases volume by $O(1/j)$ by projection along one coordinate at a time. Hilbert polynomial asymptotics give the assertion.

**Common centres.** Suppose a sequence of tuples of marks $y_1,\ldots,y_q$ outside $\mathcal C_q$ has valuations $v_i$ whose centres contain $y_i$, and a reference valuation $v_0$. Assume $A(v_i)\to1$, $S_P(v_i)\to p$ for $0\le i\le q$, and $\sup_{0\ne f\in V_l}|v_i(f)-v_0(f)|\to0$ in every fixed degree $l$ (ignore empty spaces). We show this is impossible. This will already prove the single-valuation assertion by using one normalized valuation for all the marks and the upper approximation above.

Choose a fixed $C_0$ exceeding all $T_P(v_i)$, and put $w_i=v_i/C_0$, $a=1/C_0$. For each member of the sequence form the integer filtration $\mathcal F^r V_j=\{f:w_0(f)\ge r\}$. Let $\mathfrak b_{r,\le l}$ be the sum of the base ideals of $\mathcal F^r V_j$ for $1\le j\le l$. For fixed positive $r,l$, the marked orders of the ideal are at least $r-o(1)$, so
$r\,\mathrm{lct}_{y_i}(\mathfrak b_{r,\le l})\le a+o(1)$, with threshold zero for the zero ideal. Also $\liminf\widetilde S_l(\mathcal F)\ge pa-O(1/l)$, since rounding the filtration down shifts the normalized integration variable by at most $1/l$.

Take finite truncations in relative flag varieties over the marked open set, allowing the finitely many dimension vectors. Multiplicativity is closed. Each of the displayed numerical invariants is constant on a dense open of any irreducible parameter subvariety. Indeed resolve the generic fibre and the finitely many nonzero base ideals and spread out, shrinking until the intersections of components are relatively smooth and incidences of their proper images with the marks are constant. Discrepancies and multiplicities are then constant. The volumes defining $\widetilde S_l$ are top intersections of the generated moving divisors on that resolution. A finite extension at the generic point can be handled by dominant base change followed by restriction to a dense open in its image.

At each stage choose a minimal closed set containing infinitely many of the remaining truncations. Pass to the subsequence of truncations in this set. These irreducible sets map dominantly to their predecessors by minimality. Intersect the nonempty opens of constancy with inverse images of the earlier ones. Chevalley and uncountability, as in Blum–Jonsson Lemma 6.6, give a compatible sequence of complex points. We obtain one marked fibre outside $\mathcal C_q$ and one multiplicative filtration there, with $S(\mathcal F)=\lim_l\widetilde S_l(\mathcal F)\ge pa$. The ideals stabilize for each $r$ by Noetherianity, giving graded ideals $\mathfrak b_r$ with $r\,\mathrm{lct}_{y_i}(\mathfrak b_r)\le a$. Positive $S$ and multiplicativity ensure nonzero ideals at every level.

At each mark normalize computing divisors of $\mathfrak b_{j!}$ to ideal order $j!$. Their discrepancies are at most $a$. Every nonzero local function has bounded value by its positive local threshold. Compactness of the product of these intervals gives a subnet converging pointwise to a valuation $w_i'$ on the function field, nonnegative on the local ring. Since $\mathfrak b_r^{j!/r}\subset\mathfrak b_{j!}$ eventually, $w_i'(\mathfrak b_r)\ge r$. By inclusion of filtrations, semistability and discrepancy semicontinuity,
$pa\le S(\mathcal F)\le S_P(w_i')\le pA(w_i')\le pa$.
All these valuations coincide. Indeed in each degree the common filtered spaces lie in each valuation filtration with integrated normalized codimension tending to zero, by equality of the limits of their means. A positive difference on $f\in V_l$ separates the subspace $f^hV_{m-hl}$, $h=\lfloor(1-\theta)m/l\rfloor$, over an interval of positive normalized length for small fixed $\theta>0$. The possible error in each order from the second factor is at most $T_P(m-hl)$, whereas the gap on $f^h$ grows as $h$. The subspace has limiting dimension fraction $\theta^n$, contradicting vanishing integrated codimension. Ratios of sections generate the function field.

On the complement complex in Liu–Xu–Zhuang's proof of Theorem 5.1, $S$ and $A$ are locally linear on the smallest rational PL subspace through this common minimizer. Their nonnegative difference $A-S_L$ vanishes there locally because it vanishes at an interior point. Rational approximation in the same open face gives a divisorial minimizer with the same centre. All marks lie on it, a contradiction.

**One simultaneous basis.** If the determinant statement fails, take $m\to\infty$ and divisorial orders $v$ over the product with $v(D_U)\ge(1-o(1))mp A$, where $A$ now denotes the product discrepancy of $v$. The marking condition is open for fixed $m$, so it holds at a general point of each centre. On a resolution $Z$ write $K_Z+B^*=K_X+B$ by pullback. On a smooth model of $Z^N$ extracting $v$ let $t$ be its uniformizer and $x_i$ the projections to $Z$. Work over the valuation ring. Take the Lie lattice of the rank estimate with $C=\sqrt m$, colength $e$, projection colengths $d_i$, and $Q=\sum_i(d_i-v(x_i^*B^*))$. The logarithmic Jacobian gives $Ce\le Q\le A+e$.

Augment each evaluation row by all ordered derivatives in a lattice basis, including the empty word. Let $h(s)$ minimize order plus $s$ times total word length for determinants with one row per label. It is piecewise linear from $T_0=h(0)$ to the constant $v(D_U)$, since only nonnegative integral order-length pairs are needed and these have finitely many minimal elements. At irrational $s>0$ the total pivot length estimate bounds its slope by $nC c_s$ with $\int c_s\,ds=A+e-Q$. Thus
$T_0\ge v(D_U)-nC(A+e-Q)\ge(1-o(1))mpA$ and $Q\le(1+o(1))A$.
At zero take finitely many words generating each row module. The transversal minimax formula gives rational row prices $\lambda_i$ with unrestricted minimum adjusted order $T_0+\sum_i\lambda_i$ (rational linear programming). Integral column elimination choosing a minimum adjusted entry at each stage gives a column basis $p_l$ with $v(rp_l)+\lambda_i\ge\beta_l$ for every word row $r$ of label $i$. Clearing the rest of each pivot row uses integral coefficients since its price is constant. The triangular pivot minor realizes $\sum_l\beta_l=T_0+\sum_i\lambda_i$. With $\bar\beta$ their mean put $u_i=(\bar\beta-\lambda_i)/(mp)$ and $a_l=(\beta_l-\bar\beta)/(mp)$. Then $\sum_l a_l=0$ and $\sum_i u_i=T_0/(mp)$.

Freeze the columns on a transverse curve through a general point of the extracting divisor. They yield sections $s_l(t)$ whose reductions $s_l$ are one basis of $U$. For each label there exists a divisorial multiple or zero valuation $v_i$ with centre containing $y_i$ and

$$
A(v_i)\le d_i-v(x_i^*B^*),\qquad v_i(s_l)/(mp)\ge u_i+a_l.
$$

To prove this, retain positive $m_l=mp(u_i+a_l)$ and form the local ideal generated by $s_l(t)^{M/m_l}$ for common integral multiple $M$. If none occur use zero. Otherwise a special-fibre local threshold larger than $(d_i-v(x_i^*B^*))/M$ allows a rational $\lambda$ strictly between. Take $r$ general combinations with coefficients $\lambda/r<1$. Bertini on a principalization gives lc on the special fibre, and inversion of adjunction gives lc with the fibre of coefficient one. Only now pull back to $Z$, allowing negative coefficients in $B^*$.

Flow from the transverse curve by $n$ lattice fields projecting to a basis of the $i$th image lattice, recording the original curve parameter and the projected point. Along $t=0$ this map has Jacobian order at most $d_i$ by setting flow times to zero. Its boundary order is $v(x_i^*B^*)$, since the fields preserve the extracting divisor and the local boundary equations are powers of $t$ times units at a general point. Taylor coefficients in the flow times are ordered word evaluations with the column coefficients frozen, so the ideal order is at least $M$. These divisibilities hold on a common open set since vanishing along the prime Cartier divisor implies divisibility there for regular functions. The lc Jacobian inequality would give $1+v(x_i^*B^*)+\lambda M\le1+d_i$. Indeed on resolving to normal crossings the wedge of the pulled-back differentials loses at most one power of the transverse parameter from their total orders. This contradiction gives the desired valuation by normalizing a local computing divisor to ideal order $M$.

**Selection.** Rescale all orders and offsets to $A=N$. By extending adapted bases, the normalized maximal mean in $U$ is at most $(\dim V_m/N)S_m(v_i)/p\le(1+o(1))A_i$, where $A_i=A(v_i)$. Hence the nonnegative deficits $(1+o(1))A_i-u_i$ sum to $o(N)$. Some reference label $0$ with $A_0\ge1/2$ has relative deficit tending to zero since these labels carry discrepancy at least $N/2-o(N)$. First delete labels whose deficits exceed a sufficiently slowly decreasing cutoff, then delete those with $A_i>4/\alpha$. In total, fewer than $\alpha N$ labels are deleted. Select the prescribed marks from the remainder. Divide all retained valuations and offsets by $A_0$. Their discrepancies are bounded and $u_i=A_i+o(1)$.

The spaces spanned by $s_l$ with $a_l\ge t$ are contained in $F_i(t)=\{s\in U:v_i(s)\ge mp(u_i+t)\}$. The integral over $t$ of each codimension divided by $N$ is the normalized mean order in $U$ minus $u_i$, hence $o(1)$. If $u_i-u_j>3\zeta>0$, then on $-u_i+\zeta<t<-u_j$ the space $F_j(t)$ is full, but $F_i(t)$ misses a positive fraction. Multiply $V_{\lfloor\theta m\rfloor}$ by a section in the complementary degree avoiding the centre of $v_i$, then intersect with $U$. All nonzero orders are below $mp\zeta$ for small $\theta$, by the bound on $T_P$. The intersection loses only $o(N)$ dimensions. This contradiction forces $u_i\to1$. The same power-subspace argument as above, intersecting with $U$, proves uniform agreement on each fixed degree. The expected orders now tend to $p$ by the upper approximation and the lower bound on the means in $U$. This is the impossible marked sequence of the first step.

**Notes** The rate of approximation by the subsystems is prescribed in advance. The flag estimate provides family uniformity, while the opposite approximation concerns integral closures. The marked limit retains only a Zariski-open incidence test. No limit of analytic integrals is used.

**References**

- [Kawakita, main theorem](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along a reduced divisor with effective boundary.
- [Blum–Jonsson, §1.5, Lemmas 2.6 and 2.9, Corollary 2.10, §5 before Theorem 5.3, Lemma 6.6 and proof of Proposition 6.7](https://arxiv.org/abs/1706.04548v2) — Discrepancy semicontinuity, expected-order bounds, integral-closure volumes and compatible constructible choices over $\mathbb C$.
- [Blum–Liu, Corollary 5.11](https://arxiv.org/abs/1808.09070v2) — Uniform approximation of the expected order by the integral closures of base ideal powers.
- [Liu–Xu–Zhuang, Corollary 3.4, Theorems 4.1 and 4.5, proof of Theorem 5.1](https://arxiv.org/abs/2102.09405v3) — For $\delta=1<(n+1)/n$, the minimizing valuation lies on a complement complex. Local linearity there yields divisorial minimizers on the same open face.
- [Liu–Xu–Zhuang, Theorem 2.9 and proof of Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Valuative criteria for semistability and stability of log Fano pairs.
