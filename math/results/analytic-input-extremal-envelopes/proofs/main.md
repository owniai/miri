# Proof `R-KJ9MH6QI`

<!-- navigation -->
[Statement](../README.md) `R-KJ9MH6QI` · [Q-73UAN72M](../../../public-questions/envelopes-for-analytic-input.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HWK88UY5](../../rees-formulas-for-analytic-weights/proofs/main.md) — Identify the full functional of the analytic input as a positive sum of primitive Rees orders.
- [R-GIAW0UKP](../../divisorial-orders-of-envelopes/proofs/main.md) — Compute the divisorial orders of the envelope and bound its type in the cubic example.
- [R-BBIVYPXK](../../finite-jet-bergman-envelope-formula/proofs/main.md) — Apply the iterated kernel formula to the full functional on the given domain.
- [R-XHL679SQ](../../cubic-orders-and-analytic-singularities/proofs/main.md) — Use the analytic input with two orders and exclude analytic type for the shifted rational radial weight.
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$. Write $\tau_\varphi=(dd^c\varphi)^n(\{0\})$, $\nu(g,\varphi)=(dd^cg\wedge(dd^c\varphi)^{n-1})(\{0\})$ and $L(g)=\nu(g,\varphi)/\tau_\varphi$. Write $L(f)=L(\log|f|)$ for holomorphic $f\ne0$. The type $\sigma(g,\varphi)$ is $\liminf_{z\to0}g(z)/\varphi(z)$. For an isolated maximal weight it equals the best coefficient in $g\le c\varphi+O(1)$. The extremal envelope on a bounded hyperconvex neighborhood is the upper regularized supremum of nonpositive psh functions lying locally below finite maxima of tests with $L\ge1$.

For the primitive Rees orders $V_i$ of $\mathfrak a$ the normalized intersection formula gives $L=\sum_i a_iV_i$ with $a_i>0$. Use all these terms in the finite-jet Bergman formula: its $D_L$ is exactly $\psi$, and the tests defining $J_m$ use the sum, not separate lower bounds on every order. On an arbitrary bounded hyperconvex domain the formulas refer to the ordinary Bergman kernel of that domain. For every divisorial order $W$ centered at zero the envelope formula for orders gives $W(\psi)=\inf_{0\ne f\in\mathfrak m}W(f)/L(f)$, where $\mathfrak m$ is the maximal ideal.

For nonanalyticity use the smooth cubic with nontorsion $\mathcal O_C(1)(-3p)$ and the resulting analytic input with $L=ae+bU_9$. Here $e$ is ordinary order, $U_r$ has weights $(r,1,9)$ in the radial and two plane coordinates, and $a/b$ is positive rational. Write $r=9+a/b$. In each homogeneous degree $L=bU_r$ and on series $L\le bU_r$: the sum of the minima is at most the minimum of the sums, with distinct radial powers preventing cancellation. Since $r$ is rational, $U_r$ is proportional to the divisor order of a weighted blowup in these coordinates. The divisorial bound gives $U_r(\psi)\ge1/b$. Thus $\psi$ has a pole, and testing coefficients below the relative type gives $\sigma(\log|f|,\psi)\le bU_r(f)$.

For the reverse inequality, apply the extremal inequality $g\le L(g)\psi+O(1)$ to the logarithm of the absolute value of each homogeneous term. Taking the minimum of the resulting lower bounds gives the desired inequality for polynomials.

To pass to series, we need to control the tail. Since $L(\varphi)=1$, we have $\psi\ge\varphi+O(1)\ge N\log|z|+O(1)$ by primarity. Thus for a series $f$ the logarithm of the tail of degrees at least $k$ is bounded above by $(k/N)\psi+O(1)$, and choosing $k/N>bU_r(f)$ ensures that the tail does not lower the bound. Thus the relative type on logarithms is proportional to $U_{9+a/b}$, which the cubic obstruction excludes for any analytic singularity.

**References**

- [Question + Result] [Rashkovskii, (2.7)–(2.8), §2.3, Definition 1, Proposition 2(iv) and §7, pp. 5, 7, 9–11, 20](https://arxiv.org/abs/0903.0849v2) — §7, Question 4 (p. 20). Definition of the regularized extremal envelope, relative type and the extremal inequality.
