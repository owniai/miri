# Measurable weighted selection `R-GANW0YS9`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** In the logarithmic Jacobian setting with scaled jet rows $T_i$, $K_i=T_i^*T_i$, depths $d_i$ and penalty $B$, take $\varepsilon>0$ small and $r=\lceil 10\varepsilon^{-9}\rceil$. For an evaluation row $\ell_x$ in a unit fiber coordinate set $v_M(x)=k^{-1}\log(\ell_xM^{-1}\ell_x^*)$ and $B_M=(kN)^{-1}\log\det M$.

Round $1+\bar d+(h_k)_+$ up to a power of two $j$. Put $u_i=\varepsilon j\lfloor\min(d_i,j/\varepsilon)/(\varepsilon j)\rfloor$. There are at most $1+\lfloor\varepsilon^{-2}\rfloor$ levels.

One can measurably select a set $S$ of at most $\varepsilon^6 N$ labels such that, for $M=I+\sum_{i\in S}e^{ku_i}K_i$ and $v=v_M$,

$$
\begin{aligned} \min(d_i,j/\varepsilon)&\le -v(x_i)+2\varepsilon j+o_k(1) &&\text{for }i\notin S,\\ 0\le B_M&\le B+o_k(1),\qquad |\sup v|=o_k(1). \end{aligned}
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
