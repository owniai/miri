# Proof `R-XLANI8IY`

<!-- navigation -->
[Statement](../README.md) `R-XLANI8IY` · [A-CYVK4VP4](../../../applications/uniform-projective-space-estimate.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HS5BF6ZA](../../transversal-basis-minimax/proofs/main.md) — Apply the pivot norm in the Taylor filtration.
- [R-JVTH2G3M](../../lattice-rank-bound/proofs/main.md) — Compute the total codimension in the full lattice before optimizing it.
<!-- /inputs -->

**Argument** On a common affine chart the determinant is $F=\det(x_i^\alpha)_{i,|\alpha|\le d}$. At a general configuration in a hyperplane, the first $n$ points determine it. By an invertible affine change depending on those points, arrange that the hyperplane is the last coordinate hyperplane. This multiplies the determinant by a unit. The last coordinates of the remaining $N-n$ points are transverse parameters. The determinant is homogeneous of degree $kN$ in them, by summing the last exponents over all monomials, using symmetry of the $n+1$ homogeneous variables. It is nonzero since evaluation spans the dual. The smooth center thus gives the upper bound.

*Permutation-invariant valuations.*

For $P=D/k\sim_{\mathbb Q}-K_Y$ and $c=\operatorname{lct}(Y;P)<1$, one can approximate $c$ by $A_Y(v)/v(P)$ for permutation-invariant prime divisors. Indeed for rational $b\uparrow c$ the log Fano pair $(Y,bP)$ has stability threshold tending to zero, by testing on a divisor computing $c$, with polarization $(1-b)(-K_Y)$. Thus Zhuang, Theorem 4.1, gives divisors $v_b$ invariant under the automorphism group of the pair with
$(A_Y(v_b)-b v_b(P))/((1-b)S_{-K_Y}(v_b))\to0$.
The bound $S_{-K_Y}(v)\le A_Y(v)/\alpha(Y,-K_Y)$ follows from the maximal order bound for the alpha invariant (Blum–Jonsson). Positivity for this fixed $Y$ gives the approximation. No estimate for alpha uniform in dimension is needed.

*Taylor coefficients.*

Fix such an invariant valuation $v$. Choose a common affine chart containing every point of the generic configuration at its center, so the coordinates are integral. Use $R,K,t,\kappa,\mathcal L$ as in the logarithmic lattice construction. Let $T_s$ be the reduction of $(t^{-\lfloor s\rfloor}\mathcal L)\cap R^{nN}$ in the ambient coordinate lattice, and write $a_s=nN-\dim T_s$. By the logarithmic Jacobian and Smith form $\int_0^\infty a_s\,ds=A_Y(v)$. Let $V$ now be the space of polynomials over $K$ of degree at most $d$ in $n$ variables. Let $L_{i\alpha}(p)$ denote the coefficient of $y^\alpha$ in $p(x_i+y)$. Minimize over all $N$ rows, allowing repeated labels,

$$
h(s)=\min_I\left(v\det(L_{i\alpha})_{(i,\alpha)\in I}+s\sum_{(i,\alpha)\in I}|\alpha|\right).
$$

Then $h(0)=0$ by taking an entire Taylor system at one point and $h(+\infty)=v(F)$.

For irrational $s>0$ and $j\ge0$, let $U_j$ be the tuples of degree $j$ forms over $\kappa$ obtained by reducing the degree $j$ Taylor coefficients of $p$ with $v(L_{i\alpha}(p))+s|\alpha|\ge sj$ for all $i,\alpha$. Apply the weighted pivot identity with no label weights. The dual columns corresponding to pivots of degree $j$ in a minimizing basis reduce to a basis of $U_j$. Indeed, $v(b_l)+s j_l=sj$ is possible only when $j_l=j$ and $v(b_l)=0$, and the pivot coordinates then reduce to distinct unit vectors. Hence $\sum_j\dim U_j=N$ and $M=h'(s)=\sum_j j\dim U_j$. The dimension identity applies to every subspace using minors of its dimension. By invariance of $v$, each $U_j$ is stable under the semilinear permutation action on labels and residue field.

*Differentiation and the dimension estimate.*

Differentiating polynomials along a lift of $b\in\kappa^n$ gives common directional derivatives $U_j\to U_{j-1}$. For $\tau\in T_s$ choose $\eta=t^{-\lfloor s\rfloor}\xi$ with $\xi\in\mathcal L$ and $\eta x_i$ integral lifting $\tau_i$. Then

$$
L_{i\alpha}(-\eta_{\mathrm{coef}}p)=
 \sum_a(\alpha_a+1)(\eta x_{ia})L_{i,\alpha+\mathbf e_a}(p)-\eta(L_{i\alpha}(p)).
$$

The left side uses coefficient differentiation. Since $\lfloor s\rfloor<s$, the last term disappears on reduction, giving differentiation along $\tau$ as well.

For $f\in U_j$ and $b\in\kappa^n$, $j>0$, the map $\tau\mapsto(df_i(b)\tau_i)_i$ on $T_s$ factors through each $U_l$ with $0\le l<j$. Differentiate in direction $\tau$, then $j-1-l$ times in the common direction $b$, then evaluate at $b$. This gives the map up to a nonzero factorial. Its rank is at most $N/j$. If $U_j\ne0$, every component projection is nonzero by semilinear symmetry. Generic $f,b$ have all $df_i(b)\ne0$ by intersection of finitely many nonempty Zariski open sets. Hence $\dim U_0\ge N-a_s$ by considering the rank on the full ambient space first.

Fix $r\ge1$ and let $E_i$ be the span of all $df_i(b)$ for $f\in U_r$. The dimension $p$ is independent of $i$. Stacking $p$ generic choices gives rank $pN$ on the ambient space and at most $pN/r$ on $T_s$, whence $a_s\ge pN(1-1/r)$. For $j\ge r$ all components of $U_j$ lie in $\operatorname{Sym}^j E_i$. Indeed a derivative in a direction annihilating $E_i$ vanishes after every $j-r$ further common derivatives, hence vanishes by homogeneity.

Choose a common $p$-plane over $\mathbb C$ pairing nondegenerately with all $E_i$ by the same open-set argument and Zariski density. For $l\ge r$ the polynomials of total degree less than $l$ along this plane contribute no reductions in degrees $j\ge l$. Indeed translation preserves that restriction, and a form in $\operatorname{Sym}^j E_i$ is determined by its restriction to this plane. The subspace dimension identity thus gives

$$
\sum_{j\ge l}\dim U_j
 \le\#\{\alpha:|\alpha|\le d,\quad\alpha_1+\cdots+\alpha_p\ge l\}
$$

in adapted coordinates. The first $r-1$ tails are bounded by $\min(N,a_s)$ since $\dim U_0\ge N-a_s$. Thus by monomial symmetry, for $x=a_s/N$ and $r\ge2$ we have $M/N\le pk+(r-1)\min(1,x)$ with $p\le x+x/(r-1)$. For an integer $l>x-1$ take $r-1=\lfloor x/(l+1-x)\rfloor+1$, so $p\le l$. Write $x=m+u$, $m=\lfloor x\rfloor$, $0\le u<1$. Average the estimates for $l=m,m+1$ with weights $1-u,u$. This gives
$M/N\le kx+\min(1,x)\big(1+x+ux/(2-u)\big)\le (k+3)x$.
Integration gives $v(D)\le(k+3)A_Y(v)$. The invariant approximation finishes the proof.

**Notes** Fix $n,k$ and take the perturbation to the threshold. The perturbed pair is then unstable. No uniform alpha estimate in dimension is needed.

**References**

- [Zhuang, Theorem 4.1](https://arxiv.org/abs/2004.09413v3) — invariant divisors for unstable pairs.
- [Blum–Jonsson, §4](https://arxiv.org/abs/1706.04548v2) — bound maximal order via alpha.
- [Comparison] [Andreasson–Berman–Svensson, Proposition 2.8, p. 16](https://arxiv.org/abs/2511.16173v4) — On $\mathbb P^1$ the upper bound is the exact threshold for every $N\ge2$.
