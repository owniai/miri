# A minimax formula for transversal bases `R-HS5BF6ZA`

<!-- navigation -->
[T-FHXHTAH9](../../theory/finite-series-and-determinant-thresholds.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**MSC 2020** · Secondary: `05D15`

**Claim** Take the same finite row blocks with entries in the function field of a smooth complex variety, with $v$ the order at a prime divisor, $v(0)=+\infty$. Assume some transversal is a basis and assign real costs $\omega_{ia}$. For a basis $I$ of rows of the stacked matrix, possibly with repeated labels, let $m_i(I)$ count the rows of label $i$, and put
$c_I=v(\det R_I)+\sum_{(i,a)\in I}\omega_{ia}$ and $T=\min_{m(I)=\mathbf{1}} c_I$.

The minimum over transversals satisfies

$$
T=\max_{\lambda\in\mathbb R^N}\min_I
        \big\{c_I+\lambda\cdot(m(I)-\mathbf{1})\big\}.
$$

Put $\beta_{ia}=\omega_{ia}+\lambda_i$ for an optimal $\lambda$. For any minimizing basis at this $\lambda$, including any optimal transversal, let $q_l$ be the dual columns and $g_l$ the corresponding pivot weights $\beta$. Then

$$
\min_{i,a}\{v(r_{ia}p)+\beta_{ia}\}
 =\min_l\{v(b_l)+g_l\},\qquad p=\sum_l b_lq_l .
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
