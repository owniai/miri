# Proof `R-BTBK9VMM`

<!-- navigation -->
[Statement](../README.md) `R-BTBK9VMM` · [Q-WQIISVF2](../../../public-questions/green-functions-on-edges.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-J7EC66OV](../../abelian-surface-matrix-model/proofs/main.md) — Compute the allowed order along the kernel of addition from positive semidefiniteness.
<!-- /inputs -->

**Argument** First use the trivially valued field $\mathbf C$. On the elliptic square of the matrix criterion set $A=2P_1+P_2$ and $B=P_1+2P_2$. On $Y=\mathbf P_S(\mathcal O(A)\oplus\mathcal O(B))$ in the quotient convention let $L=\mathcal O_Y(1)$, ample since both summands are ample. Take $v=\operatorname{ord}_V$ on $V=p^{-1}(C)$, and $w_t=t\operatorname{ord}_F$ for the first coordinate divisor $F$.

The Green envelope $\phi_v$ is the supremum of $c_1(L)$-psh functions bounded by zero at $v$. As $v$ is divisorial, it has linear growth. Boucksom–Jonsson give continuity of the envelope and normalized measure $\delta_v$. For rational $t>0$ we claim $\phi_v(w_t)=\sup_{m,s\ne0}(v(s)-w_t(s))/m$, for $s\in H^0(Y,mL)$ and orders of zero divisors. The single-section functions $(\log|s|+v(s))/m$ give the lower bound. Denote this finite supremum by $R$. Approximate any competitor from above by a decreasing net of Fubini–Study maxima with rational line bundles $L_i$ and numerical classes tending to $c_1(L)$. Given rational $\epsilon>0$, $(1+\epsilon)L-L_i$ is eventually ample. Raise each section to a sufficiently divisible power and multiply by a section of the corresponding multiple of the difference nonvanishing at the generic points of both centres. This bounds the normalized difference of its values at $w_t,v$ by $(1+\epsilon)R$. Adding constants and taking maxima preserves the inequality. Pass to the decreasing limit, then let $\epsilon$ decrease to zero.

Write a section as $\sum_a s_a X_1^aX_2^{m-a}$. At a generic point of $C$ the lowest-order coefficients give a nonzero polynomial on the fibre, so $v(s)=\min_a\operatorname{ord}_C(s_a)$, while $w_t(s)=t\min_{s_a\ne0}a$. The term with smallest $a$ thus dominates the difference. For rational $x=a/m$, order at least $mr$ along $C$ requires the matrix $\operatorname{diag}(1+x,2-x)-r\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$ to be positive semidefinite. Its determinant is $(1+x)(2-x)-3r$. For smaller nonnegative rational $r$ the matrix is positive definite, so clearing denominators gives the desired section after multiplying by the canonical section of $mrC$. Consequently $\phi_v(w_t)=\max_{0\le x\le1}((2+x-x^2)/3-tx)$ by density. The maximizer is $\max(1-3t,0)/2$. Continuity gives the formula on the entire interval.

Gauss extension transports the normalized measure to the Dirac mass at the divisorial point $\sigma(v)$, and the pulled-back potential at $\sigma(w_t)$ equals $\phi_v(w_t)$. Blow up $F$ inside the special fibre of the trivial model. If $z$ cuts out $F$, the chart $\varpi=zu$ gives the edge of monomial valuations with weights $t,1-t$ on $z,u$. These are $\sigma(w_t)$ since substitution is invertible on monomial exponents. Next blow up the strict transform of $V$ in the special fibre. Locally this centre is $(u,y)$ with $y$ a parameter cutting out $V$ transverse to $F$. Normal crossings persist, the new vertex gives $\sigma(v)$, and the generic edge stratum is unchanged. The displayed profile is strictly quadratic on an open subinterval.

**Notes** The published question concerns real piecewise linearity on every dual complex. The two blowups locate a single complex on which this fails. No conclusion about factorization through a retraction is needed.

**References**

- [Question] [Boucksom–Jonsson, Question 81(i)](https://doi.org/10.5802/crmath.579) — in the published numbering.
- [Result] [Boucksom–Jonsson, §1.6, Definition 6.1, Theorems 6.2 and 9.2, Lemmas 6.5(iii) and 9.1](https://arxiv.org/abs/2304.00144v1) — for decreasing approximation, the regular Green envelope and transport under Gauss extension.
- [Comparison] [Jihao Liu, liuxiv 2612.0034v1, Theorem 1.1 and §4, pp. 2, 8–9](https://jihaoliu.org/abs/2612.0034/) — On a different projective bundle over an elliptic square, one divisorial mass gives $1-2\sqrt{t}+2t$ for $1/9<t<1/4$. Here the profile on the whole edge is a truncated quadratic.
- [Comparison] [Jihao Liu, liuxiv 2612.0042v1, Theorem 1.1, pp. 2, 22–24](https://jihaoliu.org/abs/2612.0042/) — For two fixed divisorial points on $\mathbf P^3$, masses $a,1-a$ give a strictly convex segment for all $0<a<1$ except one value. The two single-mass endpoints give rational PL potentials.
