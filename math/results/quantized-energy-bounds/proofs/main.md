# Proof `R-2264Q2TH`

<!-- navigation -->
[Statement](../README.md) `R-2264Q2TH` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Exponential moments for linear control in entropy and the smooth dual tests.
<!-- /inputs -->

**Argument** For $\sup u=0$, the uniform exponential moment $\int e^{-cu}dm\le C$ implies $\rho(-u)\le(D(\rho\Vert m)+\log C)/c$ by entropy duality. Since $\mathcal E(u)\le0$ this gives growth. Approximate finite-energy potentials from above by smooth $\theta$-psh functions as in Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, §1. Pass by monotone convergence in energy and pairing and contract each approximant slightly toward zero. Their Definition 2.5 and Theorem 2.17 apply because $m$ is tame. Strong compactness makes the strong and weak topologies agree on entropy sublevels.

The quantized energy of $v_M$ in Zhang, Section 4.2 is $-B_M+O(1/k)$, the constant accounting for volume normalization. By Zhang, Proposition 4.4, it is at most $(1-\epsilon)\mathcal E(v_M)+\epsilon(\sup v_M+1)$ for large $k$ at fixed $\epsilon>0$. Use $\sup v_M\le\sup v_I=O(\log k/k)$ by submean and let $\epsilon\downarrow0$. The same submean bound and Hadamard give $h_k\ge-O(\log k/k)$.

**Notes** The multiplicative error on $B_M$ must be retained for unbounded matrices. Smoothness and positivity are used before changing references.

**References**

- [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, §1, Definition 2.5 and Theorem 2.17, arXiv:1111.7158v3](https://arxiv.org/abs/1111.7158v3) — strong compactness for bounded entropy.
- [Zhang, §4.2, Proposition 4.4, arXiv:2102.02438v3](https://arxiv.org/abs/2102.02438v3) — one-sided comparison with fixed positive error parameter.
