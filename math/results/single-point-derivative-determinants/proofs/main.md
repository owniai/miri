# Proof `R-BJPL3NT2`

<!-- navigation -->
[Statement](../README.md) `R-BJPL3NT2` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-JVTH2G3M](../../lattice-rank-bound/proofs/main.md) — Use the common bracket-closed lattice and its projected colengths.
<!-- /inputs -->

**Argument** Choose $n$ letters in $\mathcal H$ projecting to a basis of $\Lambda_i$. They are holomorphic vector fields tangent to $E$ near a general point. Compose their flows with times $y\in\mathbb C^n$, writing $\psi_y(z)$ for the result at starting point $z$. At $y=0$ the Jacobian of $y\mapsto x_i(\psi_y(z))$ has order $d_i$ along $E$. In particular the word rows have full rank. Otherwise some nonzero rational column $p$ annihilates them, so for general $z$ the section with coefficients $p(z)$ has zero Taylor series in $y$ at a point where the map is locally invertible. Here letters from $\mathcal H$ expand into basis letters with regular coefficients, possibly producing shorter words.

Apply Smith form to each finitely generated row module. There is a basis $(p_{rl})_l$ over $R$ with $v(L^{(r)}_{i,w}p_{rl})\ge m_{rl}$ for every $w$ and $\sum_l m_{rl}=h_{ir}$. Restrict all bases to the same smooth algebraic curve $C'$ transverse to $E$ at a general point $o$, with parameter $t$. Shrink it so the bases are regular and denote their divisors on $C'\times X$ by $G_{rl}$. In the map $\Psi:(t,y)\longmapsto (t,x_i(\psi_y(z(t))))\in C'\times Z$
the columns are frozen at $z(t)$. Along $F=\{t=0\}$,

$$
\operatorname{ord}_F\operatorname{Jac}\Psi\le d_i,\quad
\operatorname{ord}_F\Psi^*(C'\times B)=B_i,\quad
\operatorname{ord}_F\Psi^*\widetilde G_{rl}\ge m_{rl} ,
$$

where tildes denote pullback to $C'\times Z$. The first assertion follows at $y=0$. The second holds componentwise since the flows preserve $E$ and the pulled back unit factors stay units near $(0,0)$. For the last assertion, expand in the flow times. The word inequalities show that every Taylor coefficient is divisible by $t^{m_{rl}}$. This gives divisibility of the germ, since all the fields, frames and columns are regular on a common neighborhood.

Put $G_*=\sum_{r:i\in I_r}(c_r/N_r)\sum_l G_{rl}$. For rational $\lambda>0$ with $\lambda a<1$ the pair $(X,\Delta+\lambda G_*|_o)$ is lc by definition, completing missing systems arbitrarily and dropping their effective divisors. Inversion of adjunction (Kawakita) gives log canonicity of
$(C'\times X,\{o\}\times X+C'\times\Delta+\lambda G_*)$ near the special fiber. Pull back crepantly to $C'\times Z$ only after this step, since $B$ may have negative coefficients.

For the resulting boundary $\Theta$, $\operatorname{ord}_F\Psi^*\Theta\le1+\operatorname{ord}_F\operatorname{Jac}\Psi$. Indeed lift to a log resolution near a general point of $F$, where successive blowup ideals become principal. In normal crossing coordinates with positive pulled-back orders $b_j$, the Jacobian order is at least $\sum b_j-1$ since only one differential can use the normal parameter. The coefficients are at most one, so the chain rule gives the inequality downstairs. Hence $\lambda\sum_{r:i\in I_r}c_rh_{ir}/N_r\le d_i-B_i$. Take $\lambda\uparrow1/a$, allowing infinity.

**Notes** The special fibre is normal and the boundary on the product effective. Inversion after the crepant pullback would be unjustified because coefficients there can be negative.

**References**

- [Kawakita, Theorem](https://arxiv.org/abs/math/0511254v2) — log canonicity along the special fibre via the different.
- [Comparison] [Jihao Liu, liuxiv 2612.0046v1, Proposition 4.1, Lemma 4.3 and proof of Proposition 6.5, (6.10)–(6.12), pp. 13–17, 27–28](https://jihaoliu.org/abs/2612.0046/) — A moving basis from elementary divisors and inversion of adjunction on the special fibre give an order bound on arc cylinders for one anticanonical system. Here we freeze the columns along a transverse curve and expand in flow times for several systems on a pair.
