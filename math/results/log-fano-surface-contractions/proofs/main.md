# Proof `R-ACJBAUWU`

<!-- navigation -->
[Statement](../README.md) `R-ACJBAUWU` · [C-14J4IQVF](../../../constructions/fano-constructions-and-finite-level-tests.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Take the independent mean limit in the radial determinant identity for each fixed shift.
<!-- /inputs -->

**Argument** Blow up $[1:0:0]$ in the plane and write $H,E_{\mathrm{exc}}$ for the line and exceptional classes. Set $D=(Z_0=0)$ and $D_i=(Z_0+i Z_1+i^2 Z_2=0)$ for integers $1\le i\le4$. Take $\Delta=(1-a)D+e\sum D_i$ with $a=1/50$, $e=1/200$. Vandermonde determinants give simple crossings. The exceptional curve is the unique negative curve by the degree bound on multiplicity, so connected automorphisms descend and fix four general lines, forcing triviality. Since $4e=a$, the log anticanonical class $L=2H-E_{\mathrm{exc}}$ is very ample by the graph embedding into $\mathbb P^2\times\mathbb P^1$. Take levels divisible by $200$. In coordinates $z=Z_0/Z_1$, $w=Z_2/Z_1$ the columns are $z^pw^q$ with $0\le p\le k$, $0\le q\le2k-p$. The mean of $p/k$ is $\tau_k=(4k+2)/(9k+6)<\tau=4/9$.

Write $x=\log(|z|^2/(1+|w|^2))$, $\psi(x)=\log(1+e^x)$. The metric potential $2\log(1+|w|^2)+\psi(x)$ is the sum of the two Fubini–Study potentials in the graph embedding, hence smooth and positively curved as a metric. Use the log volume probability $\nu$ of this metric and let $H_k=-(kN)^{-1}\log\|\det\|^2$ with bases orthonormal relative to $\nu$. In coordinates $x,\varphi=\arg z,w$ use $d\lambda=dx\,d\varphi/(2\pi)\,dm_{\mathrm{FS}}(w)$ with the base Fubini–Study probability. Then

$$
d\nu=C e^{ax-\psi(x)}W_0d\lambda,\qquad
 W_j=\prod_{i=1}^4\left| e^{(x-j)/2+\mathrm{i}\varphi}+
 \frac{i+i^2 w}{\sqrt{1+|w|^2}}\right|^{-2e}.
$$

This follows by multiplying $e^{-2\log(1+|w|^2)-\psi(x)}$ by $|z|^{-2(1-a)}$ and the inverse line powers, then using polar coordinates and $4e=a$.

On unit boxes with ordered integral left endpoints $n_j$ for $x_j=x(P_j)$, assign the ordered exponents $p_j$. Write $\sigma_N$ for the empirical law. The box integral of $e^{NbH_k}\nu^N$ at parameter $b=-\beta\le1/10$, $b\ge0$, is bounded by $C^N\exp\sum_j[(a-bp_j/k)n_j-(1-b)\psi(n_j)]$. Indeed use $|w|\le1$ or the chart $(z/w,1/w)$ at each label, and substitute $z_j=e^{n_j/2}\zeta_j$ in the chosen chart. The new variables lie in fixed bounded domains with $|\zeta_j|\ge1$ and $d\lambda$ bounded by a constant times Lebesgue measure there. The chosen permutation contributes a unique coefficient of modulus $\exp(\sum p_j n_j/2)$.

We bound the inverse moment by the corresponding inverse power of any nonzero coefficient, times a constant per variable. This follows by factoring one variable at a time, provided the exponent times the degree is strictly below one in the squared-norm convention. Indeed for a univariate factorization $A\prod(z-r)$ of degree $D$, any coefficient is bounded by $2^D|A|\prod\max(1,|r|)$. Equal-exponent Hölder reduces to the integral of $(\max(1,|r|)/|z-r|)^{2Ds}$ uniformly bounded for $Ds$ bounded away from one on the lower side and $s\ge0$.

Separating the determinant and the line factors by Hölder costs $4b<1$ for the determinant and $8e<1$ for the four lines. In a chart with radial box index $n$, the linear factors in $W_j$ have numerators $e^{(n-j)/2}\zeta+i+i^2w$ or $e^{(n-j)/2}\zeta+iw+i^2$ in the alternate coordinates, and bounded denominators. Thus their base coefficients stay nonzero uniformly. The alternate chart exchanges the base exponents $q$ and $2k-p-q$, preserving uniqueness of the chosen monomial. Gram normalization costs at most $C^N$ by Hadamard, since monomial norms are at most $C^k$.

Rearrangement replaces $p_j/k$ by $\tau_k$ in the upper bound. Summation over labelled boxes converges for $b<a/\tau_k$, and common radial contraction onto $D$ gives divergence at equality. Shrinking all $z$ variables together gives radial power $2N(a-b\tau_k)-1$ on an angular patch of nonzero determinant away from the extra lines.

Positivity follows on an open set of nonzero determinant. At $b=a/\tau=9/200$ the strict inequality holds since $\tau_k<\tau$.

Under $T_j$ each column acquires the factor $e^{-jp/2}$, and the change of metric potential is $\psi(x-j)-\psi(x)$. The difference of potentials extends continuously with values $0$ on $D$ and $-j$ on $E_{\mathrm{exc}}$; the determinant identity extends additively also at zeros. The energy identity follows by taking independent means of the determinant change $\tau_k j+\sigma_N[\psi(x-j)-\psi(x)]$. Indeed for fixed $j$ the original law and its translate have finite $m_0$ entropy, so independent energy convergence applies to both. Here changing the orthonormal volume has vanishing normalized Gram cost, since $\nu$ dominates smooth volume and is finite while the smooth Bergman bound is polynomial.
