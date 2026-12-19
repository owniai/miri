# Boundary tightness and signed intersections on modifications `R-VHGAOMWN.K4`

<!-- navigation -->
[T-KZVZAFY2](../../../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../../../RESULTS.md) · [R-VHGAOMWN](../../README.md)
<!-- /navigation -->

**Claim** Put $B={\mathcal M}_{g,n}$, ${\overline B}={\overline{\mathcal M}}_{g,n}$, $K=2g-2+n>0$ and $D=3g-3+n$. For $I\subseteq[n]=\{1,\ldots,n\}$ write $t(I)=\sum_{i\in I}t_i$, where

$$
t_i=\frac{\theta_i}{2\pi}\ge0,\qquad V=K-t([n])>0 .
$$

Let $\pi$ be the universal curve with sections $x_i$ and put ${\omega_{\log}}=\omega_\pi(\sum_i x_i)$. For positive integers $m_i$ set

$$
L_k={\omega_{\log}}^k(-\textstyle\sum_i m_i x_i),\qquad N=kK-\sum_i m_i,\qquad m=N-g,\qquad r=m+1 .
$$

For $N\ge2g+1$, $E_k=\pi_*L_k$ on $B$ has rank $r$. An ordinary section $q$ has order $m_i-k$ at $x_i$ and $N$ further simple zeros. Its flat metric $|q|^{2/k}$ has angle $2\pi m_i/k$ at $x_i$. Each simple zero contributes curvature $-2\pi/k$. As $m_i/k\to t_i$, their total curvature tends to $-2\pi V$, the integral of the hyperbolic curvature away from the markings.

On the bundle of lines $p\colon{\mathbb P} E_k\to B$ let

$$
\alpha_k=k{dd^c}\log\int_C|q|^{2/k},\qquad {dd^c}={\mathrm i}\partial\bar\partial/(2\pi).
$$

This is the first Chern form of ${\mathcal O}(1)$ for the dual area metric. We integrate over the ordinary stratum with orbifold multiplicities.

Let $T_{k,d}=(-k^2)^{-d}p_*(\alpha_k^{m+d})$, $0\le d\le D$. Assume $k\to\infty$ and $m_i/k\to t_i$, so the rank condition holds eventually.

Let $\Omega$ be $\pi_*\vartheta^2/2$, the integrated half-square of the hyperbolic curvature on $K_\pi+\sum_i(1-t_i)x_i$ defined by the change of weight in (6.1). Set $\delta=(\kappa_1-\sum_i t_i^2\psi_i)/2$ with logarithmic $\kappa_1$, and let $Z_a$ be the scaled divisor of the integral-flow ideal on a smooth principalization $f_a:Y_a\to\overline B$. After extension by zero the coefficients of $T_{k,d}$ converge in $L^1$ to those of $\Omega^d/d!$. For smooth closed tests $\eta$ of type $(D-d,D-d)$,

$$
\int_B\Omega^d\wedge\eta=\int_{Y_a}(f_a^*\delta+[Z_a])^d f_a^*[\eta]+O_\eta(a^{-1}).
$$

Here $a\ge1$ is integral and independent of $k$. In the notation of the integral-flow result, $\mathfrak a_a\mathcal O_{Y_a}=\mathcal O_{Y_a}(-2a^2 Z_a)$. In particular, if all $t_i<1/2$, then $Z_a=0$ for every $a$ and the formula holds with $\delta^d$ on $\overline B$ and no error.

### Truncated area on the full bundle at zero angles

Let $J$ be a **nonempty** subset of the zero-angle markings and $b=|J|$. Now take $m_i=0$ for $i\in J$, retaining $m_i\ge1$ elsewhere and $m_i/k\to t_i$ everywhere. In particular a positive order need not have positive limiting ratio. Use $E=E_k$, $N$, $m$ and $p$ for these orders. Write $E_+$ for the subbundle obtained by raising the $b$ zero orders to one, with projective fiber dimension $m_+=m-b$. Keeping all the leading coefficients at zero angles means taking $J=\{i:t_i=0\}$. The uncut area of an ordinary section then diverges; we change the area **before** taking curvature, without lowering the rank or the exponent $m+d$.

**Admissible factors (C1).** On the stable universal family take scalar factors $w_k\ge0$, uniformly bounded above, $C^2$ off the sections in $J$ and converging to one in $C^2$ on compact sets off these sections, in total-space charts including near the nodes. Require a fixed finite cover by relatively compact charts with product disks $z$ at these sections, $l=\log(r_0/|z|)\ge0$, $\theta=\arg z$, satisfying both of the following conditions.

- For each fixed $k$, $w_k$ and its first two base derivatives at fixed $z$ have an integrable majorant for $dl\,d\theta$, locally uniform in the base up to the stable boundary. Its integral need not be bounded as $k$ grows.
- For unit base vectors $v$ in the chart, at fixed $z$, the following bound holds, with the quotient set to zero at zeros of $w_k$:

$$
\frac{|\partial_v w_k|^2}{w_k}+|\partial_v\partial_{\bar v}w_k|
\le C w_k+h_k(l),\qquad h_k\ge0,\qquad \int_0^\infty h_k(l)\,dl\le C . \tag{C1}
$$

The constants are uniform; the majorants may depend on the chart and disk. Only the existence of such choices is required. In particular there is no radiality, monotonicity or strict positivity requirement, and no bound on vertical logarithmic derivatives deep in the disks.

**Convergence and sampling.** For every sufficiently large finite $k$ put $p_0=2/k$ and

$$
 I(q)=\int_C w_k|q|^{p_0},\qquad \alpha=k\,dd^c\log I,\qquad
 T_d=(-k^2)^{-d}p_*(\alpha^{m+d}),\quad 0\le d\le D .
$$

Use the ordinary stratum with complex orientation and orbifold multiplicities. Then

$$
 T_d\longrightarrow \frac{\Omega^d}{d!}
 \quad\text{in coefficient }L^1\text{ after extension by zero in stable charts}, \tag{C2}
$$

and locally on $B$ in every fixed finite $L^p$, $1\le p<\infty$. Thus the chart coefficient measures converge in total variation, in particular on arbitrary smooth complementary tests on $\overline B$. On each smooth curve $\alpha^m$ is a probability law on the projective fiber. Under this law both convergences below hold in probability:

$$
 d\nu=\frac{w_k|q|^{p_0}}{I(q)}\longrightarrow d\mu\quad\text{in total variation},\qquad
 Z_q/N\longrightarrow\mu\quad\text{weakly}, \tag{C3}
$$

where $Z_q$ is the divisor of free zeros and $\mu$ is hyperbolic area divided by $2\pi V$.

In particular, take smooth $r_i^2$ on the stable family equal to squared defining norms near $x_i$, positive elsewhere and one outside small disjoint marked disks. One may take

$$
 w_k=\prod_{i\in J}\frac{r_i^2}{r_i^2+e^{-2R_{i,k}}},\qquad
 \min_{i\in J}R_{i,k}\to\infty .
$$

The depths can tend to infinity independently at arbitrary rates. More generally (C1) places no relative growth condition on $k$ and the masses, depths or transition locations of the cuts. Power factors $(r_i^2)^{\epsilon_{i,k}}$ with $0<\epsilon_{i,k}\to0$ and smooth cutoffs vanishing near the sections also give examples as specified in the proof. Finiteness alone does not suffice: uncontrolled dependence on the base can change the limit.

For the full ceiling prescription $m_i=\lceil kt_i\rceil$ and the displayed rational factors with fixed defining norms, (C2) is uniform on compact angle sets in $V>0$ as $k$ and the minimum depth tend to infinity. The same uniform $L^1$ assertion holds provided that along every sequence of varying angles with fixed nonempty actual zero set $J$ the factors meet all the admissibility hypotheses, including common chart bounds in (C1) and $C^2$ convergence to one off the selected sections along that sequence. When the zero set is empty take $w_k\equiv1$ and impose no depth condition.

**Fixed-level comparison of shifted total masses.** Use $H,\Lambda$ of (9.1) and a common sufficiently large shift $c_k=C_0k/(m_++1)$. Set $A=\alpha/k+c_k\Lambda$ and $A_+=\alpha_+/k+c_k\Lambda$, where $\alpha_+$ uses the uncut area on $E_+$. For a bundle of projective fiber dimension $m'$ write $M_j(P)=k^{m'-j}p_*P^{m'+j}$ with its own projection. On a common smooth modification $Y$ extending the flag of successive leading-coefficient kernels, let $F_0,F_b$ be the endpoint forms of the smooth Hermitian comparison with shift $c_kH$. For $(P,F)=(A,F_0),(A_+,F_b)$, at every sufficiently large level,

$$
 \int_B M_j(P)\Lambda^u H^{D-j-u}=\int_Y M_j(F)H^{D-j}<\infty,
 \qquad 0\le j\le D,\quad 0\le u\le D-j .
$$

For fixed defining norms this comparison holds at every finite choice of rational cutoff depths $R_i>0$ or constant power exponents in $(0,1]$ at such levels. The full mass minus the raised-order mass is nonnegative and tends to zero as $k\to\infty$.

**Why the fixed-level distinction matters.** The two masses need not be equal at fixed level. In fact, for $g=0$, $n=5$, $t=(0,6/5,1/10,1/10,1/10)$ and ceiling orders, write $T^R_{k,1}$ for the rational cutoff at the first mark of depth $R$, and $T^+_{k,1}$ for the uncut raised-order pushforward. For every sufficiently large fixed $k$ and every finite $R>0$,

$$
 \int_B (T^R_{k,1}-T^+_{k,1})H
 \le -\frac{\lceil6k/5\rceil-k}{k^2}\int_{\Delta_{12}}H<0,
$$

where $\Delta_{12}$ has a tail carrying marks $1,2$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
