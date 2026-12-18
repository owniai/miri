# Proof `R-0XYW582S`

<!-- navigation -->
[Statement](../README.md) `R-0XYW582S` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WKMISS1Z](../../entropy-normalized-convex-sets/proofs/main.md) — Read the entropy budget from the zero-mass face.
- [R-YO63WHT5](../../divisorial-support-formula/proofs/main.md) — Compute the support value.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Verify the comparison hypotheses for the ambient model.
<!-- /inputs -->

**Argument** Use the ambient comparison with one system, $N_1=N$ and $\nu=m$. Since $E\ge0$, the scalar entropy face has support zero in direction $-1$. Its support in direction $1$ is $\sup_F S_L(F)/A(F)=1/\delta(L)$ by the divisorial calculation with zero boundary. The face is therefore exactly $[0,1/\delta(L)]$.

At bounded entropy per point the forward estimate and linear energy bound give bounded first absolute moments, hence tight joint laws. Every subsequential joint limit in the attainable-region theorem has first marginal $\Pi$, so is the graph law of $\Pi$. Thus the possible mean limits are obtained by multiplying the face by $d-D_\Pi$ and translating by $E_\Pi$. The converse gives every point, including the endpoints. The abscissa formula in direction $1$ gives the threshold assertion.

**Notes** The scalar interval uses both the upper bound and the realization direction. The realization is at fixed limiting entropy per point. It does not give an estimate uniform in varying entropy.
