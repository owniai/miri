# Proof `R-CJ8C08CE`

<!-- navigation -->
[Statement](../README.md) `R-CJ8C08CE` · [Q-FMEEE3O3](../../../public-questions/finite-angular-spectrum.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Put $v(w)=u(w\xi)$ and $\mu=dd^cv$. For fixed small $\rho$, Jensen’s formula bounds $\mu(D_\rho)$ by the increase of the circular mean from $\rho$ to $2\rho$ divided by $\log2$, uniformly in the unit vector $\xi$. Write $v=h+\int_{D_\rho}\log|w-a|\,d\mu(a)$ on $D_\rho$, with $h$ harmonic. On $5\rho/8<|w|<3\rho/4$ the area integral of $|h|$ is uniformly bounded by local boundedness of $u$ and the uniform integrability there of the translated logarithms. Averaging over the radii gives a circle on which the mean of the absolute value is uniformly bounded. Poisson's formula therefore bounds $h$ on $D_{\rho/2}$. The logarithmic kernel exceeds its circular mean $\log\max\{|w|,|a|\}$ by at most $\log2$. This gives $u-u_s\le C$.

In the given chart the nonnegative trigonometric polynomial $C-(u-u_s)$ has constant coefficient $C$. Each complex Fourier coefficient therefore has modulus at most $C$, giving $|u-u_s|\le2mC$. Taking ball averages and passing to their limits extends both inequalities to the plurisubharmonic representatives. Demailly’s comparison theorem applied both ways identifies the residual masses, while the Lelong numbers agree by bounded difference. The cited circle-invariant estimate applies to $u_s$, whose limiting slope is finite by radial convexity in the logarithmic variable and the fixed annular bound.

**Notes** He–Li–Xu §4.3 assumes a finite trigonometric expansion of the alternating part with no constant term. The estimate in Deng–Li–Liu–Wang–Zhou applies to the locally bounded off-pole circle average. The argument gives no uniform constant for infinite spectra.

**References**

- [Question] [He–Li–Xu, Conjecture 4.2](https://arxiv.org/abs/2410.15014v2) — Finite frequencies in the alternating part.
- [Deng–Li–Liu–Wang–Zhou, Corollary 1.4](https://arxiv.org/abs/2501.16669v1) — Upper bound in the circle-invariant case.
