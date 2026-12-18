# The smooth-base polystability criterion `R-ELLL7FUU`

<!-- navigation -->
[Q-SBFRU1BS](../../public-questions/uniform-gibbs-polystability.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $(X,\Delta)$ be a complex log Fano pair with smooth underlying variety and effective rational boundary. Write $L=-(K_X+\Delta)$. In the reductive, Futaki-zero case use the moment setup of the moving-fibre estimate.

Let $k$ run over positive integers with $k\Delta$ integral and $N=h^0(kL)$. For the orthonormal determinant $\Delta_k$ using $\phi_0,\nu$, let

$$
h_k=-\frac1{kN}\log\|\Delta_k\|^2,\qquad
 \Omega_{k,\beta}=e^{-\beta N h_k}\nu^N,\qquad
 \gamma_{\mathrm{PS},k}=\operatorname{lct}\left((X^N)^{ss},\Delta^{[N]};\operatorname{div}(\Delta_k)/k\right).
$$

Use $\gamma_{\mathrm{st},k}$ for the same threshold on the stable set. For $\epsilon\ge0$ let $\gamma_{\epsilon,k}$ refer to the locus with normalized Hilbert–Mumford function
$\inf_\lambda w_\lambda(x)/(N|\lambda|)\ge-\epsilon$ as in Andreasson–Berman–Svensson, Section 5.2, using the infimum of local thresholds on that locus. Take the norm of one-parameter subgroups by conjugacy from a maximal compact torus. We also use the fiber abscissa $b_k^{\mathrm{fib}}=\sup\{b\ge0:\Omega_{k,-b,0}(X^N)<\infty\}$, with the final zero denoting Gelfand–Leray restriction.

Write $\gamma_{\mathrm{PS}}=\liminf_k\gamma_{\mathrm{PS},k}$. In the convention of Andreasson–Berman–Svensson, Definitions 2.1 and 5.1, uniform Gibbs polystability requires reductivity, the global bound $\gamma=\liminf_k\gamma_k\ge1$ and $\gamma_{\mathrm{PS}}>1$. The strong version tests the strict gap on a thickening with the size condition of that definition.

In the reductive, Futaki-zero case, for every sequence $\epsilon_N\ge0$ tending to zero,

$$
\lim_k\gamma_{\epsilon_N,k}=\lim_k\gamma_{\mathrm{PS},k}
 =\lim_k\gamma_{\mathrm{st},k}=\lim_k b_k^{\mathrm{fib}}= b_0=\delta^A_{\mathrm{PS}}(X,\Delta).
$$

Moreover $b_0^{-1}\le \gamma_{\mathrm{st},k}^{-1}+O(1/k)$.
For a klt log Fano pair with smooth underlying variety and rational effective boundary, uniform Gibbs polystability, strong uniform Gibbs polystability, and K-polystability are equivalent.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
