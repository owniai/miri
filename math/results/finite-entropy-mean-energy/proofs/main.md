# Proof `R-Q8D07CLI`

<!-- navigation -->
[Statement](../README.md) `R-Q8D07CLI` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Bounded-density convergence and the lower bound for empirical limits.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Identifies the limit and the slice potentials for holomorphic determinants.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Provides uniform integrability against finite-entropy densities.
<!-- /inputs -->

**Argument** Choose $c>0$ for the uniform exponential bound with exponent $2c$. For $\mu=fm$ the inequality $cf|u|\le(f\log f)_++e^{c|u|}$ gives uniform integrability of $f|u|$ on $\mathcal U_\theta$, since the exponential has bounded $L^2$ norm. Pairing with $\mu$ is continuous there and normalized bounded truncations of $f$ approximate $\mu$ in $d_\theta$. The assertion on $E$ follows by taking suprema, since normalized potential energies are nonpositive.

The negative of each one-variable slice of $H_N$ is $\theta$-psh up to a constant for almost every choice of the other coordinates. Replace one factor at a time, starting with $m^N$ to check finiteness of all mixed integrals. At each step the difference of slice means is bounded by the corresponding $d_\theta$, since the constant cancels. This is legitimate by the lower bound for $H_N$ and absolute continuity of the other factors. Replacing all $N$ factors and dividing by $N$ proves the assertion on $M_N$. By truncation, convergence of means in the product recovery criterion extends to $\mu$. The strong law, the $\Gamma$ lower bound and the uniform lower bound give convergence to zero of the expected negative part of $h_N-E(\mu)$, hence also of its positive part.

**Notes** Absolute continuity ensures that almost all slices are nonzero. The argument never divides by the sampling density.

**References**

- [Comparison] [Berman, Lemma 4.11, p. 24](https://arxiv.org/abs/1609.05422v1) — For smooth volumes the lemma identifies the mean energy under negative-temperature integrability and the partition function hypothesis (4.6).
- [Comparison] [Berman, Theorem 3.2, (3.4), pp. 19–20](https://arxiv.org/abs/2112.04791v2) — For a complete polarized system and a smooth volume form, Berman obtains the product mean energy limit under a uniform zero-free hypothesis near zero in one complex variable.
