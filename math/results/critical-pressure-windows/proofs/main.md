# Proof `R-NAVOD6CC`

<!-- navigation -->
[Statement](../README.md) `R-NAVOD6CC` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** The countable pressure criterion for a normalized large deviation principle needs no symmetry. When every escape point minimizes the relaxed cost, one pressure suffices to test the unnormalized formula. Finiteness alone does not bound the contribution of high-entropy concentration.

<!-- inputs -->
**Inputs**

- [R-RSA1B2TN](../../conditional-marginal-recovery/proofs/main.md) — Almost sure approximation for product backgrounds.
- [R-P5K5D0FT](../../energy-graph-deviations/proofs/main.md) — Use open events on the energy graph.
- [R-S4VYZ1FP](../../moving-moment-fibres/proofs/main.md) — For constrained backgrounds use the strengthened fibre estimate.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Use zero tilt with the product law, including the change of density.
<!-- /inputs -->

**Argument** The open lower bound follows from the joint graph bounds at zero tilt on small balls about graph points, where the cutoff is eventually inactive. Relaxation preserves open infima. This also proves the divergence assertion.

For a closed empirical event $C$ let $C_{\epsilon_k}$ be its closed $\epsilon_k$-neighborhood. Suppress $k$ and put $l=\min\{b/\delta_*,1/(1+u)\}$. Every finite-entropy law $Q$ carried by the event and cutoff satisfies $\mathbb E F_*(\rho)\le(1+u)d_Q-\delta_*\mathbb E_Q T+u$ by the forward bounds $\mathbb E D(\rho)\le d_Q+\epsilon_k(1+d_Q)$ and $\mathbb E_Q T\le\mathbb E G(\rho)+|a|\epsilon_k(1+d_Q)$. Hence

$$
b\mathbb E_Q T-d_Q\le-l\inf_{C_\epsilon}\overline F_*+lu
 -[1-l(1+u)]d_Q+(b-l\delta_*)R.
$$

Take the supremum by entropy duality with bounded truncations. Since $d_Q\ge-o(1)$ uniformly and $l\to1$, compactness gives the closed upper bound and eventual finiteness.

For a closed set away from $\Sigma$, on a fixed closed neighborhood of it one has $\delta_*G\le(1-\eta)D+C$ for some $\eta>0$ by compactness and the definition of $\Sigma$. Indeed the critical upper bound gives $\delta_*G\le D+O(1)$ everywhere. For a law on this event with $T_k>L_k$, the forward comparison therefore gives $b_k\mathbb E_Q T_k\le (1-\eta/2)d_Q+C'$ for large $k$. Hence $d_Q\to\infty$ uniformly, and entropy duality gives the asserted superexponential estimate, even without prior finiteness.

On a compact metric space any sequence of probability laws has an LDP subsequence at the prescribed speeds. Extract log probabilities divided by the speed on a countable open base. The supremum of minus these limits over basic neighborhoods gives a lower semicontinuous rate by the open lower bound and finite covers of closed sets. Refine also for $P_k$, bounded below by recovery. Off $\Sigma$ this rate must equal $\overline F_*+\lim P_k$ by the cutoff LDP and superexponential localization on closed neighborhoods. Thus any finite value of $\overline F_*$ there forces pressure convergence if there is a full LDP.

The kernel series converges uniformly and $q$ is continuous, nonnegative and zero precisely at its center. Both properties also hold for the one-body test at a point mass. Along an LDP subsequence of rate $I$, finite covers and open testing give $\lim_k p_{k,j}(\rho)=-\min_\sigma(I(\sigma)+j q(\sigma,\rho))$. These functions are equicontinuous in $\rho$ for fixed $j$ by the uniform modulus of $j q$. As $j$ increases, compactness ensures that the negatives of these limiting functions converge pointwise to $I$. This proves necessity and sufficiency by uniqueness of all subsequential rates.

For the specific unnormalized cost $\overline F_*$ one need only check that $\limsup_k(P_k+p_{k,j}(\rho))\le-\inf_\sigma(\overline F_*(\sigma)+j q(\sigma,\rho))$ at the indicated centers and integers. Indeed the estimates bound pressure if $\Sigma$ is nonempty, and recovery already gives the opposite inequalities. When $\Sigma$ is empty localization itself suffices. In particular if $\Sigma$ consists entirely of global minimizers, convergence of the single pressure to $-\min\overline F_*$ suffices by localization and recovery, even with infinitely many inequivalent escape points.

More generally to prove the unnormalized formula by one-body fields alone it suffices that $\overline F_*$ agree with its lower closed convex envelope on $\Sigma$ and that
$\limsup_k N^{-1}\log\int e^{N(\sigma f+P_k)}d\pi_k\le\sup_\sigma(\sigma f-\overline F_*(\sigma))$
for a uniformly dense set of continuous $f$. Extend by the sup norm. The closed convex envelope is the supremum of continuous affine minorants by separation. Thus each escape point has arbitrarily sharp affine upper tests, and a finite cover of the closed event gives the result, using localization elsewhere. Here one compares with the envelope only on the escape set.

For the orbit assertion take any subsequence on which $P_k$ and all $q_{ki}-P_k$ converge in the extended line. Such refinements always exist since $P_k$ is bounded below by recovery. The part below $L_k$ has known cost shifted by the pressure limit, vanishing superexponentially when that limit is infinite. The normalized tail from $U_i$ has constant cost $-\lim(q_{ki}-P_k)$ on $O_i$, infinite elsewhere. Indeed finitely many translates of any open set meeting $O_i$ cover the orbit. The rest of $\overline U_i$ has superexponentially small tail, giving the lower bound by invariance whenever the target exponent is finite. The upper bound follows by localization. Adding the finitely many contributions takes the minimum of their costs. Uniqueness of rates by shrinking balls and the subsequence principle now give both directions. In the single minimizing orbit case $P_k=\max(-\min\overline F_*,q_{k1})+o(1)$, giving the last assertion.

For the untruncated case suppose the infimum is finite and take any $L_k\to\infty$ so slowly that $(u_k+|b_k-\delta_*|)L_k\to0$. The following test is necessary and sufficient. Along any subsequence, consider any sequence of finite-entropy laws $Q_k$ for which $T_k$ is bounded on the support of the corresponding law and each law is supported on $T_k>L_k$. If the empirical measures converge in probability to a single $\rho\in\Sigma$, require

$$
\liminf_k (d_{Q_k}-b_k\mathbb E_{Q_k}T_k)\ge\overline F_*(\rho).
$$

One need only test symmetric laws when the model is permutation invariant, and in that case check convergence of their two-point marginals to $\rho^{\otimes2}$. Indeed symmetrization decreases entropy with no effect on the test, and the two-point criterion follows by expanding variances. Here $\Sigma$ is closed by a diagonal choice. Every law requiring a test has $d_{Q_k}\to\infty$ by the uniform absolute first-moment control.

Necessity follows by conditioning on a closed empirical ball about $\rho$ and its complement. Bound the mass of the ball by the LDP upper bound and that of the complement by the total tilted mass. The exceptional probability tends to zero, so the chain rule costs at most $\log 2/N$ plus a vanishing multiple of a bounded upper log mass per particle. Shrink the ball.

For sufficiency, use the first assertion below $L_k$. If a closed set violates the upper bound above $L_k$, cover it by shrinking balls with subexponentially many centers and choose one carrying the excessive exponent. This is possible by a diagonal choice of radii from finite covers. Pass to converging centers. Their limit belongs to $\Sigma$ by the superexponential bound. Truncate $T_k$ above at an arbitrarily high finite height retaining the strict violation, even if the integral is infinite. The normalized tilted restriction has finite entropy and violates precisely the displayed test. The same reasoning on the whole space gives eventual finiteness. This proves the equivalence.

**Notes** The countable test concerns existence of the normalized LDP. The one-sided test concerns the specific unnormalized formula. It requires evaluated pressure bounds, which are not deduced from mere finiteness. The criterion without symmetry involves a two-point interaction unless the one-body reduction applies. Beyond forward comparison and graph recovery, the argument uses elementary compactness and separation.
