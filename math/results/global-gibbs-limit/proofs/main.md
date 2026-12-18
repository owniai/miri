# Proof `R-9K5IEK0W`

<!-- navigation -->
[Statement](../README.md) `R-9K5IEK0W` · [Q-P25SDCQ0](../../../public-questions/gibbs-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Parts** [R-9K5IEK0W.a](main.md#part-a), [R-9K5IEK0W.b](main.md#part-b), [R-9K5IEK0W.c](main.md#part-c), [R-9K5IEK0W.d](main.md#part-d)
<!-- /inputs -->

**Argument** The first two parts specialize the finite comparison. The third takes the reciprocal limit and the last invokes the valuative criteria.

**Notes** The strict criterion needs Liu–Xu–Zhuang Theorem 1.6 as well as the valuative criterion. Blum–Jonsson Theorem B alone gives uniform stability in the boundary-free case. Eventual strictness at each level does not imply a uniform gap.

**References**

- [Question] [Xu–Zhuang, §2.3, Conjecture 15](https://arxiv.org/abs/2601.15576v2) — original question on Fano varieties.
- [Comparison] [Jihao Liu, liuxiv 2612.0046v1, Theorem 1.2, Corollary 1.3 and Proposition 8.1, pp. 1–2, 30–31](https://jihaoliu.org/abs/2612.0046/) — For $\Delta=0$ the limit in part c and both criteria in part d are stated there. The starting level in (8.1) depends on $\varepsilon$. For effective rational $\Delta$, parts a and b here give $0\le\gamma_k^{-1}-\delta_k^{-1}\le n/k$ at every nonempty Cartier level.
- [Comparison] [Zhuang, Theorem 2.5](https://arxiv.org/abs/2004.09413v3) — alternative criterion for semistability over an algebraically closed field.

## Part a

<!-- inputs -->
[Finite-level forward inequality](../README.md#part-a)

**Inputs**

- [R-IU8G4KXR.a](../../finite-level-threshold-comparison/proofs/main.md#part-a) — Use only the product-centre lower bound.
<!-- /inputs -->

**Argument** In a single system on all labels with unit weight, $a=k/\delta_k$ and $b=k/\gamma_k$. Divide $a\le b$ by $k$ and invert.

**References**

- [Comparison] [Fujita–Odaka, Theorem 2.5, p. 8](https://arxiv.org/abs/1602.01305v2) — The forward inequality holds for the complete anticanonical system of a Q-Fano variety at each Cartier level.
- [Comparison] [Andreasson–Berman–Svensson, discussion after Theorem 1.4, p. 6](https://arxiv.org/abs/2511.16173v4) — The authors note that the same argument applies to log Fano varieties.

## Part b

<!-- inputs -->
[Finite-level reverse error](../README.md#part-b)

**Inputs**

- [R-IU8G4KXR.b](../../finite-level-threshold-comparison/proofs/main.md#part-b) — Use only the derivative-row upper bound.
<!-- /inputs -->

**Argument** For the same complete system the estimate becomes $k/\gamma_k\le k/\delta_k+n$. Divide by $k$.

## Part c

<!-- inputs -->
[Equality of the limiting thresholds](../README.md#part-c)

**Inputs**

- [R-9K5IEK0W.a](main.md#part-a) — Give the lower bound for the reciprocal difference.
- [R-9K5IEK0W.b](main.md#part-b) — Supply the upper bound tending to zero.
- [R-0743C3J7](../../divisorial-basis-limit/proofs/main.md) — Pass to the stable basis threshold.
<!-- /inputs -->

**Argument** Squeeze the reciprocal difference between zero and $n/k$. The limiting basis threshold is positive and finite, so inversion preserves convergence.

## Part d

<!-- inputs -->
[The two stability criteria](../README.md#part-d)

**Inputs**

- [R-9K5IEK0W.c](main.md#part-c) — Replace the stability threshold by the global Gibbs limit.
<!-- /inputs -->

**Argument** Apply Liu–Xu–Zhuang Theorem 2.9 for semistability and uniform K-stability, then Theorem 1.6 for equivalence of K-stability with uniform K-stability. Setting $\Delta=0$ gives the original assertion.

**References**

- [Liu–Xu–Zhuang, Theorems 1.6 and 2.9](https://arxiv.org/abs/2102.09405v3) — uniform stability, K-stability and thresholds for log Fano pairs.
