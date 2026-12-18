# Proof `R-HS5BF6ZA`

<!-- navigation -->
[Statement](../README.md) `R-HS5BF6ZA` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-BJ47A6LI](../../determinant-capacity/proofs/main.md) — Compare the unrestricted capacity and the transversal sum.
<!-- /inputs -->

**Argument** Restrict to a disc with parameter $z$ transverse to the divisor at a general point, so every nonzero maximal minor is $z^{v(\det R_I)}$ times a unit. Scale each row by $|z|^{\omega_{ia}}$. With $u=|z|^2<1$ and $t_i=u^{\lambda_i}$, Cauchy–Binet gives

$$
J^2\asymp u^T,\qquad
 p(t)/\prod_i t_i\asymp u^{\min_I\{c_I+\lambda\cdot(m(I)-\mathbf{1})\}},
$$

uniformly in $\lambda$ since the sum is finite and positive. The exponent on the right has a maximum by linear programming, being bounded above by $T$. Take the infimum in $t$ and compare exponents in the capacity inequalities as $z\to0$. Replacing pivot $l$ by $r_{ia}$ multiplies the determinant by $r_{ia}q_l$, so $v(r_{ia}q_l)+\beta_{ia}\ge g_l$. This gives the asserted minimum identity by expansion and equality on the pivots. The same argument works for unrestricted minimum-cost bases with no label weights.

**Notes** The finite collection of units supplies both bounds simultaneously for all prices.

**References**

- [Comparison] [Jihao Liu, liuxiv 2612.0046v1, Proposition 5.6(1), Steps 1–4 of the proof, pp. 20–23](https://jihaoliu.org/abs/2612.0046/) — For the jet coefficient lattices, (5.11)–(5.13) give the minimax equality with integral prices $w$ corresponding to $\lambda=-w$. Here capacity handles real row costs, and pivot exchange gives the dual identity for any minimizing basis at optimal prices.
