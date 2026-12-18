# Proof `R-XUROWRET`

<!-- navigation -->
[Statement](../README.md) `R-XUROWRET` · [Q-ELV4IUAS](../../../public-questions/extremal-rays-in-a-ball.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-LXCDW2R3](../../simultaneous-dirichlet-approximation/proofs/main.md) — Apply the quotient estimate at arbitrarily negative levels and exhaust the finite locus.
<!-- /inputs -->

**Argument** A ray is extreme if every decomposition $u=v+w$ into nonpositive psh summands is proportional. If $u\in\mathcal F$, then $u\le v,w\le0$ gives $v,w\in\mathcal F$. Indeed take decreasing $\mathcal E_0$ approximants $u_j$ and use $\max(v,u_j)$ and $\max(w,u_j)$. Comparison bounds their masses by those of $u_j$. This follows by first comparing with the larger function multiplied by $a<1$ and shifted by $-\epsilon$, then letting $\epsilon\downarrow0$ and $a\uparrow1$.

By locality, on $\{u>-m\}$ the measure of $u$ agrees with that of the bounded truncation $\max(u,-m)$. Bounded psh measures charge no pluripolar sets. Therefore if the entire measure is carried by a pluripolar set, it is carried by $\{u=-\infty\}$. For every integer $m>0$ the quotient estimate with $b=-m$ gives zero gradient of $v/u$ almost everywhere on $\{u>-m\}$. Their union has full Lebesgue measure. Connectedness gives $v/u=c$ almost everywhere with $0\le c\le1$. Uniqueness of psh representatives gives $v=cu$, $w=(1-c)u$ everywhere.

In the ball this covers any point mass. For a solution in the local Cegrell domain with ordinary boundary limit zero, all deep truncations agree with $u$ on a fixed boundary collar, where the measure vanishes. They belong to $\mathcal E_0$ and their total masses tend to one by decreasing continuity on the remaining compact set. Hence $u\in\mathcal F$. In dimension one the two Riesz measures are nonnegative multiples of the given point mass and the zero boundary condition eliminates the harmonic remainders.

**Notes** The Dirichlet assertion uses the local decreasing extension of the Monge–Ampère operator. The polar strengthening needs dimension at least two, since the sum of Green potentials at distinct poles in the disc is decomposable.

**References**

- [Question] [Rashkovskii, conjecture at the end of §4](https://arxiv.org/abs/1111.2229v2) — Single-point Dirichlet problem in the ball.
- [Cegrell (2004), Corollary 3.4, Theorems 4.2 and 4.5, Definition 4.6 and Proposition 5.1](https://www.numdam.org/item/AIF_2004__54_1_159_0.pdf) — Integration by parts, decreasing continuity and the finite-mass class.
