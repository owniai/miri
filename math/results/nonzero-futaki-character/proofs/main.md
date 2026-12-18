# Proof `R-1BGPYUF3`

<!-- navigation -->
[Statement](../README.md) `R-1BGPYUF3` · [Q-86JYXKZ0](../../../public-questions/centred-functional-comparison.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Write $V=a+b$, $t=-\log|z|^2$. The lift fixes the moment endpoints $-a,b$ and the reference probability has density comparable with $e^{-at_+-bt_-}$ in cylinder coordinates. Let $Q$ be the double integral of the logarithm of the inverse squared chordal distance. The natural reference is the smooth positive metric volume with the prescribed poles, and $\mu_u^1=e^{-u}\nu/\nu(e^{-u})$. The mean moment of the curvature probability is the midpoint of the two endpoints by integration in the radial coordinate, so Futaki is nonzero. The logarithmic Green kernel solves the one-dimensional potential equation after subtracting smooth curvature, whose kernel integral is bounded. Green's identity gives $E=VQ/2+O(1)$. Here $E$ is dual energy and $D$ is entropy against $\nu$.

Since the moment is at most $-a/2$ near zero and at most $b$ everywhere, every centred Gibbs density gives uniformly positive mass to a fixed closed cap away from zero. Condition it on this cap to get $\rho$. The cost relative to the Gibbs law is bounded. For $V/2<s<b$, the inverse chordal kernel of power $2s$ has bounded integral there uniformly in the other point, since $s+1-b<1$. Hence $sQ\le D+C$. Energy duality gives $\mathcal D_1(u)\ge D(\rho)-E(\rho)-D(\rho\Vert\mu_u^1)$, proving boundedness.

Take uniform cylinder laws on $[T,T+1]$ and $[-\sqrt T-1,-\sqrt T]$ with exact centring weights. The positive weight tends to $b/V$. Entropy is $abT/V+o(T)$ while positive-band self-interaction alone gives $Q\ge(b/V)^2T+o(T)$. Since $2a<b$, free energy tends to minus infinity.

**Notes** The counterexample uses the same lift and reference for both tests. It makes no assertion with vanishing Futaki character. It does not need the sharper endpoint inequalities.

**References**

- [Question + Comparison] [Andreasson–Berman–Svensson, §3.4, Lemma 3.12 and the following paragraph, p. 36](https://arxiv.org/abs/2511.16173v4) — The lemma proves the forward implication. The authors ask about the converse and already suggest it may fail in general.
