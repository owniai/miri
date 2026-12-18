# Proof `R-QFO596LY`

<!-- navigation -->
[Statement](../README.md) `R-QFO596LY` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Converts the pressure limit and differentiability into recovery for the dual energy.
<!-- /inputs -->

**Argument** The evaluations span the dual. Local logarithmic integrability and Poincaré–Lelong give the slice bound in every coordinate. The heat representative agrees off the zero set by local smoothness. At a zero, apply the heat kernel to $\min(H_N,R)$, which is continuous, and then let $R$ tend to infinity to obtain $+\infty$.

For the full space, $-(kN)^{-1}\log\det G_{k,u}\to\mathcal E(P_\theta u)$ by Berman–Boucksom, Theorem A(ii). The Bernstein–Markov bound follows by submean on $1/k$-balls for continuous $u$, and the reference envelope is zero. Compression changes the normalized log determinant by at most $2\|u\|_\infty$ times the missing proportion by interlacing. Integration of the weighted squared determinant gives $N!\det G_{k,u}$, giving the differentiable pressure criterion at $\beta_N=k$. Now $dF(u)=\operatorname{MA}(P_\theta u)$ by Berman–Boucksom, Theorem B. It remains to identify the dual with $\mathcal E^*$.

Indeed $P_\theta u\le u$ gives one inequality in the dual formula. For continuous $u_j\downarrow v\in\mathcal E^1$, the envelopes lie between $v$ and $u_j$, so decreasing continuity of energy and monotone convergence of the pairings give the reverse inequality. The product recovery criterion now applies.

For the last assertion, changing the volume by a density bounded above and below multiplies each Hilbert form, before and after weighting, by bounded factors in the order of positive forms. Its log determinant changes by $O(N)$. Thus the normalized Gram and determinant energies change uniformly by $O(k^{-1})$, with the same infinite values on the zero locus. The classes of bounded sampling densities for these two volumes coincide.

**Notes** The reference envelope is zero. Match the factor two between log norms and log squared norms. Stirling gives $\log(N!)/(kN)\to0$.

**References**

- [Berman–Boucksom, Theorems A(ii) and B, arXiv:0803.1950v3](https://arxiv.org/abs/0803.1950v3) — relative volumes for Bernstein–Markov measures and derivatives of equilibrium energy.
