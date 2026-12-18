# Proof `R-WEE39D0U`

<!-- navigation -->
[Statement](../README.md) `R-WEE39D0U` · [Q-J97SG0XE](../../../public-questions/zhou-valuations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** First let $\pi:(Y,D)\to X$ be projective, $D=\sum E_i$. Choose a relatively very ample divisor $H$ and put $\mathcal L=\mathcal O_Y(H-\pi^*\pi_*H)$. The pushforward divisor $\pi_*H$ is Cartier by regularity. The difference is exceptional, so $\mathfrak i=\pi_*\mathcal L$ is an ideal by normality and regularity of its sections in codimension one on $X$. Relative generation gives $\mathfrak i\mathcal O_Y=\mathcal L$ as fractional ideals. For every irreducible component $Z$ of every nonempty boundary intersection, including the individual $E_i$, let $\mathfrak j_Z=\pi_*(\mathcal L^m\mathcal I_Z)$, choosing $m$ so large that all these twists are relatively generated. Thus $u(\mathfrak j_Z)=mu(\mathfrak i)+u(\mathcal I_Z)$.

Set $a_i=A_X(E_i)$, positive integers, $\mathfrak q=\mathfrak i^{1+m\sum_i a_i}$ and $\mathfrak a=\mathfrak i\prod_i\mathfrak j_{E_i}^{a_i}$. For $P(u)=A_X(u)+u(\mathfrak q)$ the retraction formula gives

$$
P(u)-u(\mathfrak a)=A_X(u)-\sum_i a_i u(E_i)=A_X(u)-A_X(r_{Y,D}u)\ge0,
$$

with equality precisely on the monomial complex by Jonsson–Mustaţă, Corollary 5.4. If $v$ belongs to this complex and $w$ dominates $v$ just on $\mathfrak i$ and all $\mathfrak j_Z$, then $P(w)\ge w(\mathfrak a)\ge v(\mathfrak a)=P(v)$. Equality makes $w$ monomial with the same values on $\mathfrak i$ and $\mathfrak j_{E_i}$, hence the same weights. Taking $Z$ to be the closure of the center of $v$ gives $w(\mathcal I_Z)\ge v(\mathcal I_Z)>0$. Thus both centers are generic points of the same intersection component, so $w=v$.

Normalize $P(v)=1$. Testing by $v$ puts it in the defining set for Zhou valuations, since $v(\mathfrak a_\bullet(v))\ge1$. If $w\ge v$ is also in that set, the proof of Bao–Guan–Zhou, Lemma 3.1, gives a valuation $u\ge w$ with $P(u)\le1$. Indeed normalize a computing valuation for the ideals of $w$ to have asymptotic order one. For each ideal $\mathfrak b$, testing $\mathfrak b^k\subseteq\mathfrak a_{\lfloor kw(\mathfrak b)\rfloor}(w)$ and sending $k$ to infinity gives domination. The preceding equality test forces $u=v$, hence $w=v$.

For an arbitrary initial model, take a blowup of an ideal on $X$ dominating it by Stacks Project, Tag 081T. Resolve the product of this ideal with the ideal of the reduced image of its boundary by a projective log resolution. Invertibility of the product makes both factors invertible, so the resolution dominates the blowup and its boundary contains the inverse image of the original boundary. Retractions compose under domination. If a valuation is already monomial on the original model, the composite retraction fixes it. Neither step can increase discrepancy, so both must preserve it. The valuation lies on the new monomial complex, so the projective argument works for the whole original complex.

**Notes** The tests for irreducible intersection components distinguish different strata having the same weights. The argument needs only the existence of computing valuations in the cited criterion.

**References**

- [Question + Result + Comparison] [Bao–Guan–Zhou, Lemma 3.1, Definition 3.2 and Appendix A, Question A.1](https://arxiv.org/abs/2505.19451v4) — Maximality and domination by a valuation of bounded corrected discrepancy. Appendix A records Jonsson’s question and gives the two-dimensional case up to rescaling.
- [Jonsson–Mustaţă, 1011.3699v3, §4 and Corollary 5.4](https://arxiv.org/abs/1011.3699v3) — Retraction and its strict equality condition.
- [Stacks Project, Tag 081T](https://stacks.math.columbia.edu/tag/081T) — Domination of a proper birational model by a blowup.
