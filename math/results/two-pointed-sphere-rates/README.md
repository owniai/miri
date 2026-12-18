# Corrected rates on a two-pointed sphere `R-5OIZ8QSN`

<!-- navigation -->
[Q-EGOC1SBM](../../public-questions/empirical-rate-on-the-zero-moment-fibre.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Take $X=\mathbb P^1$, $\Delta=(1-a)([0]+[\infty])$ with $0<a<1/2$ rational, $\ell=ak\in\mathbb Z$ and $N=2\ell+1$. Equip $L=-(K_X+\Delta)$ with $2a$ times the Fubini–Study weight, normalized by $\nu(X)=1$. The identity component acts by $z\mapsto cz$ for $c\in\mathbb C^*$. Inversion forces the Futaki character to vanish and gives the moment coordinate $\mathfrak m=(|z|^2-1)/(|z|^2+1)$ up to scale. Put $M=\widehat\mu\mathfrak m$, $\sigma_*=(\delta_0+\delta_\infty)/2$, $F=D_\nu-2E$, with $E$ normalized at the Fubini–Study probability and
$\Omega=e^{Nt_N h_k}\nu^N$ where $h_k$ is the negative log squared determinant norm divided by $kN$ in a basis orthonormal for $\nu$. Write $\Omega_0=(\Omega/dM)|_{M=0}$ and $Z_N=\int\Omega_0$.

Let $\mathcal P_0$ denote the probabilities of zero moment. We set $F=+\infty$ at infinite entropy. Zero is a regular value since an odd number of poles cannot be centered, so semistability equals stability by Andreasson–Berman–Svensson, (3.26) and the following discussion. By Andreasson–Berman–Svensson, Theorem 1.3 the threshold on the semistable locus is
$\min\{2k/N,2\ell/(\ell-1)\}=2\ell/(\ell-1)$ for all large $\ell$. This is also the fiber abscissa by the orbit chart and compactness, since each stable orbit meets the level and dilations preserve both divisors. Distinct equatorial points give positivity. Assume $t_N\to2$ with $\eta_N=1-(\ell-1)t_N/(2\ell)>0$. Set $\chi_N=N^{-1}\log(1/\eta_N)$. Then $0<Z_N<\infty$ eventually, including for $t_N=2$.
Use coordinates $u=(x,\theta)=(\log|z|^2,\arg z)$ on $\mathcal C=\mathbb R\times S^1$, with $d\lambda=dx\,d\theta/(2\pi)$. Order the labels by $x$, omit the middle one and subtract from each half its own lower median in $x$, keeping the angles.

With $\mathrm B$ the beta function, put $C_a=1/\mathrm B(a,a)$, $c_a=2a-\log C_a$ and $A=c_a+\log(a/2)-1$. The infimum of $F$ on $\mathcal P_0$ is $A$ and is not attained. Its weak lower semicontinuous envelope changes only $F(\sigma_*)$, to $A$. Moreover $N^{-1}\log Z_N=-A+2\chi_N+o(1)$.
The empirical laws under $\Omega_0/Z_N$ have a speed-$N$ LDP if and only if $\chi_N$ converges in $[0,\infty]$. If $\chi_N\to\chi$, the good rate function is

$$
I_\chi(\sigma_*)=0,\qquad I_\chi(\sigma)=F(\sigma)-A+2\chi\quad(\sigma\ne\sigma_*).
$$

Regardless of convergence of $\chi_N$, the empirical law concentrates at $\sigma_*$ and both recentered halves at $a e^{-ax}(1+e^{-ax})^{-2}\,d\lambda$, with exponentially small probabilities outside any fixed weak neighborhoods.

For $t_N=2$ we have $\eta_N=1/\ell$ and $\chi=0$. The rate is the lower semicontinuous envelope minus its minimum. Since $F(\sigma_*)=+\infty$, the rate prescribed by Andreasson–Berman–Svensson, Conjecture 4.7 A(ii) fails lower semicontinuity even after any finite additive shift.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
