# Proof `R-2MMMJEAA`

<!-- navigation -->
[Statement](../README.md) `R-2MMMJEAA` · [Q-URBQHU5S](../../../public-questions/classification-of-flat-analytic-weights.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HWK88UY5](../../rees-formulas-for-analytic-weights/proofs/main.md) — Compare the minimum of the normalized Rees orders with their positive weighted average.
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$. Write $\tau_\varphi=(dd^c\varphi)^n(\{0\})$, $\nu(g,\varphi)=(dd^cg\wedge(dd^c\varphi)^{n-1})(\{0\})$ and $L(g)=\nu(g,\varphi)/\tau_\varphi$. The type $\sigma(g,\varphi)$ is $\liminf_{z\to0}g(z)/\varphi(z)$. For an isolated maximal weight it equals the best coefficient in $g\le c\varphi+O(1)$. Flatness means $\sigma=L$ for every psh germ.

Let $V_i$ be the primitive Rees orders. For every psh germ $g$ the Rees formulas give $\sigma(g,\varphi)=\min_i V_i(g)/V_i(\varphi)$ and $L(g)=\sum_i a_iV_i(g)$ with $a_i>0$. Thus $L$ is a weighted average of the same ratios, with weights $a_i V_i(\varphi)$ summing to one. It equals their minimum for every test precisely when there is one Rees divisor, since two distinct normalized orders differ on some holomorphic function.

**References**

- [Question + Result] [Rashkovskii, §§2–3, 5 and 7, in particular (2.8)–(2.9), (2.24), Definitions 1–2 and Proposition 2, pp. 4–5, 8–11, 14, 20](https://arxiv.org/abs/0903.0849v2) — §7, Question 6 (p. 20). Flatness and relative type for isolated maximal weights.
