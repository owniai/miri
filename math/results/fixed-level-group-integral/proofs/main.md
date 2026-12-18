# Proof `R-FASHHQF8`

<!-- navigation -->
[Statement](../README.md) `R-FASHHQF8` · [Q-SUI3OJPY](../../../public-questions/gibbs-integrability-and-ke-metrics.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZRZ7JMWE](../../double-cover-characters/proofs/main.md) — Supply the deformation, parameter injection and negative character asymptotics.
- [R-6GEZ2NN3](../../gorenstein-determinant-localization/proofs/main.md) — Transfer integrability of the weighted Haar integral to the whole product.
<!-- /inputs -->

**Argument** Pass to the finite central cover $\mathbb C^*\times\mathrm{SL}_2$ of the connected central group. Let $e^a$ be the larger singular value of its second factor. Write $g=(s,h)$. The three independent coefficients of the chosen parameter define an injective linear map from the dual binary quadratics into $H^0(F,2H)^8$. Its smallest singular value is positive. The largest singular value on binary quadratics is $e^{2a}$, so $\|g u\|\ge c|s|^2e^{2a}$ for the parameter $u$. The weight-two projection from the slice bounds this norm on the prescribed group domain. There $|s|\le C_R e^{-a}$. Since the semisimple group has no character, the radial weight is $|s|^{m_k}$ for $m_k=-2w_k/k\to+\infty$. Integrate first against $d^2s/|s|^2$. The residual integral is bounded by a fixed multiple of $C_R^{m_k}\int_0^\infty e^{(4-m_k)a}\,da/m_k$ by the polar Jacobian $\sinh^2(2a)$. This is finite once $m_k>4$. The fixed-degree group criterion now applies.

**Notes** The constant may grow with the degree. This establishes finiteness only. Controlling the scalar direction in isolation would miss the Haar factor.
