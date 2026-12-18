# Proof `R-WYFDVUYB`

<!-- navigation -->
[Statement](../README.md) `R-WYFDVUYB` · [Q-WPTFDNDS](../../../public-questions/additivity-of-relative-type.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-7XTG5E1I](../../logarithmic-mass-of-a-finite-map/proofs/main.md) — Use the two plane maps to normalize the mass of the logarithmic models and obtain maximality for the auxiliary weights.
- [R-RUT3CM4O](../../decreasing-truncations-on-moving-shells/proofs/main.md) — Use the decreasing truncations and their summable errors for the two sublevel inclusions, then the Poisson bound in the auxiliary coordinates.
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$. Write $\tau_\varphi=(dd^c\varphi)^n(\{0\})$, $\nu(g,\varphi)=(dd^cg\wedge(dd^c\varphi)^{n-1})(\{0\})$ and $L(g)=\nu(g,\varphi)/\tau_\varphi$. The type $\sigma(g,\varphi)$ is $\liminf_{z\to0}g(z)/\varphi(z)$. For an isolated maximal weight it equals the best coefficient in $g\le c\varphi+O(1)$. Flatness means $\sigma=L$ for every psh germ.

In the unit bidisc start with $0<\epsilon_1<1/4$. Use $d_j=j+3$, $D_j=\prod_{i\le j}d_i$, $P_0=y$, $P_j=P_{j-1}^{d_j}/2+\epsilon_jxy$, $R_j=P_j/y$ and
$q_j=\max(\log|x|,D_j^{-1}\log|P_j|)$.
Since $P_j(0,y)$ is a nonzero multiple of $y^{D_j}$, the degree of $(x^{D_j},P_j)$ is $D_j^2$ and the finite-map formula gives mass one for $q_j$ and maximality off zero. Put $l_j=D_j-1$ and $w_j=\max(\log|x|,l_j^{-1}\log|R_j|)$. In coordinates $(y,R_j)$, valid since $\partial_xR_j(0)=\epsilon_j$, the ideal $(x^{l_j},R_j)$ equals $(y^{l_j^2},R_j)$ by restriction to $R_j=0$. Thus $w_j$ differs by at most $C_j$ from $b_j=\max(l_j\log|y|,l_j^{-1}\log|R_j|)$.

Write $b_j=\max_i a_i^{-1}\log|\zeta_i|$ for $\zeta=(y,R_j)$, $a_1=1/l_j$, $a_2=l_j$. Set $\eta_j=1/(j+10)$ and choose $T_j$ after fixing stage $j$ as in the moving-shell estimates, with the closed sublevels of $q_j,w_j,b_j$ at depth $\eta_jT_j$ in the comparison chart. Both polynomial pairs have only zero over zero even on the closed bidisc. Then choose $0<\epsilon_{j+1}\le e^{-3D_{j+1}T_j}/4$. In the maximum for $\exp(D_{j+1}q_j)$, $|P_j|^{d_{j+1}}$ is replaced by $|P_j^{d_{j+1}}/2+\epsilon_{j+1}xy|$ and $|x|^{D_{j+1}}$ is unchanged. Thus $\max(q_j,-3T_j)$ decreases to an isolated maximal weight $u$ of mass one.

We compare the sublevels at two different depths. We have $q_j\le(1-1/D_j)w_j$ because $P_j=yR_j$. For $t_j/T_j\to1$ we combine this bound with $u\le\max(q_j,-3T_j)$ to obtain $\{w_j<-t_j\}\subset\{u<-(1-1/D_j)t_j\}$.

For the opposite inclusion we use the preceding depth $T=T_{j-1}$. The condition $u<-T$ gives $q_{j-1}<-T+1$ since the error tail is eventually below one. We have $|R_i|\le1$ inductively, so

$$
|R_j|\le\tfrac12|P_{j-1}|^{d_j-1}|R_{j-1}|+\epsilon_j|x|<e^{-(D_j-D_{j-1})(T-1)}.
$$

Since $|x|<e^{-T+1}$, this gives $\{u<-T\}\subset\{w_j<-s_j\}$ with $s_j=(D_j-D_{j-1})(T-1)/l_j\sim T$.

Fix a nonpositive psh germ $g$ and put $M_v(t)=\sup_{\{v<-t\}}g$ on deep local sublevels. Each $w_j$ is maximal off zero by the finite-map formula for $(x^{l_j},R_j)$. Use a fixed ball in the domain of $g$. A common starting depth $s_0>0$ suffices for relatively compact local sublevels since $q_j$ converges uniformly on its boundary and $w_j\ge q_j/(1-1/D_j)$. For maximal $v$, interpolation between levels gives convexity of $M_v$ and $-M_v(t)/t\to\sigma(g,v)$. Put $\alpha_j=1-1/D_j$. For $s_0<s_j<t_j$, the inclusions and convexity give

$$
\frac{-M_u(\alpha_j t_j)}{t_j}\le\frac{-M_{w_j}(t_j)}{t_j}
\le\frac{-M_{w_j}(s_j)}{s_j-s_0}\le\frac{-M_u(T)}{s_j-s_0},
$$

using $M_{w_j}(s_0)\le0$. Both ends tend to $\sigma(g,u)$.

Let $F_j(t)$ be the angular average of $-g$ on $|\zeta_i|=e^{-a_i t}$. Put $r=\exp(-\eta_j T_j\min a_i)\to0$. At depth $T_j$ the torus for $b_j$ lies in the $w_j$ sublevel of depth $(1-\eta_j)T_j$. The $w_j$ sublevel at depth $(1+2\eta_j)T_j$ lies in the smaller polydisc of depth $(1+\eta_j)T_j$. The moving-shell Poisson bound therefore gives
$-M_{w_j}((1-\eta_j)T_j)\le F_j(T_j)\le ((1+r)/(1-r))^2[-M_{w_j}((1+2\eta_j)T_j)]$.
Both bounding depths are asymptotic to the same depth used in the angular average. The preceding squeeze therefore expresses the type of every germ as a limit of the linear averages $F_j(T_j)/T_j$. In particular it is additive and the type of $\log|y|$ is $\lim 1/l_j=0$. Yet $u(x,0)=\log|x|$, so Poincaré–Lelong gives generalized number one.

**Notes** The example separates an additive type from the mixed mass on a curve.

**References**

- [Question + Result] [Rashkovskii, (2.3), (2.7)–(2.8), Definition 2 and §7, pp. 4–5, 11, 20](https://arxiv.org/abs/0903.0849v2) — §7, Question 7 (p. 20). Additivity of relative type, generalized numbers and flatness.
