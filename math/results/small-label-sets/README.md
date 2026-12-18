# Small sets of labels `R-0Q33Y5UB`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Use the normalized jet rows, depths $d_i$, penalty $B$ and per-point entropy $d_Q$ of the logarithmic Jacobian estimate on a polarized $n$-fold. Write $N_l=\dim H^0(X,lL)$ and $N=N_k$.

Fix a small $\varepsilon>0$. In all estimates below first take $k$ large depending on $\varepsilon$. Use the integers

$$
r=\lceil 10\varepsilon^{-9}\rceil,\quad s=\lfloor\varepsilon^{-1/(2n)}\rfloor,\quad l=\lceil(4\varepsilon)^{1/n} k\rceil,\quad m_0=\lceil2\varepsilon N\rceil .
$$

Thus $r\ge s$, $N_l\ge m_0$, $s m_0\le N$ and $sl/k\le C_n\varepsilon^{1/(2n)}<1/2$ for small $\varepsilon$ and large $k$. In these estimates, all $o_k(1)$ may depend on $\varepsilon$ but are uniform in the configuration outside null sets.

There is a nonnegative function $Y$ such that simultaneously for all $U\subset\{1,\ldots,N\}$ of size at most $m_0$, $\frac1N\sum_{i\in U}d_i\le B/s+Y/N+o_k(1),\qquad \mathbb E_Q Y/N\le C\varepsilon^{1/(2n)}(1+d_Q)$. The constant $C$ is independent of $\varepsilon,k,Q$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
