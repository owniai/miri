# Proof `R-JX5WM0SO`

<!-- navigation -->
[Statement](../README.md) `R-JX5WM0SO` · [Q-Y1DXR0MB](../../../public-questions/common-fekete-arrays.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-V32XQH3S](../../common-fekete-criterion/proofs/main.md) — The normalized Fekete criterion.
- [R-Q8D07CLI](../../finite-entropy-mean-energy/proofs/main.md) — Mean-energy convergence for each system.
- [R-M6T3UZLP](../../coupled-large-deviations/proofs/main.md) — The simultaneous product construction and positive-temperature bounds.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Identifies the geometric dual energies.
<!-- /inputs -->

**Argument** The Gram determinant criterion identifies the individual limiting energies as the duals $E_i$ of the normalized Monge–Ampère energies $\mathcal E_i$. Apply the coupled positive-temperature result with unit coefficients and multiply its cost by $\beta$ to change the speed to $N$. The finite-entropy product bound gives each independent mean, and the normalized common Fekete criterion applies to the same family. For the last assertion, duality gives $E_i(\rho)-E_i(\mu_*)\ge-(\rho-\mu_*)\phi_i$ since the defining maximum at $\mu_*$ is attained by $\phi_i$. Insert the density to obtain the claimed bound on the cost difference. In particular the minimizer is unique in this case.

**Notes** These are separate applications. The Fekete implication alone does not prove convergence of the product means. The conditional statement of Aoi–Nakamura is a comparison, not a premise.

**References**

- [Question] [Hultgren, Math. Ann. 392 (2025), pp. 1347–48, (6)–(7), Conjecture 1](https://doi.org/10.1007/s00208-024-03088-0) — volume normalization and the sufficiency question.
- [Comparison] [Aoi–Nakamura, Theorem 3.10 and Conjecture 3.16, pp. 19, 24](https://arxiv.org/abs/2611.06968v1) — The positive-temperature large deviation principle there assumes the common Fekete criterion.
- [Question] [Berman, Problem 4.10, p. 24](https://arxiv.org/abs/1609.05422v1) — The mean-energy question for volume forms, here considered for determinant Hamiltonians.
