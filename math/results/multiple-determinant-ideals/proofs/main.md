# Proof `R-7J2VSFX8`

<!-- navigation -->
[Statement](../README.md) `R-7J2VSFX8` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Take $\delta^{-1}=\sup_w\sum_j c_j S_{V_j}(w)/A_{X,\Delta}(w)$ over nontrivial divisorial valuations, with $S_V$ the maximal mean basis order. Use the sum boundary on products. If every nonzero section in every system is nowhere vanishing, both thresholds are infinite. Otherwise fix a prime divisor of log discrepancy $A$ over the product, realised on a smooth model over $Z^M$, where $Z\to X$ is a log resolution with crepant boundary $B$. Work in its discrete valuation ring with uniformizer $t$, using frames from $X$.

For each system choose a partition minimising the valuation $v$ of the product of determinants and denote that minimum by $T$. This is finite: evaluations span the dual since no nonzero section vanishes everywhere, and the labels are generically independent points. Write $r_i$ for the evaluation rows and $q_l$ for the dual column in label $l$'s group. The directed edge from $i$ to $l$ has cost $v(r_i q_l)$.

Suppose there is a negative cycle. Choose one of shortest length and write its total cost as $W<0$. Move each row on the cycle into its successor's slot. In the determinant expansion for the ratio of the new product to the old one, this cyclic assignment contributes a term of cost $W$. Call an edge a shortcut if it does not go to the successor. Each competing permutation with $s\ge1$ shortcuts costs at least $(d-s)W\ge0$. Here the paths obtained by expanding the shortcuts along the cycle, together with the successor edges, cover the cycle $d\le s$ times. Indeed closing each shortcut by the complementary path bounds its cost below by its path cost minus $W$, counting a loop as one full turn. Conservation gives equal covering counts and for cycle length $l$ one has $dl\le l-s+sl$. Hence the unique lowest term would contradict optimality.

Shortest paths from an added source with zero-cost edges give integral weights $\lambda_i$ with $v(r_iq_l)+\lambda_i\ge\lambda_l$. For any column $p$ over the fraction field, expansion in the dual columns of any group shows that the minimum $g(p)=\min_i(v(r_i p)+\lambda_i)$ is attained in every group. For integral $a$ and $g(p)\ge a$ the residues of $t^{\lambda_i-a}r_i p$ form its initial space, which projects injectively to every group. Initial vectors supported on $I$ thus span dimension at most $|I|/m_j$.

Let $\mathcal H$ start as the lattice of vector fields logarithmic at the divisor. For a full sublattice write $e$ for its colength there and $d_i$ for the colength of its projection to the tangent space of the $i$th factor of $Z$ over the valuation ring. Put $b_i=v(B_i)$ for the pulled-back boundary. The full logarithmic Jacobian has order $A+\sum b_i$, so $Q=\sum(d_i-b_i)\le A+e$ by projection.

If $a=\min_{D\in\mathcal H,i}(v((Dr_i)p)+\lambda_i)<g(p)$ for some system and column, take $I$ to be all attaining labels. The joint residues of $t^{\lambda_i-a}(Dr_i)p$ are initial vectors of $-Dp$ since $D$ preserves valuation ideals. Each nonzero coordinate factors through its projected lattice modulo $t$, since $Dr_i$ depends linearly on that projection and the scaled expression is integral on the lattice. The joint rank is at most $|I|/m_j$. Replacing $\mathcal H$ by this kernel raises $Q$ by at least $|I|$ and $e$ by that rank. Initially $e=0$ and $d_i\ge b_i$: in coordinates adapted to the simple normal crossing support of $B$, the derivative of each boundary parameter is divisible by its full power of $t$, and each coefficient is at most one. Each replacement preserves $m_*e\le Q$ for $m_*=\min m_j$. Since $Q\le A+e$ and $m_*>1$, the strictly increasing integer $e$ is bounded, so the operation terminates. Now $g(Dp)\ge g(p)$ by Leibniz, and the same rule inductively gives $v((D_{\mathrm{word}}r_i)p)+\lambda_i\ge g(p)$ for every ordered derivative word.

Clear the row of a least weighted pivot by integral column operations and recurse in the other columns. This gives a unimodular basis with $g$-values $\beta_l$ summing to the least weighted minor order. Every group realizes that minimum: the weighted rows $t^{\lambda_i}r_i$ are integral combinations of those of any group by the edge inequalities. Thus $M\bar\beta_j-\sum_i\lambda_{ji}=T_j$, restoring system indices and taking column means.

Restrict the column coefficients to a smooth curve transverse at a general point of the product divisor, with parameter $t$. Unimodularity gives bases even at $t=0$. The resulting sections define a divisor with weights $c_j/N_j$ on the curve times $X$. At coefficient $\delta$ it is lc on the central fibre together with $\Delta$ by the definition of $\delta$. Kawakita applies before crepant pullback to $Z$: the fibre is normal Cartier, the remaining boundary effective without a fibre component, and the different is the indicated restriction. Thus adding the central fibre with coefficient one gives lc near it.

For label $i$ choose $n=\dim X$ fields projecting to a lattice basis. From the transverse curve compose their formal flows in order with independent times, project to the $i$th copy of $Z$ and retain the original parameter $t$. The Jacobian order along $t=0$ is at most $d_i$ by setting all times zero. Tangency preserves the boundary order $b_i$, since each pulled-back boundary parameter is a unit times a power of $t$ near the chosen point. Taylor expansion with column coefficients frozen on the curve gives basis divisor order at least $\sum_j c_j(\bar\beta_j-\lambda_{ji})$ by the word inequalities. Indeed, choose one chart where the fields, rows and columns are regular and $t$ cuts out the prime divisor. All words are then regular there, so generic divisibility by powers of $t$ holds throughout the chart.

The map is dominant by its nonzero Jacobian and lifts to a log resolution at the DVR of $t=0$ by properness. There the crepant coefficients are at most one, even if some are negative. If the crossing parameters pull back with orders $u_l$, the lifted Jacobian has order at least $\sum_l u_l-1$, since in the wedge of logarithmic differentials at most one $dt/t$ occurs. Adding the resolution Jacobian gives the same comparison downstairs: the full boundary order is at most one plus the map's Jacobian order. The central fibre cancels the one, so

$$
\delta\sum_j c_j(\bar\beta_j-\lambda_{ji})\le d_i-b_i.
$$

Summing gives $\delta\sum_j c_j T_j\le Q\le m_*A/(m_*-1)$.

Conversely, blow up the product of $M$ copies of a prime divisor over $X$ on a smooth model. The exceptional divisor has log discrepancy $MA_{X,\Delta}$ and order at least $MS_{V_j}$ for every partition, as is seen by using adapted bases.

**Notes** The improved colength estimate removes the dimension factor. The proof uses its own kernel iteration, independent of the asymptotic derivative argument.

**References**

- [Kawakita, Theorem, p. 1](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along a reduced divisor with effective boundary.
- [Method] [Fujita–Odaka, proof of Theorem 2.5, p. 8](https://arxiv.org/abs/1602.01305v2) — The same product blowup tests all partitions at once.
