# Proof `R-QJOC2GXO`

<!-- navigation -->
[Statement](../README.md) `R-QJOC2GXO` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Use fixed continuous bundle metrics. For the passage from $r-1$ to $r>\max n_i$, call all labels except a chosen new label old. Restrict a divisorial valuation $w$ to the old labels. Its restriction $v$ is trivial or divisorial up to scaling by the relative residue transcendence degree bound and Abhyankar's inequality. For varying bases $p_i=C_i s_i$ over the old function field,
$A(w)-A(v)\ge\delta\sum_i(a_i/n_i)(\sum_j w(p_{ij})-v(\det C_i))$.
Rescale rows to be primitive over the valuation ring. If the reductions are dependent, replace a row of least value in a dependence by the lifted relation, then divide out the common uniformizer. This does not decrease the expression in parentheses, but it decreases the order of the determinant. Once the reductions are bases, lift log canonicity with coefficient $t<\delta$ from a general closed fibre by inversion of adjunction along a smooth coordinate flag. Keeping the extracting divisor with coefficient one subtracts exactly $A(v)$ when returning to the original pair. For trivial restriction work over a general smooth point. Let $t$ increase to $\delta$.

Use interpolation bases on $n_i$ old labels. By Cramer's rule, the expression in parentheses is the sum of the determinant orders over all replacements of one old label by the new label, minus $(n_i-1)$ times the original order. Indeed the interpolation matrix is the inverse of the old evaluation matrix. Subtracting its determinant order restores one copy of the original order after the $n_i$ copies subtracted for the denominators. Uniform averaging over the new label and the old subsets leaves one mean order, since every replaced subset and every original subset has the same uniform distribution. Deletion preserves fraction $(r-1)/r$ of the total weighted order, giving $r\gamma_r\ge(r-1)\gamma_{r-1}+\delta$ by adding the interpolation bound to the old discrepancy estimate before averaging. The product blowup of an extracting divisor with separately adapted bases for the same valuation gives the upper bound, as discrepancy multiplies by $r$ and each determinant order is at least the sum of the adapted orders.

The iid mean is independent of $r$ by symmetry. For $t<\delta$ positive the recursion allows us to choose a fixed $m$ with $t<\gamma_m$. Then $D_\nu-tM=m^{-1}D(\rho^m\Vert e^{mtH_m}\nu^m)$. Conversely, concentrating on a transverse annulus of squared radius $e^{-R}$ costs $RA(v)+O(1)$ in entropy and gains at least $R$ times the weighted basis order up to bounded error.

For the empirical upper bound, condition on a shrinking empirical ball. By exchangeability and monotonicity of conditional entropy increments, the log mass per point is at most the negative of the relative entropy of the $m$-point marginal with respect to the same tilted block, divided by $m$. Indeed the conditioned law is symmetric, its divergence per label against the product reference dominates that of the first $m$ labels by the chain rule, and its expected $H_r$ equals their expected $H_m$. The tilted block entropy is their difference with the energy weighted by $t$. Infinite expectations are avoided by first using a slightly larger integrable exponent at the same block size and at every larger size. The conditional marginal converges to the product law by sampling without replacement. Lower semicontinuity applies since the tilted block is finite and has a higher moment.

For the lower bound sample iid from a finite-entropy target. For a bounded truncation of each determinant kernel only intersecting label subsets contribute covariance, an $O(1/r)$ fraction. The kernels are bounded below, so sending truncations to infinity and using the likelihood law of large numbers gives the open lower bound. The higher block moment bounds entropy sublevels of the rate, making the finite-entropy convention consistent with lower semicontinuity.

**Notes** The determinant correction is indispensable for degenerating interpolation bases. Fix block size before the particle limit. Base points are allowed. No endpoint LDP follows.

**References**

- [Kawakita, main theorem](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along a reduced divisor with effective boundary.
- [Method + Comparison] [Fujita–Odaka, Definition 2.4 and Theorem 2.5, pp. 7–8](https://arxiv.org/abs/1602.01305v2) — For one complete anticanonical system the bound along the diagonal also bounds the global threshold. The same product centre tests all the subsets here.
