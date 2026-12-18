# Proof `R-PBR9MLKV`

<!-- navigation -->
[Statement](../README.md) `R-PBR9MLKV` · [Q-93N56GU9](../../../public-questions/centred-shells-at-ke-energy.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-TOZ6TBCJ](../../fano-right-shells/proofs/main.md) — Identify the critical right-shell exponent and its unique optimizer among the KE laws.
- [R-BEYNNCAQ](../../weighted-determinant-graph/proofs/main.md) — Use the higher-energy perturbation with additional linear constraints and the Hilbert volume comparison.
- [R-S4VYZ1FP](../../moving-moment-fibres/proofs/main.md) — Apply the zero-tilt centered graph bounds to probability mixtures over the shrinking moment balls.
<!-- /inputs -->

**Argument** Use the fixed Fano right shell at $e_c$: the Mabuchi inequality there, evaluated at $\nu$, gives $E(\nu)\le e_c$. The unique ambient optimizer is the minimum-energy KE law $\mu_{e_c}$.

By Andreasson–Berman–Svensson, Theorem 3.7, KE existence gives reductivity and vanishing Futaki character. The orbit of $\mu_{e_c}$ consists of KE laws, so this finite-energy law minimizes energy on its orbit and hence has zero natural moment by Proposition 3.4. For the right-shell lower bound, choose the density perturbation to be orthogonal also to every moment component. This is possible because the moment components impose only finitely many linear conditions on a nonatomic law. As in the endpoint approximation, strict convexity gives a sign of the perturbation that raises energy, and entropy and energy converge to their initial values. The perturbed laws remain centered and enter the fixed open window, even if $e_c=0$.

With $\nu$ as the background probability, apply the centered graph bounds at zero tilt to the measure $\lambda_k$ obtained by averaging the unnormalized fibre measures against the uniform probability on $B_N=\{|y|<r_N\}$. The Hilbert volume comparison costs $o(1)$ uniformly in $H_k$, sufficient for this fixed window. The open bound at the perturbed laws and closed bound at $[e_c,e_c+\epsilon]$ (a ray for infinite width) give exponent $-D_\nu(\mu_{e_c})$. Outside any weak neighborhood of $\mu_{e_c}$ the closed bound is strictly smaller by goodness and ambient uniqueness.

For large $N$ the nonregular locus has product volume zero: finitely many evaluations separate the holomorphic infinitesimal fields by effectiveness, hence so do generic tuples by a nonvanishing minor. Nondegeneracy of the symplectic form then gives surjectivity of $dM$. Thus by coarea $\mathbf 1_{\{|M|<r_N\}}\nu^{\otimes N}=|B_N|\lambda_k$. The volume factor cancels in conditioning and contributes exactly $(\dim K)\log r_N+O(1)$ to the log mass, without a lower bound on $r_N$. In dimension zero the factor is one and the ambient graph bounds suffice. Returning to $dV^{\otimes N}$ adds $\log dV(X)$ per point.

**Notes** The moment refinement uses fixed right windows.

**References**

- [Question] [Berman, Beijing J. Pure Appl. Math. 3 (2026), 217–285](https://doi.org/10.4310/BPAM.260420235225) — Section 1.4, pp. 225–226, (1.17) and Conjecture 1.8, (1.18). The right shell has fixed width; the moment constraint shrinks.
- [Andreasson–Berman–Svensson, Proposition 3.4 and Theorem 3.7, pp. 30–33](https://arxiv.org/abs/2511.16173v4) — §3.2.9, p. 29, fixes the moment normalization. Theorem 3.7(1)⇒(3) gives reductivity and vanishing Futaki character; Proposition 3.4 characterizes finite-energy orbit minima by zero moment.
