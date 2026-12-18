# Proof `R-3QVJUUWC`

<!-- navigation -->
[Statement](../README.md) `R-3QVJUUWC` · [Q-97LT337G](../../../public-questions/thresholds-at-rational-levels.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-RSA1B2TN](../../conditional-marginal-recovery/proofs/main.md) — Smooth joint entropy comparison with change to adapted log volume.
- [R-48ICC0CB](../../frozen-coordinate-energy-bound/proofs/main.md) — All-free lower bound with the explicit inverse-degree error.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Exponential moments used to control the energy change under centring.
<!-- /inputs -->

**Argument** Kawamata–Viehweg vanishing for the structure sheaf gives finite generation of the Picard group by the exponential sequence. Vanishing and Riemann–Roch give a section of every torsion bundle, necessarily nowhere zero. Write $L=cP$ with $P$ primitive ample. All levels are $\ell/c$ with positive integral $\ell$. The determinant and dual energies scale by $c$, and the connected group preserves the line bundle class. Define the loci using a divisible natural lift.

The derivative of relative entropy of the transported natural log volume at the identity is zero, hence that volume has zero moment. Its moment covariance is positive definite. Mixing a small proportion of bounded linear perturbations of its density corrects a small moment with cost $O(|M|(1+D))$ in energy by duality. Joint comparison and entropy duality then give integrability on a fixed small moment band at exponent $1/a$ for $a>s_G$ and large degree. Semistable orbits enter the band by norm minimization, giving the reciprocal upper bound.

For the reverse bound partition by cells of moment diameter $1/N$. On $N-j$ labels choose counts with means $(N-j)\sigma(C)$ under the sum and mean-moment constraints. Decompose into vertices between componentwise floors and ceilings. At most $\dim G+1$ entries per vertex are fractional. Round them preserving expectations and the integer total by convex decomposition in the unit cube intersected with the integral sum hyperplane, whose vertices are integral. Sample conditionally within cells and permute uniformly. The moment sum is bounded independently of $N$, the mean marginal is $\sigma$ and entropy per point is at most $D(\sigma)+C_N$. Indeed cell oscillations contribute at most one to the moment sum and rounding costs at most a bounded number of diameters of the full image.

Relative to the iid target, the sampling density has a bound that depends on the positive cell masses. To obtain an entropy bound independent of these masses, first record the cell indices and compute entropy against the reference. The expected negative log cell reference probabilities plus expected conditional entropies equals the target entropy plus its discrete cell entropy per point, bounded by the log cell count.

Add a fixed large number $j$ of anchors in a compact neighbourhood with injective infinitesimal evaluation, small mean moment and uniformly positive mean orbit Hessian on a short interval. These exist by sampling from log volume on a finite net of unit directions. Choose enough anchors that the increase in their contribution to the radial derivative dominates both the entire rounding error and the anchors’ own initial moment. The non-anchor contribution is monotone by convexity. Radial derivatives become positive at the outer sphere, giving a zero-moment translate with finite stabilizer. Thus the laws lie in a compact stable subset. The all-free lower estimate and positivity of the anchor contribution for nonpositive test potentials give $\mathbb E h_k\ge E(\sigma)-Ck^{-1}D(\sigma)-C_k$. Entropy duality on that compact set gives $\mathbb E h_k\le D(\sigma)/b+C_{k,b}$ for $b<\gamma_k^{\mathrm{st}}$. Take slopes at fixed degree before passing to the threshold.

**Notes** The centred reference is the log volume. The anchor argument is independent of the reductivity conclusion. Constants depending on degree disappear only when taking slopes at that fixed degree. The connected group and integral ambient lift meet the rationality assumptions of Georgoulas–Robbin–Salamon Theorem 9.8. The anchor tuple supplies a discrete complex stabilizer in part (iv).

**References**

- [Question + Comparison] [Andreasson–Berman–Svensson, Remark 2.3, p. 12](https://arxiv.org/abs/2511.16173v4) — For log Fano curves, the authors note that replacing admissible integral levels by admissible rational levels changes neither the global threshold nor the polystability threshold.
- [Georgoulas–Robbin–Salamon, Theorems 9.8 and 12.6](https://arxiv.org/abs/1311.0410v2) — Moment criterion for stability and semistability in the ambient projective space.
