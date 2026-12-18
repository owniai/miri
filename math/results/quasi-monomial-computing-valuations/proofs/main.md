# Proof `R-7M35YB50`

<!-- navigation -->
[Statement](../README.md) `R-7M35YB50` · [Q-A2T1SSE0](../../../public-questions/valuations-computing-jumping-numbers.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-Z8KSNS3C](../../coordinate-discrepancy-descent/proofs/main.md) — Use the uniform lower bound and one protected generator of the auxiliary ideal.
<!-- /inputs -->

**Argument** For a nontrivial real valuation $v$ of finite log discrepancy $A(v)$ with center on $X$, write $v(\mathfrak a_\bullet)=\inf_{j\ge1}v(\mathfrak a_j)/j$ and take the value of a zero ideal to be $+\infty$. Computation means attaining the supremum of $v(\mathfrak a_\bullet)/(A(v)+v(\mathfrak q))$. If the scheme has no global dimension bound, first localize at the center of the computing valuation. This preserves its discrepancy and orders, and each local competitor already occurs on $X$. The local ring has finite dimension and quasi-monomiality is local at the center.

By Jonsson–Mustaţă, Theorem 7.6, it suffices in each finite dimension to prove the strong form of their Conjecture 7.5. Thus work on affine $n$-space over an algebraically closed field $k$ of characteristic zero. The first graded ideal contains a power of the maximal ideal of a specified point. Positive asymptotic order forces the center to be this point, which we take to be the origin. In this reduction only computing valuations with residue transcendence degree zero need to be tested, so the residue field is $k$.

Let $v$ be such a valuation. Write $C=A(v)+v(\mathfrak q)$, $a=\min_i v(x_i)>0$, and choose a polynomial $H$ attaining $v(\mathfrak q)$ among generators of the auxiliary ideal. If the rational rank is less than $n$, choose $\epsilon>0$ with $\epsilon(\deg H+C/a)<1$. Apply discrepancy descent with $t_*<a/\epsilon$ and set $\rho=\epsilon t/a<1$. Then $w(x_i)\ge(1-\rho)v(x_i)$. For each nonzero polynomial $f$, discard all terms of degree greater than $\lfloor v(f)/a\rfloor$. The discarded terms have $v$-value strictly greater than $v(f)$ and $w$-value strictly greater than $(1-\rho)v(f)$. The retained polynomial has the same $v$-value as $f$, so the degree estimate gives $w(f)\ge v(f)-\epsilon t\,v(f)/a=(1-\rho)v(f)$. This applies also on the local ring since denominators invertible at the origin have value zero. Consequently

$$
w(\mathfrak a_\bullet)\ge(1-\rho)v(\mathfrak a_\bullet),\qquad A(w)+w(\mathfrak q)\le C-t+\epsilon t\deg H<(1-\rho)C.
$$

This strictly improves the computing ratio, a contradiction. Full rational rank gives the Abhyankar equality, hence quasi-monomiality by Proposition 3.7. Theorem 7.3 supplies a computing valuation at each specified generic point, yielding the last assertion.

**Notes** The zero-transcendence-degree restriction is confined to the affine reduction. The final strong statement concerns every computing valuation. Theorem 7.3 supplies the prescribed centers independently. The term $+v(\mathfrak q)$ in the denominator is why the descent must control $w(H)$: adding an effective boundary would instead subtract its order.

**References**

- [Question + Result + Comparison] [Jonsson–Mustaţă, Conjectures 7.4–7.5, Theorems 7.3 and 7.6, Proposition 3.7 and §§8–9](https://arxiv.org/abs/1011.3699v3) — Original quantifiers, reduction to affine space, prescribed centers and the Abhyankar criterion. Sections 8 and 9 treat monomial sequences and dimension two, respectively.
- [Comparison] [Jihao Liu, liuxiv 2612.0047v1, Theorem 1.2(3), p. 2](https://jihaoliu.org/abs/2612.0047/) — Every computing valuation for an ordinary finite threshold of a primary graded sequence at a complex klt germ lies on one model. In the smooth complex case Jonsson–Mustaţă, Theorem 7.8, also reduces an individual closed-center ordinary computing valuation to its own primary valuation ideals.
- [Comparison] [Jihao Liu, liuxiv 2611.0023v1, Theorem 5.4, pp. 45–46](https://jihaoliu.org/abs/2611.0023/) — Existence of a quasi-monomial computing valuation on a klt local domain of dimension at least two essentially of finite type over a convergent complex power series ring, for primary sequences between two linear bounds by maximal-ideal powers.
- [Comparison] [C. Xu, Theorem 1.1, p. 1](https://arxiv.org/abs/1907.01114v2) — For a graded sequence with finite log canonical threshold on a klt pair, this gives the existence of a quasi-monomial computing valuation, not a statement about every computing valuation.
