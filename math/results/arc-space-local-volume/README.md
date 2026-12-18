# Arc-space formula and equality `R-Q04XX18K`

<!-- navigation -->
[Q-5GL6795T](../../public-questions/local-volume-on-arc-space.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $x\in(X,\Delta)$ be a closed klt germ of dimension $n>0$ over an algebraically closed field of characteristic zero with effective rational boundary. Write $R=\mathcal O_{X,x}$ and $A=A_{X,\Delta}$. For $r>0$ with $r(K_X+\Delta)$ Cartier define the ideal $\mathfrak n$ by

$$
\operatorname{im}\big((\bigwedge^n\Omega_X^1)^{\otimes r}\longrightarrow\mathcal O_X(r(K_X+\Delta))\big)=\mathfrak n\,\mathcal O_X(r(K_X+\Delta)).
$$

For a nonempty set $S$ of arcs through $x$ let $e_S(f)=\min_{\gamma\in S}\operatorname{ord}_t\gamma^*f$, taking the minimum over generators for ideals. Write $V(S)=\lim_m n!\ell_R(R/\{e_S\ge m\})/m^n$. The jet codimension $J(S)$ is the minimum over irreducible components $D$ of $\overline S$ of $\lim_m((m+1)n-\dim\overline{\pi_m D})$, where $\pi_m$ takes the $m$-jet. Then

$$
\inf_{v:\,c_X(v)=x} A(v)^n\operatorname{vol}(v)=\inf_{S:\,J(S)<\infty}\big(J(S)-e_S(\mathfrak n)/r\big)^nV(S).
$$

The left side is the local volume, using valuations of finite discrepancy and the volume of their valuation ideals. The right infimum is unchanged if one uses only contact cylinders $\operatorname{Cont}^{\ge m}(I)=\{\gamma:\operatorname{ord}_t\gamma^* I\ge m\}$ of single $\mathfrak m_x$-primary ideals. In both versions a minimizing arc set exists exactly when there is a divisorial minimizing valuation.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
