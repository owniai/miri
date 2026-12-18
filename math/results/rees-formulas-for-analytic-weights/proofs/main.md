# Proof `R-HWK88UY5`

<!-- navigation -->
[Statement](../README.md) `R-HWK88UY5` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** The type $\sigma(g,\varphi)$ is $\liminf_{z\to0}g(z)/\varphi(z)$. For an isolated maximal weight it equals the best coefficient in $g\le c\varphi+O(1)$.

In dimension one put $d=\operatorname{ord}_0(\mathfrak a)$. Then $\tau_\varphi=cd$ and $L(g)=\sigma(g,\varphi)=\nu_g(0)/(cd)$ by the ordinary Lelong formula. In fact $\mathcal J(kg)=(z^{\lfloor s\rfloor})$ for $s=k\nu_g(0)$. Write $kg=s\log|z|+h$ with $h$ subharmonic of zero Lelong number. Then $kg\le\lfloor s\rfloor\log|z|+O(1)$ and no lower order is integrable against $e^{-2kg}$ in squared norm. Conversely for each finite $p>1$, $e^{-2h}$ belongs to $L^p$ near zero: take the Riesz potential on a small disc of mass $b<1/p$ and apply Jensen to its normalized measure, using local integrability of $|z-w|^{-2pb}$ (mass zero is immediate). Hölder now gives integrability at order $\lfloor s\rfloor$. This proves the estimates with $A(\operatorname{ord}_0)=1$; all orders are proportional here.

Let $n\ge2$. By comparison we may replace $\varphi$ by $ch$ with $h=\log|\mathfrak a|$ using the Euclidean norm of generators. Its exponential $e^{ch}$ is Hölder, so BFJ Theorem B and Proposition 4.9 give

$$
a_i=\frac{c^{n-1}}{\tau_\varphi}\,((-D)^{n-1}\cdot E_i),\qquad L(g)=\sum_i a_iV_i(g),
$$

where $\mathfrak a\mathcal O=\mathcal O(-D)$ on the normalized blowup. The valuation normalization cancels the mass factor $\operatorname{ord}_{E_i}(\mathfrak m)$. The class $-D$ is relatively ample, so all these degrees are positive; components contracted by a resolution contribute zero by projection.

Indeed on a resolution $\pi$ the smooth form $\omega=dd^c(h\circ\pi-\log|s_D|)$ represents $-D$, using local equations of the pulled-back divisor. For a compactly supported cutoff $\chi=1$ near zero,

$$
\int\chi\,dd^cg\wedge(dd^ch)^{n-1}
=\int g\,dd^c\chi\wedge(dd^ch)^{n-1}
=\int (\chi\circ\pi)\,dd^c(g\circ\pi)\wedge\omega^{n-1}.
$$

For the first equality move one $dd^ch$ onto $\chi$ by the definition of the product, then integrate by parts in $g$ away from zero. For the second pull back there and integrate by parts upstairs. Since the measures agree off the pole after pushforward, the atom comes precisely from the divisorial part of $dd^c(g\circ\pi)$ on the exceptional fiber, with coefficients the generic Lelong numbers.

By BFJ (5.1), $J_k=\mathcal J(kg)$ satisfies $kg\le\log|J_k|+O_k(1)$, so $V(J_k)\le kV(g)$. For the opposite estimate it suffices by homogeneity to take $V=\operatorname{ord}_E$. As in (5.3), at a generic point of $E$ with equation $t=0$, $g\circ\pi\le V(g)\log|t|+O(1)$ by removing the divisorial part. The Jacobian has order $A(V)-1$, so transverse integrability forces $V(f)+A(V)>kV(g)$ for $0\ne f\in J_k$. For any finite list of divisors a general linear combination of generators of $J_k$ simultaneously realizes their ideal orders. Dividing by $k$ and passing to the limit gives the assertion about homogeneous linear inequalities.

The relative type is $\min_i V_i(g)/V_i(\varphi)$. Indeed, let the latter minimum be $b$. For $m_k=\max(0,\lfloor kbc-\max_i A(V_i)/V_i(\mathfrak a)\rfloor)$ the lower estimates give $V_i(J_k)\ge m_kV_i(\mathfrak a)$ for all $i$. Dividing the pulled-back generators by a local equation of $m_kD$ gives no divisorial pole, hence holomorphic quotients by normality. Thus $kg\le m_k h+O_k(1)$ by compactness of the fiber. Taking the liminf first in $z$, then letting $m_k/(kc)\to b$, gives $\sigma\ge b$. Testing any smaller coefficient than $\sigma$ on the divisors gives the reverse inequality.

The normalization $L(\varphi)=1$ gives $\sum_i a_iV_i(\varphi)=1$.

**References**

- [Rashkovskii, (2.1), Theorems 2–3, (2.7)–(2.9) and §§3, 5, pp. 4–5, 9, 14](https://arxiv.org/abs/0903.0849v2) — Comparison under bounded changes, normalization and relative type.
- [Boucksom–Favre–Jonsson, Theorem B, §1.2, Proposition 4.9, §§5.1–5.2, (5.1), (5.3) and Lemma 5.10, pp. 6, 8–9, 27–31](https://arxiv.org/abs/math/0702487v2) — For $n\ge2$: atomic intersection formula, generic Lelong numbers, divisorial multiplier estimates and local Bergman approximation.
