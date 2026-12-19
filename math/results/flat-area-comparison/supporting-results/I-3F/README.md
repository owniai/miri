# Testing area curvature by incidence classes `R-VHGAOMWN.3F`

<!-- navigation -->
[T-KZVZAFY2](../../../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../../../public-questions/chen-mullane-higher-angles.md) · [Results](../../../../../RESULTS.md) · [R-VHGAOMWN](../../README.md)
<!-- /navigation -->

**Claim** Let $B=\mathcal M_{g,n}$, $\overline B=\overline{\mathcal M}_{g,n}$ and $K=2g-2+n>0$. For the universal curve with sections $x_i$ put $\omega_{\log}=\omega_\pi(\sum x_i)$. Fix integral data

$$
 k\ge2,\qquad m_i>0,\qquad N=kK-\sum_i m_i\ge\max(1,2g-1).
$$

On $B$ put $E_k=\pi_*(\omega_{\log}^k(-\sum_i m_i x_i))$, a bundle of rank $r=N+1-g$. Let $m=r-1$, $p:\mathbb P E_k\to B$ the bundle of lines, and

$$
 \alpha_k=k\,dd^c\log\int_C |q|^{2/k},\qquad dd^c=\mathrm i\partial\bar\partial/(2\pi).
$$

Use the dense stratum of exact marked orders $m_i-k$ with $N$ additional simple zeros, except when $g=N=1$ and all $m_i=k$ save one equal to $k-1$. In this case use the whole bundle of lines of powers of holomorphic one-forms. Integrate with stack multiplicities. For $0\le d\le3g-3+n$ write $T_{k,d}=(-k^2)^{-d}p_*(\alpha_k^{m+d})$ and $\mathcal H_k=\pi_*\omega_{\log}^k$ on $\overline B$.

In the bundle ${\mathbb P}\mathcal H_k$ over ${\overline B}$ take the reduced closure ${\mathsf X}_{g,n}({\boldsymbol{m}},k)$ of ${\mathbb P} E_k$. Put $\xi=c_1({\mathcal O}(1))$, and, writing $p$ also for the extended projection, define

$$
{\mathsf S}_{g,n,d}({\boldsymbol{m}},k)=p_*\big(\xi^{m+d}\cap[{\mathsf X}_{g,n}({\boldsymbol{m}},k)]\big). \tag{10.1}
$$

We work in rational Chow groups, taking cycle classes in pairings. For closed smooth $\eta$ of complementary degree,

$$
T_{k,d}(\eta)=(-1)^d k^{-2d}\int_{{\overline B}}{\mathsf S}_{g,n,d}[\eta]. \tag{10.2}
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
