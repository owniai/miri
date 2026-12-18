# Proof `R-ELLL7FUU`

<!-- navigation -->
[Statement](../README.md) `R-ELLL7FUU` · [Q-SBFRU1BS](../../../public-questions/uniform-gibbs-polystability.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-9K5IEK0W.d](../../global-gibbs-limit/proofs/main.md#part-d) — Relate global Gibbs and K-semistability.
- [R-48ICC0CB](../../frozen-coordinate-energy-bound/proofs/main.md) — Test the rounded laws at finite level.
- [R-S4VYZ1FP](../../moving-moment-fibres/proofs/main.md) — Identify all limiting centred thresholds.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Control the anchor error in the energy suprema.
- [R-PAPI18RK](../../uniform-orbit-chart/proofs/main.md) — Define the averaged infinitesimal Gram matrix used to construct the stable compact set.
<!-- /inputs -->

**Argument** Write $w=d\nu/dm$ as in the moment estimate. The analytic threshold $\delta^A_{\mathrm{PS}}$ is the supremal coefficient $b$ for a lower bound on $D-bE$ over smooth positive centred probabilities, by Andreasson–Berman–Svensson, Proposition 3.6. Smooth positive probabilities approximate any finite-entropy law weakly and in entropy. Truncate its density relative to $m$ and normalize, using integrability of $\log w$ against that law by the density integrability bound. Heat smoothing of the bounded densities preserves convergence by dominated convergence against $(1+|\log w|)m$. For centered targets apply the correction, which preserves entropy convergence by lower semicontinuity and the mixing inequalities. Energy convergence follows. Hence $b_0=\delta^A_{\mathrm{PS}}$ by Andreasson–Berman–Svensson, Proposition 3.6, with $s_{\mathcal P_0}(1)=1/b_0$ and $s_{\mathcal P_0}(-1)=0$ in the scalar case.

For every sufficiently large $N$ there is a compact set $A_N$ of stable tuples such that for every centered probability $\sigma$ with $D(\sigma)<\infty$ there is a law $Q$ on $A_N$ satisfying

$$
\mathbb E_Q\widehat\mu\ge(1-j/N)\sigma,\qquad
   d:=N^{-1}D(Q\Vert\nu^N)\le D(\sigma)+C_N .
$$

Here $j$ is fixed and $C_N$ is independent of $\sigma$. To see this, reserve $j$ anchor points. Partition $X$ into $M_N$ Borel cells on which $\mathfrak m$ oscillates by at most $1/N$. The target counts on the other labels are $(N-j)\sigma(C)$, summing to $N-j$ with weighted sum of cell mean moments zero. In the polytope imposing these $r+1$ equations and bounds between each count's floor and ceiling, express the target as a mixture of vertices. Each vertex has at most $r+1$ fractional entries, by linear dependence. Randomly round those entries preserving the sum and their expectations. This works since the box sliced by the integral sum has only integral vertices. The resulting moment sum has norm at most $(r+1)\sup|\mathfrak m|$ before sampling.

Given these counts, assign labels to cells uniformly among assignments realizing the counts. Then sample independently within the assigned cells from the conditional laws of $\sigma$. Their actual moment sum has norm at most $C_0=1+(r+1)\sup|\mathfrak m|$. The average marginal on these labels is exactly $\sigma$. By convexity, averaging the conditional cell entropies bounds the entropy of this part by $(N-j)(D(\sigma)+\log M_N)$.

Choose a fixed large $j$ and compact neighborhoods for the anchor tuple where $\sum \mathsf B\ge j\lambda_0 I$ and $|\sum\mathfrak m|\le c_*j\lambda_0/2$, with $\lambda_0>0$ fixed and $C_0\le c_*j\lambda_0/2$. Existence follows from independent sampling from $m$ and $m\mathsf B>0$. Use $\nu^j$ conditioned there. The inner criterion with $\lambda=j\lambda_0/N$ gives a common compact region and proves the rounded law bound. With $r=0$ simply use $\sigma^N$.

Apply the frozen-coordinate inequality with all coordinates free to the laws in the rounded law bound. For normalized $u$, the sign $u\le0$ gives $-\mathbb E_Q\widehat\mu u\ge -(1-j/N)\sigma u$. Thus by the normalized potential bound, the density integrability bound and duality,
$\mathbb E_Q h_k\ge E(\sigma)-C(1/k+1/N)D(\sigma)-C_k$.
Take $0<b<\gamma_{\mathrm{st},k}$. Integrability on the single compact set $A_N$ implies $\mathbb E_Q h_k\le d/b+C_{k,b}$ for all the test laws. Substitute the rounded law bound, take the infimum of admissible coefficients of $D(\sigma)$ on the centered space and let $b\uparrow\gamma_{\mathrm{st},k}$. This gives $b_0^{-1}\le\gamma_{\mathrm{st},k}^{-1}+C(1/k+1/N)$.

The threshold limits follow from the moving-fibre comparison and $s_{\mathcal P_0}(1)=1/b_0$.

K-polystability gives a Kähler–Einstein metric (Liu–Xu–Zhuang, Theorem 5.2), hence reductivity, Futaki vanishing and $b_0>1$ by Andreasson–Berman–Svensson, Theorem 3.7, with $\gamma\ge1$ by the global threshold criterion. Conversely uniform Gibbs polystability includes reductivity and $\gamma\ge1$. Thus K-semistability forces Futaki vanishing by opposite product configurations. Now $b_0=\gamma_{\mathrm{PS}}>1$ gives K-polystability by the same references. The strong version implies the ordinary one by inclusion. Conversely generic $\epsilon_N\in(N^{-1/2},2N^{-1/2})$ meet Andreasson–Berman–Svensson, Definition 5.1 eventually, and the threshold limit applies.

**Notes** Uniformity means a strict limiting gap. The strong thickening eventually exceeds the prescribed constant divided by $N$. The smooth-base restriction belongs to this proof.

**References**

- [Result + Comparison] [Andreasson–Berman–Svensson, Theorems 1.3–1.4, Definitions 2.1, 5.1, Proposition 3.6 and Theorem 3.7](https://arxiv.org/abs/2511.16173v4) — Reductivity, the thickening condition and the centred coercivity criterion. Theorem 1.3 treats log Fano curves. Theorem 1.4 gives a sufficient quantitative condition on a thickened locus for Fano manifolds with vanishing Futaki character.
- [Liu–Xu–Zhuang, Theorems 1.6 and 2.9](https://arxiv.org/abs/2102.09405v3) — uniform stability, K-stability and thresholds for log Fano pairs.
- [Liu–Xu–Zhuang, Theorem 5.2](https://arxiv.org/abs/2102.09405v3) — Identify K-polystability and existence of a weak Kähler–Einstein metric on a log Fano pair.
