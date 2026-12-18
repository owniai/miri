# Proof `R-FIWMCX1V`

<!-- navigation -->
[Statement](../README.md) `R-FIWMCX1V` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-BEYNNCAQ](../../weighted-determinant-graph/proofs/main.md) — Use the compact graph bound, energy range, continuity and perturbations, independent recovery and the uniform lower bound for the actual determinant energy.
- [R-VBLC4HZM](../../conditional-shell-marginals/proofs/main.md) — Convert the shell mass and conditional empirical rate into total variation convergence of the fixed marginals.
<!-- /inputs -->

**Argument** For shrinking intervals enclose them in fixed closed neighborhoods of $e$ and use compact graph sublevels for the upper bound.

For the local lower bound, fix a Kähler metric on the smooth projective resolution. All volumes, divergences and Laplacians in this step refer to this metric. Write $\sigma_N$ for the empirical law. At any finite-entropy $\rho$ of energy $e>0$, fix a weak neighborhood $U$ and $\eta>0$. Use the equilibrium mixture and the centered density perturbation of the energy graph argument to move strictly below and above $e$. Approximate both by smooth probability densities $f_\pm$ compactly supported in the connected complement of the exceptional and singular sets of the reference, preserving the strict inequalities. Truncate the densities and their supports, then smooth on compact subsets where the reference is smooth positive and renormalize. This gives convergence in total variation and entropy, hence in energy by continuity on entropy sublevels.

To connect the two densities, solve $\operatorname{div}W=f_- - f_+$ with compact support in the same complement. Use a partition of unity in a finite connected chain of coordinate boxes. Transfer the integrals by unit-mass bumps in the overlaps, then integrate the zero-mass pieces successively in the coordinate directions. Mix both densities with the same arbitrarily small proportion of a smooth probability density supported there and positive on a neighborhood of $\operatorname{supp}W$, scaling $W$ accordingly. For $f_s=(1-s)f_-+sf_+$ the velocity $W/f_s$, extended by zero off $\operatorname{supp}W$, solves the continuity equation. The product velocity $V_s$ has norm $O(\sqrt N)$.

Choose these approximations before taking $k\to\infty$, so the endpoint entropies differ from $D_\nu(\rho)$ by less than $\eta/4$ and both laws are as close to $\rho$ in total variation as needed. Their log densities relative to $\nu$ have a common smooth upper bound $g$ with expectation at most $D_\nu(\rho)+\eta$ throughout the segment. Indeed smooth $\log(\lambda+\max(r_-,r_+))$ uniformly from above for $r_\pm$ the endpoint densities relative to $\nu$ extended by zero. Before smoothing, the excess expectation at either endpoint over its entropy is at most $\lambda+\int |r_+-r_-|\,d\nu$ by $\log x\le x-1$. Take this below $\eta/2$ and use linearity.

Take a smooth step $L$ increasing from zero to one across $I_k$ with derivative $O(1/|I_k|)$. With $P_s=f_s^{\otimes N}$ and $B'=L-1$, $B=0$ above the interval, integration by parts gives

$$
\int L'(H_k)|\nabla H_k|^2 P_s
=\int B(H_k)\Delta P_s-\int (L(H_k)-1)\Delta H_k\,P_s\le CN.
$$

Indeed $B(H_k)$ is uniformly bounded by the lower bound on $H_k$ and vanishes near determinant zeros. Off them $\Delta H_k=O(1)$ by curvature, and $\|\Delta P_s\|_1\le N\|\Delta f_s\|_1$.

Take a smooth empirical cutoff $0\le\chi\le1$ supported where $\sigma_N\in U$ and $\sigma_N g<D_\nu(\rho)+2\eta$. Use finitely many smooth tests defining a smaller neighborhood and the test $g$, with a strict margin for the whole segment where $\chi=1$. Then $|\nabla\chi|=O(N^{-1/2})$ and $P_s(\chi\ne1)$ is exponentially small uniformly by Hoeffding. Since the endpoint energies strictly straddle $e$, independent recovery gives $[\int\chi L(H_k) P_s]_{s=0}^1\to1$, regardless of whether $e\in I_k$. By the continuity equation the increment is $\int_0^1\int\nabla(\chi L(H_k))\cdot V_s P_s\,ds$. The term differentiating $\chi$ is exponentially small; Cauchy–Schwarz with weight $L'(H_k)$ bounds the other by
$CN(\int_0^1 P_s(\chi>0,H_k\in I_k)ds/|I_k|)^{1/2}$.
Since $dP_s/d\nu^N\le e^{N\sigma_N g}$, this yields $\nu^N\{H_k\in I_k,\sigma_N\in U\}\ge c|I_k|N^{-2}e^{-N(D_\nu(\rho)+2\eta)}$. The width thus costs $o(N)$ on the logarithmic scale. This proves the local lower bound at every admissible law. The finite-entropy energy range includes $e$, and passage to $dV^{\otimes N}$ adds $\log dV(X)$ per point. Compact graph sublevels ensure attainment and goodness. Normalizing by the total shell mass gives the stated rate. The volume formula and the conditional large deviation principle now give the total variation assertion by the conditional marginal argument.

**Notes** The shell principle uses the actual determinant energy inside each shrinking window. A deterministic Gram error can exceed the width. The shrinking-energy theorem requires a positive limiting energy. Beyond the uniqueness range, convergence of the mixing law itself is not asserted.
