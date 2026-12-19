# Integral flows and uniformly bounded mesh potentials `R-RCRJEBTC.1Y`

<!-- navigation -->
[T-HH6IWLFU](../../../../theory/stable-graph-volumes.md) · [Q-YRJTCJTU](../../../../public-questions/sauvaget-class-limit.md) · [Q-DOZ4B1S9](../../../../public-questions/general-angle-volumes.md) · [Q-WV3A65T4](../../../../public-questions/cone-wall-crossing.md) · [Q-9G9I6NJK](../../../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../../../RESULTS.md) · [R-RCRJEBTC](../../README.md)
<!-- /navigation -->

**Claim** On $\overline B=\overline{\mathcal M}_{g,n}$ let $B$ be the smooth-curve locus and take $t_i\ge0$, $V=K-\sum_i t_i\ge0$, $K=2g-2+n>0$. On a connected stable graph $\Gamma$ with edges $E$ set $d_v=2g_v-2+n_v-\sum_{i\mapsto v}t_i$, counting all flags in $n_v$. Orient edges arbitrarily and let $D_\Gamma$ be inflow minus outflow.

For node lengths $\ell_e\ge0$ define

$$
{\mathcal F_{\Gamma}}(\ell)=\min_{d+D_\Gamma b\ge0}\tfrac12\sum_e\ell_e b_e^2 .
$$

One can restrict to uniformly bounded flows. The value is concave, homogeneous and Lipschitz in the lengths. Zero lengths give contraction. Its dual for positive lengths is

$$
{\mathcal F_{\Gamma}}(\ell)=\max_{z\ge0}\left(-d\cdot z- \tfrac12\sum_{e=vw}(z_v-z_w)^2/\ell_e\right). \tag{4.2}
$$

Normalize $\min z=0$ also when $V=0$. For an integer $a\ge1$ put $t^{[a]}_i=\lfloor at_i\rfloor/a$ and let $d^{[a]}$ be the corresponding vertex degrees. In a node chart $x_ey_e=s_e$ set

$$
\mathfrak a_a=\left(\prod_e s_e^{b_e^2}\ \bigg|\ a d^{[a]}+D_\Gamma b\ge0,\ b\in{\mathbb Z}^E\right). \tag{4.3}
$$

These generators define a global boundary ideal, compatible with smoothing nodes.

Write $F_a(\ell)$ for the minimum of $\sum\ell_e b_e^2/(2a^2)$ in (4.3). Uniformly on the closed simplex,

$$
|F_a(\ell)-{\mathcal F_{\Gamma}}(\ell)|\le C a^{-1}\sum\ell_e . \tag{4.4}
$$

On a smooth projective principalization let $Z_a$ be the divisor of this ideal divided by $2a^2$. Pullbacks to further models will always be understood. Let $H$ be a smooth Kähler form on ${\overline B}$. There is a weight $\lambda_a$ on $B$ such that

$$
\lambda_a=-F_a(l)+O_a(1),\qquad {dd^c}\lambda_a\ \text{extends smoothly in class }-[Z_a], \qquad {dd^c}\lambda_a\ge-C_0 H . \tag{4.5}
$$

Here $l_e=-\log|s_e|^2$, and $C_0$ is uniform in $t,a$. The smooth extension refers to the form on $B$ pulled back to the principalization, not the distributional derivative across the divisor.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
