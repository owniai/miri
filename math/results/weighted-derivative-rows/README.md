# Weighted derivative rows and graded coordinates `R-SSY0TIIU`

<!-- navigation -->
[T-FHXHTAH9](../../theory/finite-series-and-determinant-thresholds.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Use the derivative rows of the single-point estimate. Fix one system of dimension $N$ and its $N$ labels, writing $D_V$ for the evaluation divisor and $h_i$ for the single-point minimum. Project the spaces $T_s$ to these labels. Their codimensions do not increase and the rank bound persists.

Define for $s\ge0$

$$
h(s)=\min_{w_1,\ldots,w_N}
  \left(v\det(L_{i,w_i})_{i=1}^N+s\sum_i |w_i|\right).
$$

The empty words give $v(D_V)$. For each integer intercept between $0$ and $v(D_V)$ that occurs, keep only the least slope. Thus $h$ is a concave polygonal function, eventually constant at $v(D_V)$.

Then $h(0)\le\sum_i h_i/N$. At irrational $s>0$ the weighted pivot identity holds for every word, and the reduction of columns at each level takes values in symmetric tensors as described below.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
