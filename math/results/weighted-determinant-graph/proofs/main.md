# Proof `R-BEYNNCAQ`

<!-- navigation -->
[Statement](../README.md) `R-BEYNNCAQ` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-GZVC1KMY](../../resolution-entropy-comparison/proofs/main.md) — Singular-background entropy comparison, continuity and independent recovery for the root metric.
- [R-P5K5D0FT](../../energy-graph-deviations/proofs/main.md) — Zero-tilt graph upper and lower bounds from the resolution comparison.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Normalized Gram shift from the root metric to the given smooth metric on the resolution.
<!-- /inputs -->

**Argument** Work on the resolution. Finite-entropy measures push down bijectively to finite-entropy laws on the variety, with entropy unchanged, since they do not charge the exceptional set. Use a root Fubini–Study metric $h_0$, writing the given squared metric as $h_0 e^{-v}$. By the Gram shift,
$E(\rho)=E_0(\rho)+\rho v-\mathcal E_0(Pv)$,
where $E_0$ is dual energy for $h_0$, $P$ is the envelope for the curvature of $h_0$ and $\mathcal E_0$ is the normalized potential energy. This is the supremum of $\mathcal E_0(u)+\rho(v-u)-\mathcal E_0(Pv)$ over finite-energy potentials $u$. Testing with $Pv$ gives $E\ge0$. For the curvature $\theta=\theta_0+dd^c v$ of the given metric the zero-obstacle envelope is $Pv-v$. Thus the contact formula on the resolution gives $\rho_*=\mathrm{MA}_0(Pv)=\mathbf 1_{\{Pv=v\}}\theta^n/\int\theta_0^n$. By duality $E(\rho_*)=0$, and bounded density gives finite entropy by the reciprocal moment of $w$.

Apply BBEGZ on the normal variety with the root Fubini–Study form, not with its possibly degenerate pullback. Potentials for this pullback descend, and the potential energies agree by change of variables for bounded truncations (the measures ignore proper analytic sets), then passage to the limit. The pushforward of $\nu$ is tame by the given $L^p$ bound. Thus $E_0$ is linearly controlled by entropy and continuous on entropy sublevels: the strong and weak topologies coincide there by strong compactness. This gives continuity upstairs as well, including the continuous affine shift. Energy is strictly convex on distinct finite-entropy laws since equality makes a maximizing potential for their interior mixture common to both, forcing identical Monge–Ampère measures. There are finite-entropy laws of arbitrarily large energy by conditioning on balls shrinking to a regular point, since a point charge has infinite energy. Mixing with $\rho_*$ fills every nonnegative energy.

The resolution comparison gives independent recovery in probability and the speed-$N$ graph bounds at zero tilt by the joint deviations theorem. The actual Hilbert norm may be used here. Indeed for any smooth metric the submean inequality in balls of radius $1/k$ bounds the supremum by a polynomial times the smooth $L^2$ norm. Interpolating the smooth norm between the supremum and the weighted norm by Hölder with $w^{-c}$ bounds the supremum by a polynomial times the latter as well. Thus all volume changes affect $H_k$ by $O(\log k/k)$. For the metric change the shift is the empirical integral of $v$ minus $\mathcal E_0(Pv)+o(1)$. For rational bundles apply the Gram formula to an integral multiple, then divide by that multiple. These estimates give the graph bounds for the actual energy and a uniform lower bound on $H_k$ by Hadamard.

For an open interval, approximate any finite-entropy law at a positive upper endpoint by mixing with $\rho_*$. At a nonnegative lower endpoint use perturbations $(1\pm t b)\rho$, with nonzero bounded $\rho$-centered $b$. Strict convexity forces one sign above the endpoint. Both constructions converge in total variation and entropy and hence in energy.

**References**

- [BBEGZ](https://arxiv.org/abs/1111.7158v3) — §1.1, p. 6 (descent); Definition 1.3 and Proposition 1.4, p. 8 (tameness and positive exponent); Definition 2.5, p. 15, Theorem 2.17 and Lemma 2.18(i), p. 18 (strong compactness and linear bound).
- [Berman–Boucksom–Guedj–Zeriahi](https://arxiv.org/abs/0907.4490v1) — Corollary 1.3, p. 10, for the contact density in a big class; Theorems 4.1 and 4.7 and Lemma 4.4, pp. 25–27, for dual maximizers and exclusion of point masses. In their volume-one convention rescale the form by $V^{-1/n}$ and the potential by $V^{-1/n}/2$ (§1.1, p. 7), $V=\int\theta_0^n$.
