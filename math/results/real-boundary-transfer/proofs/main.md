# Proof `R-I570DK26`

<!-- navigation -->
[Statement](../README.md) `R-I570DK26` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-7M35YB50](../../quasi-monomial-computing-valuations/proofs/main.md) — Apply the strong form of the conjecture on the resolved regular local ring.
<!-- /inputs -->

**Argument** Resolve and principalize the finitely many ideals, writing $\mathfrak q_i\mathcal O_Y=\mathcal O_Y(-D_i)$. At $y=c_Y(v)$ put $B=K_Y-\pi^*(K_X+\Delta)+\sum_i a_iD_i$ and $Q=\lceil B_+\rceil$ for the positive part $B_+$. Any valuation $W$ centered on $\operatorname{Spec}\mathcal O_{Y,y}$ dominating $v$ on that ring has center its closed point, since every nonzero element of the maximal ideal has positive $v$-value. Thus it pushes down to the specified center. The transformation rule gives $A_Y(W)+W(B)\ge A_Y(v)+v(B)$, also automatic at infinite discrepancy. Since $Q-B$ is effective and each component has a local equation, $W(Q-B)\ge v(Q-B)$. Adding gives the domination criterion of Jonsson–Mustaţă, Theorem 7.8, for $\mathcal O_Y(-Q)$ on this regular local scheme. Indeed domination of functions implies domination of ideals by taking minima, and conversely one can test principal ideals. Hence $v$ computes the corresponding jumping number of its valuation ideals. The strong quasi-monomiality theorem applies. Quasi-monomiality is preserved on passing back to $X$ by the Abhyankar equality for the same function field.

**Notes** The upper rounding precedes the choice of the auxiliary ideal. The claim does not assert existence or allow restricting the comparison to equivariant competitors.

**References**

- [Jonsson–Mustaţă, 1011.3699v3, Theorem 7.8 and Remark 5.6](https://arxiv.org/abs/1011.3699v3) — Domination criterion and discrepancy transformation.
