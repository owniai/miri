# Proof `R-YTVZ6XHM`

<!-- navigation -->
[Statement](../README.md) `R-YTVZ6XHM` · [T-MQ739QIA](../../../theory/random-sections-and-stable-families.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-BC66FZLT](../../projective-evaluation-hyperplanes/proofs/main.md) — The projective entropy inequality for bounded interior densities.
- [R-76J3MKFD](../../vanishing-filtration-domination/proofs/main.md) — The shared upper bound for all three pressures.
- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Bounded-density product means for the cutoff tests.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Identification of those means on the subseries.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Compactness of normalized potentials for minimization and cutoff estimates.
<!-- /inputs -->

**Argument** The finite-area characterization and subadditivity of the $2/k$ power on the determinant expansion give $0<Z<\infty$. A nonzero section has positive area. Continuity and compactness of the Hilbert unit sphere give finite upper and strictly positive lower area bounds at each fixed degree, so $C_k$ is finite.

Normalize trial potentials by $\sup u=0$. Jensen against a smooth interior probability $\rho$ gives $\log\int e^u dm_w\ge\rho u-D(\rho\Vert m_w)\ge-C$ by normalized compactness. Thus a minimizing sequence has bounded energy loss by the trial hypothesis. Compactness, almost everywhere subsequential convergence, Fatou and upper semicontinuity of energy give a finite-energy minimizer $\phi$. Shift it to make the integral one. Use $P_\theta(\phi+tv)$ for continuous $v$. Its integral is bounded above by the integral for $\phi+tv$, while its energy has derivative $\mathrm{MA}(\phi)v$ at zero by Berman–Boucksom–Guedj–Zeriahi, Lemma 4.2. Taking both signs gives $\mathrm{MA}(\phi)=e^\phi m_w=:\mu$. Concavity of energy and strict convexity of log integral modulo constants prove uniqueness after normalization, since equality almost everywhere fixes psh representatives.

Let $\rho$ have bounded density supported on a compact set off the divisor. Write $J(\rho)=E(\rho)+D(\rho\Vert m_w)$, with $E$ the dual energy. Testing the dual at $\phi$ gives $J(\rho)\ge\mathcal E(\phi)+D(\rho\Vert\mu)$. Choose smooth interior cutoffs $0\le\chi_i\le1$ eventually one on compact sets there and set $\rho_i=\chi_i\mu/d_i$, $d_i=\mu\chi_i\to1$. These have bounded densities because $\phi$ is bounded above. Their entropy terms tend to $\mu\phi$ by $\phi\in L^1(\mu)$ and boundedness of $\chi_i\log\chi_i$.

To see that $E(\rho_i)\to E(\mu)$, normalize $\sup u=0$. Expanding mixed powers in $\mathcal E(tu)$ gives $-\mathcal E(tu)\le Ct+Ct^2(-\mathcal E(u))$ for $0<t<1$. The term against $\theta^n$ uses normalized $L^1$ boundedness. All others contain an extra $t$ and are bounded by the corresponding terms of $-\mathcal E(u)$. Truncation extends the inequality to finite energy. Hence $\mu(-u)\le E(\mu)/t+C+Ct(-\mathcal E(u))$. Since $\rho_i\le\mu/d_i$, taking $Ct<1/4$ restricts the dual supremum for $d_i\ge1/2$ to uniformly bounded energy loss. On this set $\rho_i(-u)\le\mu(-u)+o(1)$ uniformly. Testing $\phi$ gives the lower limit. As $E(\mu)=\mathcal E(\phi)-\mu\phi$ by the energy tangent inequality $\mathcal E(u)\le\mathcal E(\phi)+\mu(u-\phi)$, $J(\rho_i)\to\mathcal E(\phi)$.

Put $J_k=F_k+D(\cdot\Vert m_w)$, $F_k(\rho)=-r^{-1}\int f d\rho^r$. For each cutoff $J_k\to J$ by the negligible-codimension Gram limit and bounded-density product recovery. Direct expansion gives $P_k+J_k(\rho)=D(\rho^r\Vert G)/r\ge0$. The projective inequality gives $Q_k+J_k(\rho)+\sum_{i<r}H_i/(kr)\ge\mathbb E_\pi D(\rho\Vert\nu_s)$. Letting the degree tend to infinity first and then removing the cutoff shows that both lower limits are at least $P(w)$. The Hermitian filtration bound gives $\limsup C_k\le P(w)$, and projective monotonicity gives $Q_k\le C_k$.

For $c_B\ge a$ let $K_B=\sum_j |e_j|^2_{h^k}$ in a $B$-orthonormal basis and $\ell_B=K_B^{1/k}m_w/M$, where $M$ is the mass of the numerator. Averaging $A\le1$ on the unit sphere and evaluating the beta moment gives $M\le\prod_{j=1}^{r-1}(1+1/(kj))\le e^{H_{r-1}/k}$. Hadamard and the basis change give $G\le e^{r\epsilon_B}\ell_B^r$ with $\epsilon_B=\log\det B/(kr)+\log M-P_k\ge0$. Therefore $P_k\le C_k+H_{r-1}/k$, proving all pressure limits.

Take majorants within $1/k$ of optimality. Then $\epsilon_B\to0$. Integrating the log of the preceding domination against $G$ and against $\rho_i^r$ gives $D(G\Vert\ell_B^r)/r\le\epsilon_B$ and $D(\rho_i\Vert\ell_B)\le P_k+J_k(\rho_i)+\epsilon_B$, respectively. Pinsker and the cutoff limits imply $\ell_B\to\mu$ in total variation. Symmetry and entropy superadditivity give $\lfloor r/j\rfloor D(G^{(j)}\Vert\ell_B^j)\le r\epsilon_B$. This proves the fixed marginal convergence. The projective bound yields $\lim_i\limsup_k\mathbb E_\pi D(\rho_i\Vert\nu_s)=0$, which gives the section assertion by Pinsker and the triangle inequality.

On the support where $\rho_i$ is positive, $\rho_i|\log(d\nu_s/d\rho_i)|\le D(\rho_i\Vert\nu_s)+2\|\rho_i-\nu_s\|_{\mathrm{TV}}$ by $\log^+x\le(x-1)_+$. On an interior compact set with $\chi_i=1$ the logarithm equals $u_s-\phi+\log d_i$, where $u_s=k^{-1}\log|s|_{h^k}^2-\log A(s)$. The iterated bound implies convergence locally in measure to $\phi$ in probability, since $\mu$ and smooth volume are equivalent there. From each subsequence extract almost sure local convergence in measure on a compact exhaustion, using the product of the sampling spaces. The potentials $u_s-\sup u_s$ are globally precompact in $L^1$. Their discarded constants stay bounded along such samples by convergence in measure on a fixed interior set of positive volume. All global cluster points agree with $\phi$ off the divisor and hence almost everywhere. This proves global $L^1$ convergence in probability. Poincaré–Lelong gives the current limit.

Finally the cutoff equality yields $P(w)=\sup_\rho\{\rho w-E(\rho)-D(\rho\Vert\sigma)\}$ over the bounded interior densities above. Testing the cutoffs at $w+v$ and testing $\phi$ in the primal problem give $\mu v\le P(w+v)-P(w)\le\log\mu(e^v)$. Thus $P$ is differentiable with derivative $\mu$ since the gap is $O(\|v\|_\infty^2)$. The normalized log moment generating function tends to $P(w+v)-P(w)$ by tilting. Markov and finite covers prove the closed upper bound.

For the open lower bound, first consider a tilted law. Under the tilt by $v$, the first two marginals give convergence in probability of the empirical law to $\mu_{w+v}$. Changing back on a small neighborhood where the integral of $v$ oscillates little gives the open lower bound there since $v$ realizes the dual maximum.

To approximate an arbitrary $\rho$ of finite rate by such tilted laws, maximize $\rho(b\cdot f)-P(w+b\cdot f)+P(w)-\epsilon|b|^2$ for the first $l$ functions $f$ in a countable dense family. At the maximum $\epsilon|b|^2\le I_w(\rho)$ and $(\rho-\mu_{w+b\cdot f})f=2\epsilon b$. The tilted rate is at most $I_w(\rho)$ by substitution. Taking $l\to\infty$ and $\epsilon\downarrow0$ proves the remaining lower bound. Compactness and lower semicontinuity give goodness.

**Notes** The rate is the convex conjugate of the pressure increment. For an infinite reference this avoids subtracting infinite quantities. The block entropy estimate concerns a fixed number of coordinates. Full joint total variation convergence is not asserted.

**References**

- [Berman–Boucksom–Guedj–Zeriahi, Lemma 4.2, arXiv:0907.4490v1](https://arxiv.org/abs/0907.4490v1) — differentiation of energy along envelopes at finite-energy weights.
- [Comparison] [Berman, Theorem 5.7, p. 30](https://arxiv.org/abs/1609.05422v1) — For an ample line bundle, no boundary and smooth positive volume, the empirical large deviation principle holds at $\beta=1$. The pressure increment here also allows an infinite reference measure.
