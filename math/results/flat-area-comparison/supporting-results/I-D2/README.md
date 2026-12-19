# Concentration of horizontal curvature on smooth families `R-VHGAOMWN.D2`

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

Write $\vartheta$ for the curvature of the hyperbolic metric on $K_\pi+\sum (1-t_i)x_i$ and $\Omega=\pi_*\vartheta^2/2$ by the change-of-weight formula (6.1). On relatively compact smooth family charts, $T_{k,d}\to\Omega^d/d!$ in every finite $L^p$, $1\le p<\infty$. The pairing varies real analytically in positive angles; the hyperbolic metrics and their first base derivatives converge off the marks at cusp limits.

More precisely, on each fixed smooth fiber the vertical form $\alpha_k^m$ is a probability law. Under this law, the empirical probability of the $N$ free zeros converges weakly in probability to hyperbolic area divided by $2\pi V$, and the normalized flat area converges to the same measure in total variation in probability. On the ordinary locus the horizontal block of $\alpha_k/k$, evaluated by orthogonal lifting, is bounded below by $-\|v\|_{\rm Teich}^2/(2\pi)$ in the convention $\mathrm i\,ds\wedge d\bar s$ on a disk tangent to $v$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
