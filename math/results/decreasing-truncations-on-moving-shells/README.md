# Decreasing truncations and estimates on moving shells `R-RUT3CM4O`

<!-- navigation -->
[T-445XMJ68](../../theory/local-monge-ampere-and-multiplicities.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** In the unit polydisc let $q_j$ be the nonpositive isolated logarithmic models of mass one, maximal off zero, with the following step estimates. Write $m_j=2^j$ in dimension $n\ge2$ or $m_j=\prod_{i=1}^j(i+3)$ in the plane. In the maximum for $\exp(m_{j+1}q_j)$ the changed branch $|P|$ becomes $|P/2+\delta|$ for $\exp(m_{j+1}q_{j+1})$, with $|\delta|\le e^{-3m_{j+1}T_j}/4$; other branches are unchanged or halved.

Write $b_j=\max a_i^{-1}\log|\zeta_i|$ in the moving coordinates, $\prod a_i=1$, and $\eta_j=1/(j+10)$. Let $C_j$ bound the local difference between $b_j$ and the model used for comparison in these coordinates: $q_j$ in the doubling iteration, a separate isolated model $w_j$ in the plane iteration with factors $i+3$. Once stage $j$ is fixed choose $T_j>2T_{j-1}+10$ so large that $\eta_j T_j\min a_i\ge j$, $C_j+2\le\eta_jT_j/4$, and the sublevels of all current models at depth $\eta_jT_j$ lie in the coordinate chart within radius $1/j$. The perturbation is chosen only after fixing $T_j$.

Then $\max(q_j,-3T_j)$ decreases to an isolated maximal weight $u$ of mass one, locally uniformly off zero, with continuous exponential vanishing at zero. Outside the current truncation the later errors are bounded by the tail of $\sum_j(\log4)/m_{j+1}$, which is below two and tends to zero.

For a nonpositive psh germ $g$, let $F_j(t)$ be the angular average of $-g$ on $|\zeta_i|=e^{-a_i t}$. On the smaller polydisc $b_j<-(1+\eta_j)T_j$ one has

$$
-g\ge\left(\frac{1-r}{1+r}\right)^n F_j(T_j),\qquad r=\exp(-\eta_j T_j\min a_i)\to0.
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
