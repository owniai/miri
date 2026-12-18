# Proof `R-V32XQH3S`

<!-- navigation -->
[Statement](../README.md) `R-V32XQH3S` · [Q-Y1DXR0MB](../../../public-questions/common-fekete-arrays.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-M6T3UZLP](../../coupled-large-deviations/proofs/main.md) — Common recovery on prescribed prefixes and the lower bound for each individual energy.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Differentiable equilibrium pressure and identification of its unique minimizing measure.
<!-- /inputs -->

**Argument** Put $c_i=(L_i^n)^{1/n}$. The dimensions are asymptotic to $k^n/n!$. Multiply the individual energies by the corresponding exponent divided by $k$ to obtain the normalized classes and scale their squared weights accordingly. Replacing this factor by its limit preserves the lower bound and recovery, by uniform lower bounds and positivity of the limiting factor. Each system has a unique minimizing law for the given weight, since any minimizer must equal $dF_i(u_i)$. After division by $N$, the difference between the full and prefix sums of the weights is $o(1)$.

More explicitly, the limiting cost for each member is $(\lambda_i/c_i)(E_i(\rho)+\rho u_i)$. Its minimum is $(\lambda_i/c_i)F_i(u_i)$ by the Gram limit and differentiability. If the minimizing measures agree, take a recovery sequence for the sum of the costs at their common minimizer. Since every individual excess above its finite-level minimum is nonnegative and their sum tends to zero, each excess tends to zero. Conversely every cluster point of a mutually optimal array minimizes all these costs.

**Notes** The definition uses real multiples and the prefix convention. This does not address arbitrary real divisor classes or a growing number of systems.

**References**

- [Question + Comparison] [Hultgren, Math. Ann. 392 (2025), pp. 1347–49, (6)–(7), Conjecture 1 and Theorem 1](https://doi.org/10.1007/s00208-024-03088-0) — Necessity precedes the conjecture. Theorem 1 proves sufficiency for toric data with smooth weights or, more generally, bounded Monge–Ampère density of the envelope of their sum.
