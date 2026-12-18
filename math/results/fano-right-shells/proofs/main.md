# Proof `R-TOZ6TBCJ`

<!-- navigation -->
[Statement](../README.md) `R-TOZ6TBCJ` · [Q-03KND6W0](../../../public-questions/microcanonical-right-shells.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-BEYNNCAQ](../../weighted-determinant-graph/proofs/main.md) — Use continuity of energy on entropy sublevels and its affine change under a change of reference.
- [R-XH73ZCRI](../../energy-shell-concentration/proofs/main.md) — Apply the fixed-window volume and conditional rate to the closed-shell optimizer, including the open lower bound.
<!-- /inputs -->

**Argument** On a dominating log resolution the density relative to smooth positive volume is locally a smooth positive factor times $\prod_i|z_i|^{2a_i}$ with $a_i>-1$ by klt. Thus both required power bounds hold, with $p>1$ close to one and $c>0$ small. Use a root Fubini–Study reference with adapted probability $\nu_0$ and write the given metric as the reference times $e^{-v}$. The smooth change upstairs descends continuously: local psh weights in pulled-back frames are constant on compact connected fibers. With $E_0$ the reference dual energy, on finite-entropy laws

$$
D_\nu(\rho)=D_{\nu_0}(\rho)+\rho v+\log\nu_0(e^{-v}),\qquad E(\rho)=E_0(\rho)+\rho v-\mathcal E_0(v),
$$

since $v$ is already its envelope. Finite entropy is unchanged as a condition, and implies finite energy. By BBEGZ each such probability is the normalized Monge–Ampère measure of a finite-energy current. Thus $D_\nu-E$ is its Mabuchi functional up to a constant. If KE laws exist, they have bounded positive densities relative to $\nu_0$ by the KE equation and continuity of their potentials. Theorem 4.8 therefore gives
$D_\nu(\rho)\ge E(\rho)+\inf(D_\nu-E)$
with equality precisely for KE laws. Testing at $\nu$ gives $e_0\le e_c$. A sequence minimizing energy among KE laws has bounded entropy. By energy continuity and lower semicontinuity of entropy its limit along a subsequence is still KE and attains $e_c$.

For $e\ge e_0$ mix any higher-energy finite-entropy law toward $\nu$ to reach $e$ by continuity, with strictly smaller entropy. At $e_0$ the unique minimizer is $\nu$. For $e_0<e<e_c$ apply Berman's Theorem 6.6 on the exact shell with the semipositive compatible data, identified on the resolution as in §4.1.8. The excluded case $\mathrm{MA}_0(v)=\nu$ would itself give a KE law of energy zero. At finite $e_c$ the inequality above identifies the minimizers on $\{E\ge e_c\}$ precisely as the minimum-energy KE laws.

For uniqueness at $e_c$ take two such laws joined by the holomorphic one-parameter group $g_\tau$ of BBEGZ, Theorem 5.1, taking the inverse if needed so the first law $\rho$ is pushed to the second. The imaginary subgroup fixes $\rho$. Put $w_\tau=-\log(g_\tau^*dV/dV)$ on the regular locus. Then

$$
E((g_\tau)_*\rho)-E(\rho)=D_\nu((g_\tau)_*\rho)-D_\nu(\rho)=\rho w_\tau .
$$

This depends only on $\operatorname{Re}\tau$. The log Jacobian term is harmonic in $\tau$, and the local metric weight evaluated at $g_\tau x$ is subharmonic by psh descent. Averaging preserves subharmonicity since the log ratios are locally uniformly bounded in the parameter by the natural lift in a Cartier multiple and bounded metric change from a smooth projective metric. By semipositivity and positive top intersection the curvature is smooth positive definite on some nonempty open set where the resolution is an isomorphism. A nonzero generator cannot vanish throughout this set. In each parameter disk choose an interior parameter and points mapped into the open set where the curvature is positive definite and the field is nonzero. The parameter Laplacian is then positive on a product neighborhood. The spatial part of this neighborhood has positive measure since the KE law has full support. Thus the averaged Laplacian charges every parameter disk for any nontrivial orbit. Strict convexity in real time contradicts two minima. This removes the need for positivity everywhere on the regular locus at the endpoint.

Thus the minimizer on the closed right shell is the unique exact-energy minimizer, also when several KE laws exist. Apply the fixed-window principle with $A=\overline{(e,e+\epsilon)}$. The endpoint approximation there gives the open lower bound even though $\mu_e$ lies on the boundary. Its entropy is $d_A=\min_{E(\rho)\in A}D_\nu(\rho)$, and the good conditional rate has a strictly positive infimum outside every weak neighborhood of $\mu_e$. This gives the assertions on $X$ as well: sections and Hilbert norms are identified by pullback, finite-entropy laws ignore the exceptional locus, and pushforward of empirical probabilities is weakly continuous.

**References**

- [Question + Result] [Berman, Beijing J. Pure Appl. Math. 3 (2026), 217–285](https://doi.org/10.4310/BPAM.260420235225) — Conjecture 1.6, p. 224, (1.14). §§1.1, 1.3, 4.1.8 and Theorems 1.4 and 6.6, pp. 218–220, 222–223, 250, 258: exact-shell uniqueness only in the open high-energy range here. We use the normalized dual energy ($I-J$, §4.1.9, p. 251); in (4.6), p. 248, the difference must be $u-u_\theta$ for §4.1.5 to be invariant under adding constants to $u$.
- [BBEGZ](https://arxiv.org/abs/1111.7158v3) — §1.1, p. 6 (psh descent), (1.8), p. 11, Theorem 2.17, p. 18, §§3.1–3.2, pp. 20–23 (adapted volume, finite-energy correspondence and KE regularity), Definition 4.2(ii), p. 24, and Theorem 4.8, p. 26 (Mabuchi minimizers); Theorem 5.1, p. 30 (complex flow with imaginary subgroup fixing the initial metric).
