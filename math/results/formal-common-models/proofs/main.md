# Proof `R-3M5G1LFF`

<!-- navigation -->
[Statement](../README.md) `R-3M5G1LFF` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-46DRT9QM](../../lattice-cones-and-complements/proofs/main.md) — The bounded common complement provides one index for every primary approximation and one function at that index.
<!-- /inputs -->

**Argument** Fix the index $N=N(n)$ of the bounded common complement for smooth algebraic germs with zero boundary. On such a germ the canonical bundle is locally trivial, so for a primary graded sequence of threshold one the complement supplies a single function $f$ with $\operatorname{lct}(f)\ge1/N$ and $v(f)=N$ for every computing valuation normalized by $A(v)=1$.

Write $S=\widehat R=k[[z_1,\ldots,z_n]]$ and use $\mathfrak m$ for the maximal ideal. Jonsson–Mustaţă, Corollary 5.11 and Proposition 5.13(i), extend each normalized computing valuation to $S$ with the same discrepancy. Write $\mathfrak d_\bullet$ for the input. Each such $v$ has asymptotic order $1/c$. Let $C_p$ consist of those with $v(\mathfrak m)\ge1/p$. For nonempty $C_p$ put $\mathfrak a_{p,j}=\bigcap_{v\in C_p}\{v\ge j\}$ in $S$, with level zero equal to $S$. These primary graded sequences contain $\mathfrak m^{pj}$ at level $j$.

Each new threshold is at most one by any listed valuation. Completion preserves individual thresholds by faithful flatness and regularity, using Proposition 1.9. For graded input, $\mathfrak d_lS\subseteq\mathfrak a_{p,\lfloor l/c\rfloor}$ since the asymptotic order is an infimum. Multiplying the threshold inequality by $\lfloor l/c\rfloor$ and taking a divisible subsequence with $l\operatorname{lct}(\mathfrak d_l)\to c$ gives the lower bound one.

For subadditive input $\mathfrak d_{i+j}\subseteq\mathfrak d_i\mathfrak d_j$, take $l=\lceil c(j+1)\rceil$. Controlled growth gives $v(\mathfrak d_l)\ge l/c-1\ge j$ by Proposition 6.5, and $c=\inf_l l\operatorname{lct}(\mathfrak d_l)$. Thus $j\operatorname{lct}(\mathfrak a_{p,j})\ge jc/l\to1$. In both cases every valuation in $C_p$ computes the new threshold.

Contract the new sequence to $k[z]_{(z)}$. Extension recovers each ideal by the containment of a maximal-ideal power. Thresholds, values and discrepancies agree by the same completion results. The bounded common complement on this smooth algebraic germ gives a single function with threshold at least $1/N$ and order $N$ at every valuation in $C_p$. Hence $U_p=\mathfrak a_{p,N}$ has threshold $1/N$ independently of $p$.

Put $U=\bigcap_pU_p$. The decreasing images modulo each $\mathfrak m^L$ stabilize by finite length. Consecutive stable images map onto one another, by choosing $p$ large enough for both levels. Every stable residue lifts compatibly, and completeness gives an element of $S$ lying in every $U_p$ by Krull intersection. Thus $\operatorname{lct}(U+\mathfrak m^L)\ge1/N$. This rules out $U=0$ since $\operatorname{lct}(\mathfrak m^L)=n/L$. For each closed-center $u$, $\min(u(U),Lu(\mathfrak m))\le NA(u)$ gives $u(U)\le NA(u)$ as $L\to\infty$.

To extend the inequality to divisors, take a resolution of $U\mathfrak m$. By properness every relevant divisor meets the closed fiber. At a point of intersection, give that divisor weight one and the other boundary components through the point positive weights tending to zero. This approximates it by closed-center valuations and preserves the inequality by linearity on the face. Thus $\operatorname{lct}(U)\ge1/N$. Each selected extension has $U$-value at least $N$ and discrepancy one, so all compute this single threshold. Strict retraction places them on one resolution of $U$.

**Notes** The index is uniform in the primary approximations. The argument permits the infimum of the maximal-ideal orders to be zero and makes no algebraization assertion about the common model.

For a single closed-center $v$ with $A(v)=1$ on a smooth algebraic germ, the one-level test is a consequence of the complement statement. If $v$ computes some finite positive ordinary graded-sequence threshold, it computes its own primary valuation ideals by Jonsson–Mustaţă, Theorem 7.8. Their threshold is one since taking powers gives asymptotic order one. The function above gives $(f)\subseteq\{v\ge N\}$, hence $\operatorname{lct}(\{v\ge N\})=1/N$ by testing with $v$. Conversely this equality forces $v(\{v\ge N\})=N$, so the powers of that ideal suffice.

**References**

- [Jonsson–Mustaţă, 1011.3699v3, Proposition 1.9, Corollaries 5.4 and 5.11, Propositions 5.13 and 6.5, Theorem 7.8](https://arxiv.org/abs/1011.3699v3) — Regular base change, completion, controlled growth and the valuation-ideal criterion.
- [Comparison] [Jihao Liu, liuxiv 2612.0047v1, Theorem 1.2, p. 2](https://jihaoliu.org/abs/2612.0047/) — For smooth complex algebraic germs with zero boundary the common function for primary graded sequences follows directly, since the Cartier index is one. Together with the valuation-ideal criterion this also gives the one-level test.
