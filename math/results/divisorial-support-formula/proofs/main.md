# Proof `R-YO63WHT5`

<!-- navigation -->
[Statement](../README.md) `R-YO63WHT5` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Convergence of the unrestricted faces and the support formula for reciprocal integrability.
- [R-0743C3J7](../../divisorial-basis-limit/proofs/main.md) — Pointwise basis limits and the uniform upper comparison required for the supremum.
- [R-IU8G4KXR.b](../../finite-level-threshold-comparison/proofs/main.md#part-b) — The upper inequality for weighted determinant orders, with bounded additive error before division by degree.
<!-- /inputs -->

**Argument** The klt inequalities on one log resolution remain strict for a small increase of all boundary coefficients. Thus the density lies in some $L^{1+p}$ and has a positive lower bound. On a simultaneous log resolution of the determinant divisors and the product boundary $\Delta^{[N]}=\sum_j\mathrm{pr}_j^*\Delta$, the local power integral converges exactly when $a\sum_i c_i\operatorname{ord}_P D_i^{\det}<kA_{X^N,\Delta^{[N]}}(P)$ for each resolution divisor. The same inequalities are necessary on every higher model. Add signed orders before applying the test. The reciprocal threshold identifies each finite support function, hence the claimed convex hull.

On a smooth model of $F$ use ordinary order along the smooth generic locus of $F^N$, of log discrepancy $NA(F)$. The leading terms of a filtration-adapted basis on the normal line are independent in each degree by the filtration quotient and across degrees by homogeneity. Evaluations of these functions span the dual, so the leading determinant is generically nonzero. The resulting vector has entries $N_i S_{k,i}(F)/(N A(F))$. Passing to the limit gives $v_F\in\mathcal K$. Conversely, for nonnegative coefficients the upper finite-degree comparison gives support at most $\sup_F\sum_i c_i S_{k,i}(F)/A(F)+n\sum_i c_i/k$. The uniform one-sided basis limit proves equality in the limit. Separation gives $\mathcal K-\mathbb R_+^q=\overline{\operatorname{conv}}\{v_F\}-\mathbb R_+^q$.

**Notes** The comparison only identifies the downward closure from nonnegative tests. Identical systems have support zero in direction $(1,-1)$ despite positive individual supports.

**References**

- [Method] [Fujita–Odaka, proof of Theorem 2.5, p. 8](https://arxiv.org/abs/1602.01305v2) — The product centre $F^N$ gives their upper bound for one anticanonical system. Here the same centre tests all systems.
