# Proof `R-08634HP5`

<!-- navigation -->
[Statement](../README.md) `R-08634HP5` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZZYV3AAU](../../simultaneous-sampling-recovery/proofs/main.md) — Use unrestricted lower bounds and recovery separately on both factors and on the product.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Identify the limits with the normalized dual Monge–Ampère energies.
<!-- /inputs -->

**Argument** If either factor is a point, the block formula reduces to the unrestricted one on the other factor, with zero energy on the point. Otherwise use energy $-(km\ell)^{-1}\log\|\det\|^2$ in product orthonormal bases, extended by infinity off the allowed arrays. The tensor evaluation matrix factors through the base evaluation and a block diagonal matrix of fiber evaluations. The squared determinant therefore factors into the base squared determinant to power $\ell$ and the product of the $m$ fiber squared determinants. This identity also holds for a singular base matrix by continuity. Dividing its negative logarithm by $km\ell$ gives exactly the base energy plus the average fiber energy.

Along a subsequence realizing the lower limit, lift the empirical law to $m^{-1}\sum_i\delta_{(x_i,\tau_i)}$ on the compact space $B\times\mathcal P(F)$, with $\tau_i$ the empirical probability of the $i$th fiber. Take a weakly convergent subsequence. The conditional barycenter of the limiting law of the fiber measures is $\sigma_x$, as seen by testing against $(x,\tau)\mapsto\int f(x,y)d\tau(y)$ for continuous $f$. Compactness and the unrestricted lower bound give a common lower bound for the fiber energies. Thus, under a coupling with almost sure convergence, we can apply Fatou’s lemma together with the unrestricted lower bounds. Conditional Jensen then gives the claimed lower bound.

For recovery, partition the base into finitely many cells of small diameter with null boundaries. Take a base recovery sequence. On each cell $C$ use one fiber recovery array for the averaged law $\sigma_C=\nu(C)^{-1}\int_C\sigma_x\,d\nu(x)$, using curvature volume on null cells. The cell fractions converge to $\nu(C)$. Thus the limiting joint law for this partition is $\sum_C\nu|_C\otimes\sigma_C$. Its integral of any continuous test function differs from the target integral by at most twice the modulus of continuity of the test function in the base variable, evaluated at the mesh size. Convexity gives $\sum_C\nu(C)E_F(\sigma_C)\le\int E_F(\sigma_x)d\nu(x)$. Let the mesh tend to zero by diagonal selection. The unrestricted product lower bound on these same arrays gives the energy inequality.

For the equality case multiply each prescribed probability by the top self-intersection of the relevant class. The resulting smooth positive measure has the exact mass required in Theorem 3.1 of Boucksom et al. The class is Kähler, so Theorem 5.1 gives smoothness everywhere. Positive determinant gives a positive metric. Potentials normalized by additive constants depend smoothly on smooth parameters by the implicit function theorem, since the linearization of log determinant is the Laplacian, invertible after removing constants and imposing the mass condition.

At smooth equality let $u,v,w_x$ solve the product, base and conditional Monge–Ampère equations with the fiber potentials normalized by $\mathcal E_F(w_x)=0$. For a smooth zero-mass variation $\dot\mu=\dot\nu\,\sigma_x+\nu\,\dot\sigma_x$, the derivative of the fiber term is $\int E_F(\sigma_x)d\dot\nu-\int w_x\,d\dot\sigma_x\,d\nu=-\int w_x\,d\dot\mu$ by the normalization $\mathcal E_F(w_x)=0$. Differentiating the nonnegative energy gap in both directions therefore gives $u=v+w_x+\mathrm{const}$. The determinant of the horizontal Schur complement equals that of the base metric pointwise. Let $\Omega=\omega_B+\omega_F+dd^cu$, $q=\dim F$, and write $S$ for the horizontal Schur complement. Then $\int_F S\,d\sigma_x=(\pi_B)_*(\Omega^{q+1})/((q+1)\int_F\omega_F^q)=\omega_B+dd^c_B\mathcal E_F(u(x,\cdot))=\omega_B+dd^cv$. Indeed evaluate the pushforward on $\Omega$-orthogonal lifts to get the first equality. Expand the power and integrate the identity $A^{q+1}-\omega_F^{q+1}=dd^c(u\sum_{j=0}^q A^j\omega_F^{q-j})$, with $A=\omega_F+dd^cu$, for the second. Strict concavity of log determinant forces the Schur complement to be fiberwise constant. The product metric minus the pulled-back base metric is semipositive. Its horizontal restriction makes $u-v$ plurisubharmonic on each compact base slice, hence constant there.

Conversely, for smooth positive product laws, take normalized solutions $v,w$ on the factors. The sum $v+w$ solves the product equation since the binomial coefficient in the top wedge cancels the one in the total volume. Its normalized energy is the sum of the factor energies by differentiating along $t(v+w)$ and using the same factorization for each $t$. Thus the dual value on the product is the sum of the two dual values.

This last conclusion extends to all product laws. Choose the product Kähler metric for heat flow. For every $t>0$ the heat evolution of $\nu\otimes\sigma$ is the product of the two smooth positive heat evolutions. The heat recovery formula in each of the three spaces gives convergence of the corresponding energies as $t\downarrow0$, with value $+\infty$ allowed. The energies are nonnegative, so passage to the limit preserves the sum even in the extended sense.

**Notes** The normalized volume on a product is the product of the normalized volumes. The proof uses the unrestricted results under Inputs. Smooth regularity follows directly from the cited nef and big theorem since the ample locus is the whole manifold. The converse uses two-sided smooth variations of the joint law and hence assumes strict positivity.

**References**

- [Comparison] [Berman, arXiv:2503.11157v1](https://arxiv.org/abs/2503.11157v1) — See §1.1.1, pp. 2–3, for the determinant energy before (1.7) and the unrestricted limit after it. The squared norm is used, with divisor $kN_k$ and limiting minimum zero.
- [Boucksom–Eyssidieux–Guedj–Zeriahi, arXiv:0812.3674v2, PDF pp. 32, 44](https://arxiv.org/abs/0812.3674v2) — Theorems 3.1 and 5.1, existence, uniqueness and regularity on the ample locus. The measure is smooth and positive with mass equal to the class volume. All three classes here are Kähler.
