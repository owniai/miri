# Proof `R-O70N2B10`

<!-- navigation -->
[Statement](../README.md) `R-O70N2B10` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-QJOC2GXO](../../basis-threshold-interpolation/proofs/main.md) — The iid entropy slope equals the reciprocal basis threshold.
- [R-GZVC1KMY](../../resolution-entropy-comparison/proofs/main.md) — Uniform comparison of joint and iid laws.
<!-- /inputs -->

**Argument** Use any fixed root Fubini–Study metric from a very ample multiple of the polarization $L$, both for the dual energy $E$ and for $h_k=-(kN)^{-1}\log\|\det\|^2$, with $N=h^0(kL)$ at Cartier orders. Write $D=D_\nu$ for relative entropy with respect to the adapted probability $\nu$. On a log resolution the density of $\nu$ relative to smooth positive volume is positive almost everywhere and in $L^{1+p}$ for some $p>0$ by the klt exponents. Finite-entropy laws lift uniquely with unchanged entropy, since the exceptional sets are null. The resolution comparison therefore applies with one complete system, initially with a smooth Hilbert volume upstairs; empirical proximity passes by pushforward.

The least affine upper slope against entropy equals the limiting supremum of the quotient at arbitrarily high entropy. Indeed a slope strictly larger than this limsup absorbs the high-entropy part, and the bounded-entropy remainder is bounded by any one finite affine control. At fixed degree, entropy duality with bounded energy cutoffs identifies this slope for joint expectations with $1/\gamma_k$, and the all-subsets formula identifies the iid slope with $1/\delta_k$. The iid comparison gives convergence of the latter to $1/b$. Joint laws include iid laws. Conversely conditional marginal comparison transfers $E\le aD+C_a$ with slope $a+o(1)$ and bounded intercept for every $a>1/b$. This gives exponential moments at every fixed $0<t<b$ uniformly on the log scale per point. Small exponential moments ensure $b>0$ and sections vanishing linearly along an ample divisor ensure finiteness. Precisely, a fixed effective multiple of the polarization defines a divisor and its powers of order proportional to $k$ leave a space of dimension comparable with the full one by the Hilbert polynomial. Thus the reciprocal basis threshold stays bounded below away from zero. Small exponential moments apply to all normalized potentials and at a fixed degree the determinant has a small inverse moment by resolution.

Conditioning on shrinking balls of probability at least $e^{-CN}$ yields random marginals of bounded mean entropy and vanishing simultaneous errors. By Markov’s inequality we can choose a fixed entropy bound with exceptional probability below one half. Among the remaining realizations choose ones with errors tending to zero. Continuity on this entropy sublevel forces the limiting energy onto the graph. Entropy of the deterministic mean marginal is at most the conditional entropy per point by the chain rule. That marginal converges to the target, so lower semicontinuity gives the local upper bound.

For recovery, sample independently from the target law. The empirical measure and the energy converge in probability to their target values, and the normalized log likelihood tends to the target entropy. Restricting to this event gives the required exponential lower bound. A higher positive moment allows continuous tilting and removal of tails by Markov, since $h_k$ has a uniform lower bound by submean and Hadamard, and the probability space of empirical laws is compact. Thus finite covers on bounded strips suffice.

Replacing the smooth Hilbert volume by the adapted one changes the Gram matrices by at most polynomial factors. Indeed Hölder gives integrability and the maximum of any unit section persists up to a fixed factor on a ball of inverse polynomial radius by Cauchy estimates. The lifted adapted density has a small inverse moment by normal crossings, giving polynomial mass to that ball.

**Notes** The thresholds do not require a privileged root metric. For a continuous semipositive change of squared metric by $e^{-v}$, the dual energy changes by $\rho v-\mathcal E(v)$ by translating the potential in the supremum and using the primitive energy difference formula. This is bounded, as is the change of entropy for a bounded change of log reference density. Integrability at each fixed degree is unchanged by bounded weights and changes of basis. This argument for thresholds does not transfer the joint graph: changing the bundle metric also introduces a normalized log Gram determinant in $h_k$. The graph proof here uses the root metric; the polynomial comparison above changes only Hilbert volume.

This identification uses no algebraic convergence theorem. The intercept must be retained for exponential tightness. The endpoint is excluded. The adapted klt law is tame because its lifted density has an exponent strictly above one and it charges no proper analytic sets. Strong compactness then gives weak continuity of energy on each entropy sublevel.

**References**

- [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, Definitions 1.3 and 2.5, (1.2), Theorem 2.17](https://arxiv.org/abs/1111.7158v3) — Tameness, the primitive energy difference formula (p. 9), the energy topology and strong compactness of entropy sublevels.
- [Comparison] [Blum–Jonsson, Theorem 4.4, p. 20](https://arxiv.org/abs/1706.04548v2) — Convergence of the basis thresholds to the valuative threshold for a big line bundle without boundary.
- [Comparison] [Berman, Theorem 5.7, p. 30](https://arxiv.org/abs/1609.05422v1) — On a smooth polarized manifold with smooth volume, this gives the normalized empirical large deviation principle at positive inverse temperature $\beta=-t$.
