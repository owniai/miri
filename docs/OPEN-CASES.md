# Open cases

[Home](../README.md) · [Results](../RESULTS.md) · [Reading guide](READING-GUIDE.md) · [简体中文](OPEN-CASES.zh-CN.md)

## Public questions

- [**Closed cells · Liu–Xu, Conjecture 1.8(2′)**](../math/public-questions/closed-cells-of-kollar-valuations.md) `Q-C70KXLDA` · Conditional

  **Question** If a closed cell in the dual complex of a log resolution consists entirely of Kollár valuations, does it admit a finite triangulation in which each simplex is realized on a Kollár model?

  **Answer and scope** Consider a klt germ with effective rational boundary and a rational complement with an isolated lc centre. The strong subdivision statement holds through ambient dimension three, on segments, under the invariant-field criterion, and with suitable independent symmetries on the adjoint triples. In general it is equivalent to individual finite generation on successive links of strictly decreasing dimension. In dimension $n$ the full conclusion follows if all maximal tropical valuations for the fractional triples in [R-P3TZHY58](../math/results/maximal-tropical-valuations/README.md) have finitely generated initial algebras in dimension $n-1$. This hypothesis is not established here in general.

  - [Subdivision by adjunction and invariant-field rank](../math/results/subdivision-by-adjunction/proofs/main.md) `R-GPQ7OA2Q` — Finite generation is automatic at rational link points but remains to be established in general at irrational directions. For a two-dimensional cell only the first links are needed.

- [**Tropical valuations · Liu, Conjecture 6.3**](../math/public-questions/tropical-valuations.md) `Q-42QKLEPV` · Partial

  **Question** Does every tropical valuation that is maximal for the pointwise order on the affine coordinate ring have a finitely generated associated graded algebra?

  **Answer and scope** The conjecture holds for surfaces, for effective torus actions of complexity at most two, and for varieties of dimension $n$ with reduced boundary $D$ and unit rank at least $n-1$. In a closed, bounded rational polyhedral family in lc monomial charts, if every rational member is maximal, so is every member with finitely generated associated graded algebra.

  - [Maximal tropical valuations and torus quotients](../math/results/maximal-tropical-valuations/proofs/main.md) `R-P3TZHY58` — The unresolved case concerns maximal irrational rays with an initially nonnegative direction, too few stationary initials and no uniform comparison. Pointwise initial affinity alone does not give uniform domination.

- [**Gushel–Mukai Fano varieties · Xu–Zhuang, Problem 11**](../math/public-questions/gushel-mukai-fano-varieties.md) `Q-3H5Q4TPV` · Partial

  **Question** Are all smooth Gushel–Mukai Fano varieties K-stable?

  **Answer and scope** The arguments here give local threshold bounds for ordinary fourfolds. For a fourfold containing no plane, they prove K-stability when the distinguished quadric is smooth or, under two further conditions, a rank-three cone. Special fivefolds branched along these fourfolds are also K-stable. A separate sufficient condition is that the anticanonical stability threshold $\delta$ of the branch be at least $15/14$ for a special fivefold or greater than one for a sixfold.

  - [Ordinary Gushel–Mukai fourfolds](../math/results/ordinary-gushel-mukai-fourfolds/proofs/main.md) `R-B1MF01HU` — The global criterion excludes planes and two exceptional cone configurations.
  - [Branch criteria for special Gushel–Mukai fivefolds and sixfolds](../math/results/special-gushel-mukai-varieties/proofs/main.md) `R-N1THKI5I` — These are sufficient conditions on the branch. The proof does not establish the required branch bounds for all smooth covers.

- [**Reductivity at a single level · ABS, Remark 2.4**](../math/public-questions/single-level-reductivity.md) `Q-UH3LBRK6` · Conditional

  **Question** Does Gibbs polystability at a single level force the connected automorphism group of a log Fano manifold to be reductive?

  **Answer and scope** The single-level implication holds under the kernel, stabilizer, complexity, open-orbit or divisibility tests. In any counterexample the linear system would be small and the derived group of the connected kernel of the projective action would have a simple factor failing the kernel test. The full implication would follow if every ample line bundle on a smooth projective variety of Fano type had a nonzero section: with $h=1$, any counterexample would yield an ample line bundle without nonzero sections on an auxiliary variety of Fano type. The nonvanishing hypothesis is not proved here.

  - [Single-level reductivity and balanced configurations](../math/results/single-level-reductivity/proofs/main.md) `R-PRSX95MW` — Any counterexample requires a small linear system. The derived group of the connected kernel must have a simple factor failing the kernel test. On an auxiliary variety of Fano type, a prescribed power of an ample line bundle must have no nonzero section.

- [**Convergence of flat area currents · Sauvaget, Conjecture 1.2**](../math/public-questions/sauvaget-current-comparison.md) `Q-MGDWMQ69` · Partial

  **Question** For $t_i\ge0$ in turns, $\sum_i t_i<2g-2+n$, and $0\le d\le 3g-3+n$, does the limsup in Definition 1.1 give the current of $\frac{1}{d!}(\omega_t/(4\pi^2))^d$ against every smooth complementary test on the stable compactification?

  **Answer and scope** Yes for positive angles, including integral turns, and for unmarked curves. At a cusp the original area is infinite on a dense open set of the full bundle. The continuous extension in the angles agrees with the large-order limit obtained by removing the cuts at equal logarithmic depth at each order. A uniform lower curvature bound suffices for weak convergence with varying cutoffs. With no prescribed curvature budget, the positive monotone class gives cutoff independence exactly when the $(D-d,D-d)$ component of the test is $dd^c$-closed.

  - [Flat area curvature converges to Weil–Petersson powers](../math/results/flat-area-comparison/proofs/main.md) `R-VHGAOMWN` — The uncut comparison requires finite area. At cusps, controlled cuts give strong convergence. For the larger class with the stated growth and one-sided curvature bounds, the sharp conditions concern weak convergence on smooth tests. At fixed order, equal logarithmic depths give a unique limit, whereas unequal depth ratios can change the boundary current. The volume is signed in the complex orientation.

- [**Strict concavity · Berman, after Corollary 1.5**](../math/public-questions/strict-entropy-concavity.md) `Q-CNQWSUGO` · Partial

  **Question** Does every KE Fano with discrete automorphisms fail strict entropy concavity under the stated background convention?

  **Answer and scope** A smooth Fano is K-polystable if and only if some admissible smooth positive compatible background on it has specific entropy failing strict concavity. For finite automorphism group in the KE case, there are backgrounds arbitrarily close to KE with failure of ordinary concavity. For a prescribed background the optimizer criterion and product tests give partial answers.

  - [Entropy concavity, K-polystability and the choice of background](../math/results/entropy-concavity-and-backgrounds/proofs/main.md) `R-ZXWOD1SB` — Existence of a suitable background does not settle the converse for a prescribed background.

## Theory

- [**Valuations and filtrations**](../math/theory/valuations-and-filtrations.md) `T-25G0W81X`
  - [Rees derivations, simultaneous comparison and accumulation of valuation walls](../math/results/rees-derivations-and-valuation-walls/proofs/main.md) `R-SSR0OK7W` — The branch estimate allows sublinear loss. Assuming the cited statements of liuxiv 2612.0048v1, $n-2$ algebraically independent stationary initials do not suffice in general for $n\ge3$. The Notes deduce failure at every positive time on a straight segment in one normalized lc monomial chart, starting at full rational rank with nonnegative initial slopes. The Rees test requires finitely many usable denominators.

- [**Stable graphs and angle walls**](../math/theory/stable-graph-volumes.md) `T-HH6IWLFU`
  - [Stable graph classes and wall crossing in every genus](../math/results/stable-graph-classes/proofs/main.md) `R-RCRJEBTC` — The closed-simplex estimate is algebraic and requires admissible orders; unmodified ceilings can fail near zero area. The volume comparison is on the purely imaginary length axis at positive area, with complex orientation. Positive mass requires rescaling and an absolute value. At cusps we use intersections or cut weights at full rank, not infinite area. Sauvaget (7) is stated only on the smaller domain; elsewhere we implement the same Segre limit.

- [**Weil–Petersson currents on cone surfaces**](../math/theory/cone-surface-currents.md) `T-KZVZAFY2`
  - [Flat area curvature converges to Weil–Petersson powers](../math/results/flat-area-comparison/proofs/main.md) `R-VHGAOMWN` — The uncut comparison requires finite area. At cusps, controlled cuts give strong convergence. For the larger class with the stated growth and one-sided curvature bounds, the sharp conditions concern weak convergence on smooth tests. At fixed order, equal logarithmic depths give a unique limit, whereas unequal depth ratios can change the boundary current. The volume is signed in the complex orientation.

- [**Determinant energies and probability limits**](../math/theory/determinant-energies-and-probability-limits.md) `T-UN2F9END`
  - [Critical windows, escape and scalar pressure tests](../math/results/critical-pressure-windows/proofs/main.md) `R-NAVOD6CC` — The countable pressure criterion for a normalized large deviation principle needs no symmetry. When every escape point minimizes the relaxed cost, one pressure suffices to test the unnormalized formula. Finiteness alone does not bound the contribution of high-entropy concentration.
  - [Critical determinant laws on curves, klt pairs with symmetry and toric varieties](../math/results/critical-determinant-laws/proofs/main.md) `R-85JOMVK3` — The orbit criterion for critical determinant laws requires coercivity modulo a reductive group. It covers toric klt pairs with invariant boundary and ample rational polarization, but coercivity can fail on a product of two positive-genus curves. There entropy can escape without an automorphism rescaling the concentration.
