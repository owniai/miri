# Proof `R-DRB95SD1`

<!-- navigation -->
[Statement](../README.md) `R-DRB95SD1` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-GZVC1KMY](../../resolution-entropy-comparison/proofs/main.md) — Joint comparison localized by almost sure proximity, iid recovery and mass scaling.
- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — Global threshold and subcritical LDP.
- [R-OHBCVKSQ](../../marked-label-localization/proofs/main.md) — Excludes support tuples outside the closed optimal incidence set on a smooth Fano.
- [R-EENHF3WK](../../uniform-gibbs-polystability/proofs/main.md) — The KE criterion for finite automorphism group.
<!-- /inputs -->

**Argument** Take suprema of nonnegative ratios in $[0,\infty]$, so $\sup\varnothing=0$, and put $1/\infty=0$. On a point $D=E=0$ for the only law, so $s=0$. Every level has one label, the determinant is nonzero and the reciprocal local threshold is zero, realizing this value. The basis threshold is infinite, so the $\delta=1$ assertion does not arise. The point is K-stable: flat projective test configurations have fibres of length one by the Hilbert polynomial, hence are finite flat of rank one and thus products, up to a character on the polarization. Any line bundle $B$ on it is very ample with one section up to scale, and the squared evaluation determinant for a basis is a fixed positive number at every level. This proves the marginal assertion there without a large-sample limit.

Now assume positive dimension. Compute $E$ and the determinant energies in a fixed root Fubini–Study metric and take the adapted probability as reference. The local thresholds are unaffected by bounded changes of weights at fixed degree, and bounded changes of $E,D$ do not affect $s$ since $E\le C(1+D)$ and the entropy cutoff tends to infinity. For $a>s(\mu)$ one has $E\le aD+C$ on a neighbourhood. Joint comparison for laws supported in a smaller closed neighbourhood gives a uniform exponential integral there at $0<t<1/a$, hence the desired pointwise bound in its interior.

For the converse bound, given $0<a<s(\mu)$, choose $\rho_j\to\mu$ with $D_j\to\infty$ and $E_j>aD_j$. Condition $\rho_j^N$ on a closed empirical ball inside the prescribed neighbourhood. Its probability $p$ tends to one uniformly in large $j$ by a finite family of tests. Conditional entropy per point is at most $(D_j+\log(2)/N)/p$, and energy at least $E_j-o_k(1)(1+D_j)/\sqrt p$. If every reciprocal local threshold in the ball were below $a'<a$, compactness would give a finite integral at $1/a'$. At fixed large degree the bounds contradict entropy duality as $j\to\infty$. Diagonalize the radii. When $s(\mu)=0$, arbitrary empirical approximations to $\mu$ at the prescribed sizes suffice by nonnegativity and the upper bound.

For the smooth assertion, suppose a tuple in the support lies outside the closed incidence locus. It then has a product neighbourhood disjoint from that locus. Each factor receives positive limiting mass, contradicting the marked threshold estimate on the recovered configurations.

For the marginal criterion use the log anticanonical root metric with its compatible adapted probability. At $t=1$ a change of squared metric by $e^{-v}$ contributes $e^{\sum_i v(x_i)}$ to the tilt up to a constant, cancelled by the change of compatible product density after normalization. The test metric and basis on $B$ are independent of this choice.

In the K-stable case we have $\delta>1$. The joint LDP and a stronger moment give the KE law and convergence of entropy per point. Indeed tilting at nearby parameters controls both tails and yields convergence of the expected energy, hence also of entropy by the log density formula. Uniqueness follows from KE uniqueness and finiteness of the group. Superadditivity gives convergence of each marginal entropy to that of the product. The upper bound follows by packing disjoint blocks and the lower by weak convergence. The entropy midpoint inequality then gives total variation convergence.

If the pair is not K-stable, the existence of infinitely many integrable levels forces $\delta=1$. Even one finite integral rules out positive-dimensional connected automorphisms. Indeed the natural measure transforms by a character, which must be trivial by finiteness. Its absolutely continuous marginal cannot be invariant under a nontrivial additive or multiplicative subgroup, by recurrence and generic orbit limits. Thus there is no KE metric and $D-E$ has no finite-entropy minimizer. Off $\{s=1\}$ the local higher moment gives the strict subcritical upper bound at one. Compactness there and a better iid competitor force empirical limits to be supported on $\{s=1\}$.

To see a fixed marginal suffices, lift normalized near maximizing tests to a resolution and take an $L^1$ limit $u$ along a subsequence realizing slope one. Normalize tests by supremum zero. Write the pole part of the adapted density as $e^{-\psi_+}$. For fixed $q>A>1$, Nadel vanishing and regularity give a nonzero section of $\mathcal I(qu+\psi_+)$ twisted by a fixed sufficiently positive bundle $B_Y$. Indeed require $B_Y-K_Y-\Delta_+-q\pi^*L-nH$ ample for a very ample $H$, where $\Delta_+$ is the polar divisor. Vanishing gives regularity and hence generation of the generically nonzero ideal twist. Multiply to descend into a fixed very ample $B$. Off its zero set the tests have uniform exponent $A$ by semicontinuity on compact subsets and Hölder with the klt pole factor. Take $B$ sufficiently positive so that $\pi^*B-B_Y$ has a nonzero section by bigness. Splitting into a neighbourhood of mass $p$ and its complement, the mass-scaling inequality in entropy comparison bounds the limiting slope by $\max(1/A,p^{1/n})$ after shrinking neighbourhoods. Indeed for the normalized inside and outside restrictions $\sigma,\tau$, test $(1-p)m_0+p\sigma$ by the same potential and estimate the outside integral by entropy duality. This bounds the energy by $C+p^{1+1/n}D(\sigma)/t+(1-p)D(\tau)/A$ for every $0<t<1$. The entropy split costs at most $\log 2$, so take $t\uparrow1$. Thus a law of slope one is carried by one such zero set.

Sampling without replacement shows that all limits of the $h^0(B)$-point marginal lie on the same evaluation determinant divisor. Its squared norm therefore has vanishing expectation, whereas the KE product expectation is positive.

**Notes** The neighbourhood is fixed before the degree limit. The conclusion with several marks uses the marked threshold estimate as a shorter argument. A different section may support each limiting empirical law. Its determinant divisor is independent of that choice. Demailly–Kollár Theorem 0.2(2) requires a strict exponent on the compact set. The larger multiplier-ideal exponent provides that margin after including the pole part of the reference measure.

**References**

- [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, §§1–2, Theorems 2.17, 4.8 and 5.1–5.2](https://arxiv.org/abs/1111.7158v3) — Finite-energy duality, continuity on bounded entropy sets for tame measures, minimizers and automorphisms.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Equivalence of K-polystability and existence of a weak Kähler–Einstein metric.
- [Demailly–Kollár, Theorem 0.2](https://arxiv.org/abs/math/9910118v3) — Semicontinuity of complex singularity exponents on compact subsets.
