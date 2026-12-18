# Proof `R-F937OM0S`

<!-- navigation -->
[Statement](../README.md) `R-F937OM0S` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-JVTH2G3M](../../lattice-rank-bound/proofs/main.md) — Use the projected rank estimate.
- [R-WML7MFS8](../../graded-space-contraction/proofs/main.md) — Inject the successive images into surviving pivots.
<!-- /inputs -->

**Argument** Let $D_i$ be the largest degree at $i$ in $U$, so $D_i\ge j_i$. Set $I_l=\{i:D_i\ge l\}$, $b_l=|I_l|$ and $p=\#\{i:D_i=j_i>0\}$. Take generic $f\in U$ and $z\in T_0$. At every $i\in I_1$, evaluating the top tensor of $f_i$ on $D_i-1$ copies of $z_i$ gives a nonzero linear form $\ell_i$, by characteristic zero and surjectivity of $T_0\to W_i$.

For $l\ge1$ map $\tau\in T_s$ to $\iota_z^{l-1}\iota_\tau f\in U$ by the contraction property. At $i\in I_l$, evaluation of its degree $D_i-l$ component on $D_i-l$ copies of $z_i$ gives $\ell_i(\tau_i)$. Together these evaluations have rank at least $b_1-c_s$ for $l=1$ by surjectivity on $W$, and at least $b_l/(nC)$ for $l\ge2$ by the lattice rank bound on $T_0\subset T_s$.

These ranks add as a lower bound on the dimension of the sum of the images, since the evaluations at step $l$ annihilate all later images. Only the $b_1-p$ pivots below top degree in $I_1$ can survive a contraction. Hence $b_1-c_s+(nC)^{-1}\sum_{l\ge2}b_l\le b_1-p$ by pivot injectivity. This gives $\sum_i j_i\le p+\sum_{l\ge2}b_l\le nC c_s$.

**Notes** The rank sum uses triangular separation by degrees. The count excludes top pivots and includes all possible shorter ones.
