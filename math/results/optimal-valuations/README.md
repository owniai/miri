# Optimal valuations and finite lists `R-N7AEA5S7`

<!-- navigation -->
[T-FHXHTAH9](../../theory/finite-series-and-determinant-thresholds.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $(X,\Delta)$ be a positive-dimensional complex klt log Fano pair with effective rational boundary. Put $M=-(K_X+\Delta)$, $A=A_{X,\Delta}$ and $d=\delta(X,\Delta)\le1$. For an ample rational divisor $L$, let $S_k^L(v)$ be the maximal mean vanishing order along $v$ over all bases of $H^0(X,kL)$, divided by $k$, and set $S_\infty^L=S_L$. For an effective rational Cartier boundary $D$, the threshold $\delta_\nu(X,\Delta+D;L)$ is the infimum of $(A(v)-v(D))/S_\nu^L(v)$ over valuations with positive denominator.

**Finite list.** There is a fixed finite set $\mathcal E$ of prime divisors over $X$, each computing $d$, such that for every sufficiently large integer $k$ with $kM$ Cartier,

$$
\delta_k(X,\Delta)=\min_{E\in\mathcal E}\frac{A(E)}{S_k^M(E)}.
$$

**Stability under perturbations.** There are uniform constants $c>0$ and $k_0$ such that whenever the numerical classes of $L$ and $D$ are sufficiently close to those of $M$ and $0$, respectively,

$$
A(v)-v(D)-\delta_\nu(X,\Delta+D;L)S_\nu^L(v)\ge c[A(v)-dS_M(v)]
$$

for every real valuation $v$ of finite log discrepancy, both for $\nu=\infty$ and for every integer $\nu=k\ge k_0$ with $kL$ Cartier. In particular, every perturbed minimizer minimizes the original threshold.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
