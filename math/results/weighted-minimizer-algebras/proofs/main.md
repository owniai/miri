# Proof `R-NWKC193F`

<!-- navigation -->
[Statement](../README.md) `R-NWKC193F` · [Q-C8TZCHEN](../../../public-questions/projective-weighted-minimizers.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-48PNBIFW](../../cone-comparison-criterion/proofs/main.md) — Apply strict comparison to the positively shifted section valuation on the cone.
<!-- /inputs -->

**Argument** Let $v$ be a minimizer and $R=\bigoplus_{m\ge0}R_m$ with $R_m=H^0(X,mL)$. On the section cone $C=\operatorname{Spec}R$ take the boundary induced by $\Delta$ and write $A$ for log discrepancy on the indicated pair. Include the grading torus in the action of $T\subseteq\operatorname{Aut}(X,\Delta)$, passing to a finite isogeny to linearize $L$ if necessary and taking the effective image. The positive grading gives a good action. For a homogeneous section $s$ take its order in a local frame at the valuation center, extending to sums of different degrees by the minimum. Write $\bar v$ for this lift and $w=\bar v+\rho d$ for the lift shifted on homogeneous sections by $\rho>0$ times the degree $d$.

Let $u$ be an invariant quasi-monomial competitor satisfying $u\ge bw$ on $R$, $b\ge0$. Restrict to the degree-zero fraction field $K(X)$ to obtain a $T$-invariant valuation $z$, possibly trivial. For a rational frame $\tau$ of $L$ regular and invertible at its center, $K(C)=K(X)(\tau)$ by ampleness. Grading invariance gives $u=\bar z+a d$ with $a=u(\tau)$. Testing a positive-degree section nonvanishing at the center of $z$ gives $h=a-b\rho\ge0$. Thus $U=\bar z+h d\ge b\bar v$ by subtraction on homogeneous sections.

The cone formulas give $A(u)=A(z)+a/r$ and $A(w)=A(v)+\rho/r$. Indeed the total space $\pi:Y\to X$ of $L^{-1}$ contracts its zero section $E$ to the vertex of the normal section cone and is isomorphic off $E$ to the punctured cone. This works without generation in degree one: on a section chart one localizes the full section ring, and properness follows by taking a sufficiently divisible Veronese and the finite fiberwise power map. Since

$$
K_Y+\pi^*\Delta+(1-1/r)E\sim_{\mathbb Q}\pi^*(K_X+\Delta+L/r)\sim_{\mathbb Q}0,
$$

pushing down a principal multiple gives crepancy. The cone pair is klt since the displayed sub-pair is sub-klt, even when $1-1/r<0$. On the pulled-back bundles over log smooth models of $X$, monomial lifts add the fiber weight times $1/r$ to discrepancy. Retracting a general lift on these models gives the lifts of the base retractions with the same fiber weight. Taking the supremum gives the lower bound for its discrepancy, in particular $A(z)<\infty$. Conversely these retractions converge pointwise to the lift by the minimum formula in a fixed frame, giving the upper bound by lower semicontinuity. Thus $w$ is invariant, has finite discrepancy and is centered at the vertex by the positive shift.

For each filtration $F$ used here on the section ring write $F(s)$ for the jump of a nonzero section and set

$$
S_g(p;F)=\lim_m\frac{\sum_j g(p(s_j)/(mr))\,F(s_j)}{mr\sum_jg(p(s_j)/(mr))},
$$

where the degree-$m$ basis is adapted to $p$ and $F$. For a base valuation use its lift in this definition. The weighted means use bases adapted separately to the pairs $(p,U)$ and $(p,\bar v)$. Intersecting each filtration level with a $p$-level and mapping to the associated graded piece preserves inclusions. Thus each induced jump increases under $U\ge b\bar v$. Since the $p$-multiplicities are unchanged, the weighted difference dominates the unweighted difference times $\min g/\max g>0$ on a fixed compact interval containing the normalized $p$-jumps.

For a nonconstant eigenfunction $f$ of degree $k$, put $\ell=\lfloor m/(2k)\rfloor$. Extend a $\bar v$-adapted basis of $f^\ell R_{m-k\ell}$ to one of $R_m$ adapted to $\bar v$. Each vector of the subspace gains at least $\ell(U(f)-b\bar v(f))$ by multiplicativity, and all other gains are nonnegative. The sum of the $U$-values of this basis is at most the $U$-jump sum. The subspace has limiting dimension proportion $2^{-\dim X}$ by the Hilbert polynomial, and $\ell/m\to1/(2k)$. The jumps are linearly bounded by the cone Izumi estimate after a positive degree shift, since vertex order is at most section degree. Passing to the limits of Blum–Liu–Xu–Zhuang, Theorem 3.3, gives, with $e_f=(\min g/\max g)2^{-\dim X}/(2kr)$ independent of $u,b$,

$$
S_g(p;U)-bS_g(p;\bar v)\ge e_f(U(f)-b\bar v(f)).
$$

With $\delta=\delta_{g,T}$, the minimizing property for $v$ gives $A(z)\ge\delta S_g(p;\bar z)$ with equality at $v$, hence

$$
A(u)-bA(w)\ge\delta(S_g(p;U)-bS_g(p;\bar v))+(1-\delta)h/r.
$$

Here the shift contributes $h/r$ to $S_g$ and the last term is nonnegative because $\delta\le1$. Moreover $\delta>0$ by the computing equality and $U(f)-b\bar v(f)=u(f)-bw(f)$. For trivial $z$ use $A(z)=S_g(p;\bar z)=0$. Thus the strict comparison criterion on the cone gives finite generation for $\operatorname{gr}_wR$. Keeping the section degree $m$ and subtracting $\rho m$ from the valuation degree recovers the associated graded algebra for $\bar v$ by regrading.

**Notes** The shift must be removed from the competing valuation before using minimality. The weighted argument uses only two filtrations at a time and the strict positivity of the weight on the compact support. It applies the cone criterion to the projective section ring; it does not assume quasi-monomiality of the minimizer or assert attainment of the infimum.

**References**

- [Question + Result + Comparison] [Blum–Liu–Xu–Zhuang, Theorem 3.3, §4.1, Question 5.3 and Theorem 5.4](https://arxiv.org/abs/2103.15278v2) — Weighted limits and the projective question. Theorem 5.4 treats quasi-monomial minimizers when the minimizer is a torus twist of the reference valuation or the reference is a weight valuation.
- [Comparison] [Jihao Liu, liuxiv 2611.0003v1, Theorem 1.1, Set-up 2.10, Definition-Proposition 2.15 and Definition 2.18, pp. 4, 8, 10, 12](https://jihaoliu.org/abs/2611.0003/) — Over $\mathbb C$ with nontrivial reference, the same $mr$ normalization gives finite generation for every minimizer on the full section ring. Lemma 4.5 and the proof of Proposition 4.1 (pp. 27–33) split off a positive constant from the weight and move an auxiliary divisor. Here the subspaces $f^\ell R_{m-k\ell}$ give the strict gap on the shifted cone.
- [Blum–Liu, 1802.09658v2, Theorem 20](https://arxiv.org/abs/1802.09658v2) — The Izumi estimate on a fixed klt germ.
- [Comparison] [L. Wang, Theorems 2.11, 2.13 and 4.11, pp. 9–10, 24](https://arxiv.org/abs/2409.15718v3) — Wang characterizes special and weakly special valuations and proves specialness for the minimizer of a generalized optimal degeneration functional. Minimizing the weighted threshold with a prescribed reference valuation is a different condition.
