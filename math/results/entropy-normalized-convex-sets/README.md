# Entropy-normalized convex sets and their zero-mass faces `R-WKMISS1Z`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $X$ be compact metric, $D=D(\cdot\Vert\nu)$ relative entropy for a probability $\nu$ on $X$, and $N=N_k\to\infty$. Consider measurable maps $Y_k=(\widehat\mu,\mathbf h_k)$ on finite measure spaces with values in $\mathcal Y=\mathcal P(X)\times\mathbb R^q$, equipped with $W_1$ plus Euclidean distance. Put $\mathcal G(\rho)=(\rho,\mathbf E(\rho))$. On finite-entropy probabilities assume $\mathbf E$ is continuous on each entropy sublevel and $|\mathbf E|\le C(1+D)$.

Let $B\subset\mathcal P(X)$ be closed and $B_f=\{\rho\in B:D(\rho)<\infty\}\ne\varnothing$. Write $d_Q=N^{-1}D(Q\Vert\lambda_k)$ for finite nonzero nonatomic references $\lambda_k$ with $\log^+\|\lambda_k\|=o(N)$ and $Y_k$ finite almost everywhere. We use the following two estimates, with errors uniform even at unbounded entropy.

The forward estimate requires that every finite-entropy $Q$ admits a coupling with a random $\rho\in B_f$ such that $\mathbb E D(\rho)\le d_Q+o(1)(1+d_Q),\qquad \mathbb E\,\operatorname{dist}(Y_k,\mathcal G(\rho))\le o(1)(1+d_Q)$.

The recovery estimate requires that for each $\sigma\in B_f$ there are laws $Q=Q_{k,\sigma}$ with $d_Q\le D(\sigma)+o(1)(1+D(\sigma)),\qquad |\mathbb E_Q\mathbf h_k-\mathbf E(\sigma)|\le o(1)(1+D(\sigma))$, and $\widehat\mu\to\sigma$ in probability for fixed $\sigma$.

Give finite measures the bounded Lipschitz metric for weak convergence. Since $d_Q\ge-o(1)$, the following denominators are positive for large $k$. Keep the energy mean as a separate coordinate, since it can change under weak convergence. Define

$$
\mathcal A_k=\overline{\left\{\frac{((Y_k)_*Q,\mathbb E_Q\mathbf h_k)}{1+d_Q}:d_Q<\infty\right\}}, \qquad \mathcal A_B=\overline{\operatorname{conv}}\left(\{0\}\cup \left\{\frac{(\delta_{\mathcal G(\rho)},\mathbf E(\rho))}{1+D(\rho)}:\rho\in B_f\right\}\right).
$$

Denote their faces at zero measure by $\mathcal K_k$ and $\mathcal K_B$, identifying $(0,z)$ with $z$. Write $s_B(c)=\max_{z\in\mathcal K_B}c\cdot z$ and $p_B(z)=\inf\{r\ge0:z\in r\mathcal K_B\}$, with $\inf\varnothing=1/0=+\infty$.

Under these two estimates, for all sufficiently large $k$ the two normalized sets are compact and convex. Both $\mathcal A_k\to\mathcal A_B$ and $\mathcal K_k\to\mathcal K_B$ in Hausdorff distance. For $c\in\mathbb R^q$ put $a_k(c)=\sup\{a\ge0:\int e^{Na c\cdot\mathbf h_k}d\lambda_k<\infty\}$. Then

$$
a_k(c)^{-1} =\max_{z\in\mathcal K_k} c\cdot z\ \longrightarrow\ s_B(c)=\inf\{b\ge0:c\cdot\mathbf E\le bD+O(1)\text{ on }B_f\}.
$$

Write $D_\Pi=\int D\,d\Pi$, $\mathbf E_\Pi=\int\mathbf E\,d\Pi$ for probabilities on $B_f$ with $D_\Pi<\infty$. The possible limits of $((Y_k)_*Q_k,\mathbb E_{Q_k}\mathbf h_k,d_{Q_k})$ with finite last coordinate are exactly $(\mathcal G_*\Pi,t,d),\qquad D_\Pi\le d,\qquad t-\mathbf E_\Pi\in(d-D_\Pi)\mathcal K_B$. In particular the least limiting entropy at prescribed $(\Pi,t)$ is $D_\Pi+p_B(t-\mathbf E_\Pi)$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
