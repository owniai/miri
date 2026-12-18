# Maximal tropical valuations and torus quotients `R-P3TZHY58`

<!-- navigation -->
[Q-42QKLEPV](../../public-questions/tropical-valuations.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Work over an algebraically closed field of characteristic zero. Let $(X,D)$ be projective lc with $K_X+D\sim_{\mathbb Q}0$ and $D=\Delta+B_0$ for a klt pair $(X,\Delta)$ and an effective ample $\mathbb Q$-Cartier divisor $B_0$, with rational boundaries. Write $U=X\setminus\operatorname{Supp} B_0$, $A=k[U]$. Order the tropical valuations, meaning real lc places of $(X,D)$ including zero, by their values on $A\setminus\{0\}$. A finite set of tests isolates $v$ if a tropical valuation dominating $v$ on those functions must equal $v$.

The pointwise weighted mean of any finite nonempty list of tropical valuations with probability weights has a nonempty contractible set of tropical dominators. Every maximal tropical valuation has finitely generated initial algebra on $A$, equivalently on the section ring of a divisible multiple of $B_0$, in the following cases.

- The dimension is at most two.
- An effective split torus acts on $(X,\Delta,B_0)$ with complexity at most two, meaning $\dim X-\dim T\le2$.

There is also a criterion at an individual maximal $v$, regardless of symmetry. In any lc monomial chart through $v$ consider a nonconstant straight ray $v_t$ starting there. Write $d(f)=\partial_{0+}v_t(f)$. Finite generation at $v$ is equivalent to the absence, across all incident charts, of a ray with $d\ge0$ on $A\setminus\{0\}$. In particular a counterexample in dimension $n$ must have such a ray, and for **every** such ray the second-degree-zero part of $\operatorname{gr}_{(v,d)} A$ must have transcendence degree at most $n-2$.

In fact in arbitrary complexity the torus quotient constructed below has the same form, possibly with fractional boundary. Maximality and finite isolation are equivalent upstairs and downstairs under restriction, also for common finite tests on a family. More generally, on a bounded rational polyhedral family whose rational points are maximal, every member with finitely generated initials is maximal. Here rationality is in lc monomial charts and the family is closed. Liu's affine log Calabi–Yau setting is the case of reduced $D$, where $\operatorname{Supp} B_0=D$ since $\Delta$ is klt. Here one may take any effective torus action on the open variety. Thus Liu's Conjecture 6.3 holds for actions of complexity at most two.

In Liu's reduced setting the conjecture holds in every dimension $n\ge2$ if $\operatorname{rank}(A^*/k^*)\ge n-1$. This also holds in the fractional setting if every component of $B_0$ has coefficient one in $D$. No condition on initials or torus action is needed in this case.

In Liu's reduced setting, positivity on some regular function, maximality and specialness are equivalent for nonzero tropical valuations on a surface. In every dimension the conjecture passes to products and descends along finite surjective maps of normal affine varieties étale in codimension one over the affine open. Under such a map a tropical valuation is maximal exactly when it has a unique extension and that extension is maximal.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
