# Proof `R-EENHF3WK`

<!-- navigation -->
[Statement](../README.md) `R-EENHF3WK` · [Q-SBFRU1BS](../../../public-questions/uniform-gibbs-polystability.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — Global threshold and entropy slope, including all positive parameters strictly below one under global semistability.
- [R-D1NK0QN9](../../log-fano-moment-fibres/proofs/main.md) — The fixed small-band moment bound and uniform conditioned recovery estimates in its proof.
<!-- /inputs -->

**Argument** On a point the group is trivial and all tuples are stable and semistable. There is one label and the determinant never vanishes, so all three thresholds are infinite. Also $M=0$ and $D=E=0$ for the unique law, giving $b_0=\infty$. The point is K-polystable: every flat projective test configuration has length-one fibres by its Hilbert polynomial, hence is finite flat of rank one, thus a product up to a character on the polarization.

Assume henceforth positive dimension. Work with the reductive connected group, as assumed on the threshold side and supplied by the KE criterion on the K-polystable side. Take $\phi$ to be the root Fubini–Study weight from a sufficiently divisible naturally lifted very ample multiple of $-(K_X+\Delta)$, with a maximal-compact-invariant Hermitian form. Use its compatible adapted probability and the natural moment. These are the backgrounds for both input estimates; changing continuous weights affects fixed-degree local integrability by bounded factors only. Put $w_g=g^*\phi-\phi$ and $\chi(g)=\mathcal E(w_g)$. Entropy increases under pushforward by $\rho w_g$ and energy by $\rho w_g-\chi(g)$. Indeed the adapted volume pulls back with density $e^{-w_g}$, while changing variables in the supremum defining dual energy replaces $u$ by $w_g+u\circ g$. Primitive energy changes by $\chi(g)$ since its differential is equivariant, hence $\chi$ is additive with differential the Futaki character up to normalization. The character vanishes if the global limit is at least one. Otherwise iterate an element with negative character and test the global lower bound for $D-tE$ with $t<1$ sufficiently close to one. The decrease of $D-E$ is linear and the energy grows at most linearly.

When $\chi=0$ every finite-entropy law admits a centred representative minimizing energy on its orbit. In compact polar coordinates the metric difference is a log sum of exponentials. Every unit direction has strictly positive maximal slope by effectiveness and zero average with respect to curvature volume. Along a divergent sequence take limiting compact factors and directions. The top projection is nonzero off a proper algebraic subset, null for finite entropy. Bounded weights give properness after integration. Differentiation at a minimum gives zero moment, and convexity proves the converse.

Consequently $b_0>1$ implies coercivity in entropy on centred measures. Compactness and continuity on entropy sublevels give a global minimizer of $D-E$, hence a KE metric.

Conversely, a KE metric gives reductivity and a bounded-below Mabuchi functional, so the character vanishes and the global threshold is at least one. Darvas's orbit-distance Ding bound extends from bounded normalized potentials by $d_1$ density and continuity. The orbit infimum of distance is Lipschitz because the group acts isometrically. Since $E(\mathrm{MA}(u))=I-J\le nJ\le C d_1(0,u)$ on this normalization, the Mabuchi bound implies $b_0>1$. Explicitly $D-E$ on a Monge–Ampère law equals Mabuchi up to a constant and dominates Ding by entropy duality. Thus $D-E\ge c\inf_g E(g_*\rho)-C$ and the infimum equals $E(\rho)$ at zero moment. Every finite-entropy law is of finite energy and has such a solution.

For the threshold comparison assume $\chi=0$. If the connected group is trivial the entire space is stable and semistable and $b_0=b$, so the global result suffices. Otherwise the band estimate in the moving-fibre argument shows integrability below $b_0$ on a small fixed moment band. Every semistable orbit enters it by the projective moment criterion. The density transforms by locally bounded positive factors for each fixed element, so this transfers local integrability.

For the reverse bound, consider the recovery event $|M|\le u^3$ with Gram matrix at least $cuI$. With closed inequalities this is a compact subset of the stable locus: in each unit imaginary direction the moment increases by at least $c'u$ by time one and is subsequently monotone. Indeed along a bounded group segment the induced differential distorts the length of its generating vector field by bounded factors, so the initial Gram lower bound persists up to a fixed factor. Strict positive radial derivatives force an attained norm minimum and the Gram bound excludes an infinitesimal compact stabilizer there after conjugating the tuple. More generally the uniform positive slopes give properness on the symmetric space and hence compact stabilizer, which is finite for an algebraic complex subgroup of an affine group. At a fixed degree below the stable threshold the integral there is finite. Before projecting onto fibres, test it by the conditioned iid recovery laws. Taking the entropy slope before the degree limit gives $t\le b_0$. The equivalence follows by the klt Yau–Tian–Donaldson theorem.

**Notes** This uses the full finite-energy domain and the natural lifting. The global test is separate. Mere strictness at each large degree does not supply a uniform margin. The projective moment criterion is applied in the ambient space. Darvas proves the required Ding estimate on bounded normalized potentials on p. 17. Its extension uses continuity of Ding. The ambient polarization is made integral before applying the connected-group Kempf–Ness criterion.

**References**

- [Question + Comparison] [Andreasson–Berman–Svensson, Conjecture 1.1, Theorem 1.3, Definition 2.1 and Remark 2.4](https://arxiv.org/abs/2511.16173v4) — Theorem 1.3 proves the equivalence for log Fano curves. For Fano manifolds, Remark 2.4 announces the implication from uniform Gibbs polystability with respect to a reductive subgroup to K-polystability in work of Andreasson–Berman–Boucksom–Jonsson.
- [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, §§1–2, Theorems 2.17, 4.8 and 5.1–5.2](https://arxiv.org/abs/1111.7158v3) — Finite-energy duality, continuity on bounded entropy sets for tame measures, minimizers and automorphisms.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Equivalence of K-polystability and existence of a weak Kähler–Einstein metric.
- [Georgoulas–Robbin–Salamon, Theorems 9.8 and 12.6](https://arxiv.org/abs/1311.0410v2) — Moment criterion for stability and semistability in the ambient projective space.
- [Darvas, Theorems 2.2 and 4.8, Proposition 4.10 and §5.1, pp. 16–17](https://arxiv.org/abs/1604.07127v2) — Ding coercivity modulo automorphisms and extension in the energy metric.
