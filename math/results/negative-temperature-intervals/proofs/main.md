# Proof `R-QVFO2EEC`

<!-- navigation -->
[Statement](../README.md) `R-QVFO2EEC` · [Q-S2YXBNR4](../../../public-questions/negative-inverse-temperatures.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Parts** [R-QVFO2EEC.a](main.md#part-a), [R-QVFO2EEC.b](main.md#part-b), [R-QVFO2EEC.c](main.md#part-c), [R-QVFO2EEC.d](main.md#part-d)
<!-- /inputs -->

**Argument** Choose a smooth positive reference metric $h$ with curvature $\theta$ and write $h^\prime=he^{-w}$ in squared norms. Let $P_\theta w$ be the psh envelope. Write $\delta(L)=\inf_F A_X(F)/S_L(F)$ over primes above $X$, with $S_L$ the limiting degree-normalized expected order of a filtration-adapted basis.

With $dd^c=i\partial\bar\partial/(2\pi)$, put $\theta_u=\theta+dd^cu$, $V=\int_X\theta^n$, $\mathcal E(u)=\sum_{j=0}^n\int_X u\theta_u^j\wedge\theta^{n-j}/((n+1)V)$ for bounded $\theta$-psh $u$, extended by decreasing truncation. Write $\mathcal E^1$ for the class where it is finite, $\mathrm{MA}(u)=\langle\theta_u^n\rangle/V$ and $E(\rho)=\sup_{u\in\mathcal E^1}(\mathcal E(u)-\rho u)$ with $\rho u=\int u\,d\rho$.

Use $D_\nu(\rho)=\int\log(d\rho/d\nu)\,d\rho$ and $I_\beta(\rho)=D_\nu(\rho)+\beta(E(\rho)+\rho w-\mathcal E(P_\theta w))$ at finite entropy and $+\infty$ otherwise. First establish the reference bounds at all strict admissible temperatures, then change metric and test the opposite side. The final part draws the quantified conclusion.

**Notes** The source quantifies over an open interval. It does not require a large deviation assertion at the threshold. A probability rate function is obtained by subtracting the minimum of the displayed cost.

**References**

- [Question] [Berman, Conjecture 6.2, p. 35, arXiv:1609.05422v1](https://arxiv.org/abs/1609.05422v1) — the three open-interval assertions and the unnormalized empirical measures.
- [Comparison] [Berman, Theorem 2.1, p. 10](https://arxiv.org/abs/2112.04791v2) — The normalized empirical large deviation principle is known for log Fano varieties at positive inverse temperature.

## Part a

<!-- inputs -->
[Strict subcriticality at the reference metric](../README.md#part-a)

**Inputs**

- [R-YO63WHT5](../../divisorial-support-formula/proofs/main.md) — Determine both scalar support values.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Apply the ambient graph theorem.
<!-- /inputs -->

**Argument** Normalize $\nu$ to a probability and put $c=-\beta$. The divisorial formula gives $s(1)=1/\delta(L)$. Nonnegativity of $E$ gives $s(-1)=0$ since the limiting face is the convex hull of zero and the limiting ratios $E/D$. Positive homogeneity now gives $s(c)<1$. Apply the strict joint large deviation principle to $(\widehat\mu,h_k)$. Projecting its good graph cost to the first coordinate gives $D_{\nu/\nu(X)}+\beta E$. Restoring $\nu(X)^N$ subtracts $\log\nu(X)$ from the cost. The cost is finite at the normalized smooth volume and bounded below by a positive multiple of entropy minus a constant, so its minimum is finite and attained.

## Part b

<!-- inputs -->
[Change of metric](../README.md#part-b)

**Inputs**

- [R-QVFO2EEC.a](main.md#part-a) — Start with the two reference bounds.
- [R-QFO596LY](../../gram-determinants-and-dual-energy/proofs/main.md) — Compute the orthonormal basis change.
<!-- /inputs -->

**Argument** Let $G_{k,w,\nu}$ be the Gram matrix for $(h^\prime)^k,\nu$ in the reference basis. Changing basis multiplies the squared determinant by $(\det G_{k,w,\nu})^{-1}$. Thus $H_k^\prime/N=h_k+\widehat\mu w+(kN)^{-1}\log\det G_{k,w,\nu}$. Changing a smooth positive volume to another one changes the log determinant by $O(N)$ by uniform comparison. The Gram limit gives the uniform correction $\widehat\mu w-\mathcal E(P_\theta w)+o(1)$. The claimed bounds follow by bounded continuous tilting. On the compact empirical space, a finite partition by small oscillations of $\Phi$ gives the Laplace formula from the large deviation bounds.

The constant in the cost is fixed by orthonormality. If the curvature is indefinite the mixed integral need not give this constant. On $\mathbb P^1$ of volume one take $\theta+dd^c p=f\theta$ for a smooth probability density vanishing on a disc $U$. For $w=p+g$, $0\ne g\in C_c^\infty(U)$ nonnegative, the maximum principle gives $P_\theta w=p$. Thus $\int w\theta+\frac12\int w\,dd^c w-\mathcal E(P_\theta w)=-\frac12\int dg\wedge d^cg<0$.

## Part c

<!-- inputs -->
[Failure below the threshold](../README.md#part-c)

**Inputs**

- [R-YO63WHT5](../../divisorial-support-formula/proofs/main.md) — Identify the supercritical direction.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Use the divergent half of the joint comparison.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Preserve energy under smooth approximation on entropy sublevels.
<!-- /inputs -->

**Argument** The support at $c=-\beta$ exceeds one. The divergent case of the unrestricted graph estimate gives eventual infinite mass and unboundedness of the cost on finite-entropy laws. At each fixed degree the metric factor is bounded above and below by positive constants and the basis change contributes a finite positive multiplier. In the cost the metric correction is bounded. To obtain smooth positive test laws, apply the heat semigroup of the reference Kähler metric to each finite-entropy test law. Entropy relative to its volume converges by contraction and lower semicontinuity, hence also relative to $\nu$ by the smooth density ratio. Energy converges by continuity on entropy sublevels. Choosing the time separately for each test gives unboundedness on smooth positive laws.

## Part d

<!-- inputs -->
[The quantified open interval](../README.md#part-d)

**Inputs**

- [R-QVFO2EEC.b](main.md#part-b) — Use the result at every temperature on the admissible side.
- [R-QVFO2EEC.c](main.md#part-c) — Choose one counterexample temperature if the interval crosses the cutoff.
<!-- /inputs -->

**Argument** If $\beta_0\ge-\delta(L)$, every $\beta>\beta_0$ satisfies the strict bounds for arbitrary smooth data. If $\beta_0<-\delta(L)$, choose a single $\beta$ strictly between them. Its masses are eventually infinite and the cost is unbounded below. In particular the family is outside the finite-measure large deviation assertion. This one temperature violates each universal claim.
