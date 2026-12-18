# Proof `R-IY0VLTDP`

<!-- navigation -->
[Statement](../README.md) `R-IY0VLTDP` · [Q-03KND6W0](../../../public-questions/microcanonical-right-shells.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-P5K5D0FT](../../energy-graph-deviations/proofs/main.md) — Joint upper and lower bounds at zero tilt.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Translate the Gram normalization to the prescribed metric.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Use product recovery and the verified ambient comparison.
<!-- /inputs -->

**Argument** Write $\theta'=\theta+dd^c w\ge0$, so $P_\theta w=w$. The only zero of $E_{h'}$ is $(\theta')^n/V$: equality there follows by concavity of $\mathcal E$, and any zero $\rho$ satisfies
$\mathcal E(P_\theta(w+tf))-\mathcal E(w)\le t\rho f$
for every continuous $f$, so the Gram limit's derivative identifies $\rho$. If $(\theta')^n$ is proportional to $\nu$, then $\theta'$ is positive and KE by compatibility, so $e_0=e_c=0$. For $e=0$ we necessarily have $e_0=0$, and the normalized background is the unique entropy minimizer.

For $e>0$ Berman's excluded proportional case is thus absent. At the allowed critical endpoint uniqueness of the KE metric forces $\mathrm{Aut}^0(X)$ trivial: the group preserves the metric, so its holomorphic representation on a very ample anticanonical multiple is unitary, hence constant. By Berman, Theorems 1.4 and 6.6, $\mu_e$ is smooth, positive and uniquely minimizes $D_\nu$ on $\{E_{h'}\ge e\}$ in this range.

Use the ambient graph bound for the positive metric $h$ at zero tilt with sampling probability $\nu/\nu(X)$. The Gram limit translates the energy coordinate by $\sigma_N w-\mathcal E(w)+o(1)$ uniformly; changing between smooth Hilbert volumes costs $O(1/k)$. The closed bound on $[e,e+\eta]$ (the closed ray for $\eta=\infty$) therefore applies with energy $E_{h'}$. The volume contributes $\log\nu(X)$ per point, already included in $-D_\nu$. Compact sublevels give a strict gap outside each neighborhood of $\mu_e$.

For the open lower bound write $\mu_e=(\theta+dd^c u)^n/V$ with $u$ smooth, using the solution of Aubin's equation in Berman, Theorem 1.4, for $e>0$ and taking $u=w$ otherwise. The supporting affine function $\mathcal E(u)-\mathcal E(P_\theta w)+\rho(w-u)$ of $E_{h'}$ at $\mu_e$ strictly increases under the perturbation $(1+\tau(w-u-\mu_e(w-u)))\mu_e$, $\tau\downarrow0$, if $e>0$, since then $w-u$ is nonconstant. For $e=0$ any distinct smooth positive approximants suffice by uniqueness of the equilibrium law. In either case take smooth convergence, so entropy and energy converge.

**Notes** The open event needs a perturbation, even when the optimizer belongs to the closed event. This argument requires the zero-tilt graph law and the Gram shift, not the entire negative-temperature assertion.

**References**

- [Question + Result] [Berman, Conjecture 1.6 and Theorems 1.4, 6.6](https://arxiv.org/abs/2503.11157v1) — pp. 5–6, 27, high-energy maximizer and superlevel uniqueness; pp. 1–4, 21–22 for hypotheses, smoothness and conventions. We use the normalized dual energy of §§1.1.1, 4.1.9 ($I-J$): the integrand in (4.6) must use $u-u_\theta$ rather than $u_\theta-u$ for the formula in §4.1.5 to be independent of additive constants.
