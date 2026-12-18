# Proof `R-GIAW0UKP`

<!-- navigation -->
[Statement](../README.md) `R-GIAW0UKP` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HWK88UY5](../../rees-formulas-for-analytic-weights/proofs/main.md) — Pass the divisorial inequality from logarithms of single functions to all psh tests.
<!-- /inputs -->

**Argument** The inequality on functions also holds for units. By simultaneous approximation of the finitely many orders by multiplier ideals it gives $L(g)\le MW(g)$ for every psh germ. Thus each test with $L(g)\ge1$ has $W(g)\ge1/M$. The same lower bound holds for a finite local maximum of tests, since ordinary Lelong numbers take the minimum at a common generic point upstairs. It therefore holds for each competitor.

The class of competitors is closed under finite maxima and contains a large multiple of $\log(\|z\|_\infty/R)$ for $R>\sup_\Omega\|z\|_\infty$, by the coordinate tests. Thus an increasing Choquet sequence converges in $L^1_{\mathrm{loc}}$ to $D_L$ and the bound passes by upper semicontinuity of generic Lelong numbers (ordinary Lelong numbers in dimension one).

The supremum of $L(f)/W(f)$ is positive and finite. Indeed $W(f)\ge W(\mathfrak m)\operatorname{ord}_0(f)$, while $V_i(f)\le A(V_i)\operatorname{ord}_0(f)$. For the latter, at the generic point of the divisor the lifted coordinate derivatives have poles of order at most $A(V_i)-1$ by the inverse Jacobian formula. Each differentiation lowers order by at most $A(V_i)$, and some derivative of order $\operatorname{ord}_0(f)$ is a unit.

For the full functional put $\psi=D_L$. Rashkovskii’s extremal inequality gives $g\le L(g)\psi+O(1)$. Applied to $\log|f|$ this gives $W(f)\ge L(f)W(\psi)$, the opposite bound to the one obtained by using the supremum of $L(f)/W(f)$ for $M$.

**References**

- [Rashkovskii, Theorem 1, Definition 1 and Proposition 2(iv), pp. 5, 9–11](https://arxiv.org/abs/0903.0849v2) — Ordinary semicontinuity, finite-maximum envelope and the extremal inequality for the full functional.
- [Boucksom–Favre–Jonsson, §5.2 and Corollary 5.7, pp. 29–30](https://arxiv.org/abs/math/0702487v2) — For $n\ge2$, (5.2) gives upper semicontinuity since the transform is the negative normalized order.
