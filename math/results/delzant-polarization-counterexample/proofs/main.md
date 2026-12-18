# Proof `R-BNV2YL7C`

<!-- navigation -->
[Statement](../README.md) `R-BNV2YL7C` · [Q-T52E6SCI](../../../public-questions/delzant-polarizations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** For any integer $a\ge30$ let $P$ be given by $|y|\le6$ and $|x|\le h(y)=\min(a+12,a+13-|y|,a+15-2|y|,a+18-3|y|)$. The breakpoints on the upper right are at heights $1,2,3$, all with integral coordinates. The primitive directions starting with the top edge are $(1,0),(3,-1),(2,-1),(1,-1),(0,-1)$. Consecutive determinants are $-1$, and reflection supplies the other vertices. Thus the polygon is Delzant with the same fan for all $a$, while its area strictly increases. Central symmetry gives zero barycentre for area and for $P\cap k^{-1}\mathbf Z^2$.

By Ono, Chow semistability would require the discrete average of $f=|x|$ at level $k$ to dominate its area average. Indeed cutting at $x=0$ gives two integral polygons. On each half $-f$ is affine and agrees with the upper concave envelope of its samples, so the level-$k$ criterion applies.

Set $A=\int_0^6 h=6a+47$ and $I=\frac12\int_0^6 h^2=3a^2+47a+1373/6$ by integration on the four linear pieces. The area average is $I/A$. On row $j$, $-6k\le j\le6k$, put $m_j=kh(j/k)$. Its $2m_j+1$ points contribute $m_j(m_j+1)/k$ to the sum of $f$. The trapezoid rule is exact for $h$ and overestimates the integral of $h^2$ by $s^2/(6k^3)$ per step of slope $s$. Since $\int_{-6}^6(h')^2=64$, restoring the full endpoint weights gives

$$
\sum m_j=2Ak^2+ak,\qquad \sum m_j^2=4Ik^3+a^2k^2+32k/3 .
$$

Write $u=a-30$ and denote the total number of sample points by $N_k=4Ak^2+2(a+6)k+1$. Subtracting the area average from the discrete average and multiplying by $AN_k$ yields

$$
-\big(11u^2+1661u/3+5038\big)(k-1)-8u^2-929u/3-291/2<0.
$$

This violates the necessary condition at every level.

**Notes** Ono v1 Theorem 1.1 fixes a level and requires $N_k\int g-|P|\sum g\ge0$ on the concave sample envelopes for diagonal torus semistability. Substitution of $g=-|x|$ gives precisely the sign used above. Full semistability would imply semistability for this subgroup. The question concerns general Delzant polarizations. These examples are not reflexive. Earlier symmetric unstable examples may already imply the negative answer.

**References**

- [Question] [Jin–Rubinstein, Problem 2.18](https://arxiv.org/abs/2406.18969v2) — for the exact question.
- [Ono, Theorem 1.1 and §2](https://arxiv.org/abs/1009.0087v1) — for the concave test and its sign.
