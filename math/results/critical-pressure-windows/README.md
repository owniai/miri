# Critical windows, escape and scalar pressure tests `R-NAVOD6CC`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Use the ambient or moving-fibre law $\lambda_k$ with feasible probability space $B$, and let $B_f$ be its finite-entropy part. For a fixed vector $a$, put $T_k=a\cdot\mathbf h_k$, $G=a\cdot\mathbf E$, $0<\delta_*=1/s_B(a)<\infty$ and $F_*=D-\delta_*G$ on $B_f$, infinite elsewhere. Write $\overline F_*$ for its weak lower semicontinuous envelope. In the forward comparison take a common error $\epsilon_k\to0$ with $W_1(\widehat\mu,\rho)\le\epsilon_k$ almost surely, with entropy and mean absolute energy errors bounded by $\epsilon_k(1+d_Q)$. Set $u_k=(1+\delta_*|a|)\epsilon_k$.

Let $b_k\to\delta_*$ and $0<R_k\to\infty$, allowing $R_k=\infty$. If $\inf F_*>-\infty$, the empirical images of $e^{Nb_kT_k}\mathbf1_{\{T_k\le R_k\}}\lambda_k$ satisfy a speed-$N$ LDP with cost $\overline F_*$ whenever

$$
(b_k-\delta_* /(1+u_k))_+ R_k\longrightarrow0,\qquad 0\cdot\infty=0 .
$$

If $\inf F_*=-\infty$, the log masses per point diverge to infinity without this restriction. In the finite-infimum case there is also a necessary and sufficient test for removing the cutoff, given below.

Suppose the continuum infimum is finite. Define the closed set

$$
\Sigma=\{\lim_j\rho_j:\rho_j\in B_f,\ D(\rho_j)\to\infty,\
                   \delta_*G(\rho_j)/D(\rho_j)\to1\}.
$$

Use $L_k\to\infty$ with $(u_k+|b_k-\delta_*|)L_k\to0$. The untruncated contribution from $T_k>L_k$ is superexponentially small on every closed set disjoint from $\Sigma$. The entropy test below is necessary and sufficient on $\Sigma$ alone.

Suppose a compact group acts continuously on the empirical space, preserving $\overline F_*$ and the joint reference laws of $(\widehat\mu,T_k)$ by acting on the first coordinate, and suppose $\Sigma$ is a finite union of orbits $O_i$. Take open invariant neighborhoods $U_i$ with disjoint closures meeting $\Sigma$ just in $O_i$. Write $P_k$ for the log total tilted mass per particle and

$$
q_{ki}=\frac1N\log\int_{\{\widehat\mu\in U_i,\ T_k>L_k\}}e^{Nb_k T_k}d\lambda_k,\qquad
a_{ki}=\max(q_{ki},-\overline F_*|_{O_i}).
$$

For eventually finite integrals, the normalized laws have a speed-$N$ LDP **if and only if** each $a_{ki}-P_k$ converges in $[-\infty,\infty)$ and, if $\overline F_*$ is finite somewhere outside $\Sigma$, $P_k$ converges in $\mathbb R\cup\{+\infty\}$. The cost is minus the corresponding limit on each orbit and $\overline F_*+\lim P_k$ elsewhere, interpreted as infinity wherever $\overline F_*=\infty$ off $\Sigma$. For a single orbit on which $\overline F_*$ takes its minimum, the only test left is convergence of pressure if there is a finite-cost point outside.

**Scalar pressure tests.** There is also a test without a cutoff, symmetry or enumeration of orbits. Assume eventual finiteness and finite continuum infimum. Write $P_k$ for log mass per particle and $\pi_k$ for the normalized empirical law. Choose a uniformly dense sequence $f_i$ in the unit ball of real continuous functions on the underlying compact space. Use the single continuous kernel $K(x,y)=\sum_i2^{-i} f_i(x)f_i(y)$, and $q(\sigma,\rho)=\iint K\,d(\sigma-\rho)^{\otimes2}$. For each positive integer $j$ set

$$
p_{k,j}(\rho)=N^{-1}\log\int e^{-Nj q(\sigma,\rho)}\,d\pi_k(\sigma).
$$

Only the one-body field varies with the center. To obtain a normalized LDP it is necessary and sufficient that

- $P_k$ converge in $\mathbb R\cup\{+\infty\}$ if $\overline F_*$ is finite anywhere off $\Sigma$,
- for each $j$, $p_{k,j}$ converge pointwise on a fixed countable dense subset of $\Sigma$.

The cost on $\Sigma$ is $-\lim_{j\to\infty}\lim_k p_{k,j}$, using continuous extension in the center for fixed $j$. Elsewhere it is $\overline F_*+\lim P_k$ with the earlier infinity convention. If $\Sigma$ consists of extreme points of the whole probability simplex, the tests can use **only one-body fields**, taking $q(\sigma,\delta_x)=\int\mathrm{dist}(x,y)\,d\sigma(y)$ instead.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
