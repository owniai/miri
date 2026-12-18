# Proof `R-VJAMNZPA`

<!-- navigation -->
[Statement](../README.md) `R-VJAMNZPA` · [T-BLHOZNHZ](../../../theory/section-growth-and-volume.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** First let $X$ be smooth projective of dimension $n$, and $H$ big and basepoint free. For every integral divisor $M$ and integer $p\ge1$ put $A_0=K_X+\lceil M/p\rceil+(n+1)H$. We prove $h^0(M)\le p^n h^0(A_0)$ by induction, starting with finite reduced sets. For a general $T\in|H|$, the restriction rank $b_j=h^0(M-jH)-h^0(M-(j+1)H)$ decreases with $j$, by multiplication by a section of $H$ avoiding the generic points of $T$. The ranks eventually vanish by intersection with $H^{n-1}$. Grouping in blocks of size $p$ gives $h^0(M)\le p\sum_{i\ge0}b_{ip}$.

For each nonempty $|M-ipH|$ resolve its base ideal and the support of the divisor representative, writing $\mu^*(M-ipH)=F+G$ with $G\ge0$ fixed and $F$ basepoint free. Use a fixed representative of $H$ here and choose the general $T$ after fixing these finitely many resolutions. Thus $T'=\mu^*T$ is smooth without exceptional components and transverse to all specified supports. In particular rounding $F/p$ commutes with restriction. Put $H'=\mu^*H$. For $n\ge2$, $T'$ is connected by duality and vanishing for $H'$, and $H'|_{T'}$ is big by its top intersection. For $n=1$ the slice is reduced and finite.

Removing $G$ preserves the original restriction rank since $G$ misses the generic points of $T'$. Induction bounds $b_{ip}$ by $p^{n-1}$ times the dimension of $K_{T'}+(\lceil F/p\rceil+nH')|_{T'}$. The latter sections lift to $K_Y+\lceil F/p\rceil+(n+1)H'$ on the resolution $Y$, by adjunction and Kawamata–Viehweg vanishing for $F/p+nH'$. Indeed this divisor is nef and big, and the rounding error has simple normal crossing support. Since $\lceil F/p\rceil\le\mu^*(\lceil M/p\rceil-iH)$, pushing rational top forms down embeds these global sections in $H^0(X,A_0-iH)$, as can be checked in codimension one. Vanishing of the image along $T$ implies vanishing upstairs along $T'$ by the generic isomorphism. Consequently

$$
b_{ip}\le p^{n-1}\big(h^0(A_0-iH)-h^0(A_0-(i+1)H)\big).
$$

Telescoping proves the assertion. Applying it to $M=pL$ and taking the volume limit gives $\operatorname{vol}(L)\le n!\,h^0(K_X+L+(n+1)H)$ for integral $L$.

Now let $X$ be normal. On a fixed projective resolution $\pi\colon Y\to X$, choose a very ample $J$ and let $R$ be the reduced support of $\pi^*D$. The integral divisor $L_m=\lfloor m\pi^*D\rfloor+\pi^*P+R$ dominates $\pi^*(mD+P)$. Apply the last inequality to $L_m$ using $J$. Pushing sections down as rational functions bounds the dimension by $h^0(X,\lfloor mD\rfloor+A)$ whenever $A-P-\pi_*(K_Y+R+(n+1)J)$ is linearly equivalent to an effective Weil divisor. Such a twist is independent of $m$.

Conversely set $F=\lfloor mD\rfloor+A$. At a smooth point take sections $s_0,\ldots,s_n$ of $P$ with $s_0$ a unit and $s_i/s_0$ regular parameters. Choose a basis $f_j$ of $H^0(F)$ with distinct lowest monomials in a fixed local monomial order, using a frame at this point. For $|\alpha|<q$ the sections $f_j^q s_0^{q-|\alpha|}\prod_{i=1}^n s_i^{\alpha_i}$ of $q(F+P)$ are independent. The initial exponents modulo $q$ recover $\alpha$, and then recover $j$. They lie in $H^0(\lfloor q(mD+A+P)\rfloor)$. Counting $\binom{q+n-1}n$ monomials per basis element and passing to the volume limit gives $h^0(F)\le\operatorname{vol}(mD+A+P)$. Choose $a\ge1$ with $aP-A-P$ ample. The difference $a(mD+P)-(mD+A+P)$ is pseudoeffective, so monotonicity and homogeneity give $C=a^n$.

**Notes** Theorem 2.2 on p. 10 applies on a smooth projective variety for integral $L$ and effective rational SNC boundary $\Delta$ with $L-\Delta$ nef and big. Here $L=\lceil F/p\rceil+nH'$ and $\Delta=\lceil F/p\rceil-F/p$. Its round-down is zero. Theorem 3.3 concerns the adjoint ideal sequence and is unnecessary. Only a rank inequality is used after pushforward. Round-down on the normal base is interpreted as a Weil sheaf.

**References**

- [Lazarsfeld, A Short Course on Multiplier Ideals, Theorem 2.2](https://arxiv.org/abs/0901.0651v1) — gives the rounded Kawamata–Viehweg vanishing used on the resolution.
- [Comparison] [Jihao Liu, liuxiv 2611.0013v1, (3.4), Theorem 4.1 and §5, pp. 5–7](https://jihaoliu.org/abs/2611.0013/) — Theorem 4.1 applied to $\pi^*D/(n+1)$ with $B$ ample Cartier and $(n+1)B-\pi^*P$ ample yields, by homogeneity and (3.4), the lower coefficient $(n+1)^{-n}$ after enlarging the fixed twist. Section 5 uses the Choi–Park upper bound. Here grouping restriction ranks into blocks and telescoping gives $1/n!$.
- [Comparison] [Choi–Park, Lemma 3.3, pp. 10–11](https://arxiv.org/abs/2111.00934v1) — The upper bound also follows from their estimate on a resolution. Pull sections back to the resolution, enlarge the fixed twist there to a sufficiently positive divisor $B$ and apply the lemma. A sufficiently large multiple of the pullback of $P$ dominates twice $B$ in the pseudoeffective order, so monotonicity, homogeneity and birational invariance give the upper bound downstairs.
