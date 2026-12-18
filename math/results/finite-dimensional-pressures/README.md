# Three finite-dimensional pressures `R-YTVZ6XHM`

<!-- navigation -->
[T-MQ739QIA](../../theory/random-sections-and-stable-families.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $Y$ be connected smooth projective of dimension $n>0$ and $L$ a big semiample rational line bundle with smooth semipositive metric $h$ of curvature $\theta$. The density of $\sigma$ is continuous positive away from a simple normal crossings divisor and locally comparable to $\prod_i|z_i|^{-2a_i}$ times smooth volume, $a_i\le1$. Let $D$ be the reduced sum of components with $a_i=1$. Throughout, $k$ tends to infinity through sufficiently divisible integers. Use $W(l)=H^0(Y,kL-lD)$ inside $H^0(Y,kL)$, $W=W(1)$, $r=\dim W$, and a basis orthonormal for $h^k$ and a smooth positive probability $m_0$.

Suppose $\int e^\psi d\sigma<\infty$ for some $\psi\in\mathcal E^1(Y,\theta)$. For $w\in C(Y,\mathbb R)$ put $m_w=e^w\sigma$, $f=k^{-1}\log\|\det\|^2$, $Z=\int e^f dm_w^r$ and $G=e^fm_w^r/Z$. For $s\ne0$ write $A(s)=\int |s|^{2/k}_{h^k}dm_w$, $a=k\log A$, $\nu_s=|s|^{2/k}_{h^k}m_w/A(s)$ and $\pi=(dd^ca)^{r-1}$ on $\mathbb P W$. Write $c_B(s)=\log(s^*Bs)$ and $c=c_I$. With the unnormalized projective energy difference $\mathcal D$, the three pressures

$$
P_k=\frac{\log Z}{r},\qquad Q_k=\frac{\mathcal D(a,c)}{kr},\qquad C_k=\inf_{B>0,\ c_B\ge a}\frac{\log\det B}{kr}
$$

all converge to $P(w)=\inf_{u\in\mathcal E^1}\{\log\int e^u dm_w-\mathcal E(u)\}=-\mathcal E(\phi_w)$. Here $\mu_w=\mathrm{MA}(\phi_w)=e^{\phi_w}m_w$ determines $\phi_w$ uniquely. For every fixed $j$, $G^{(j)}\to\mu_w^j$ in total variation and $\mathbb E_\pi\|\nu_s-\mu_w\|_{\mathrm{TV}}\to0$, with total variation distance half the absolute mass of the difference. Also $k^{-1}[\operatorname{div}s]\to\theta+dd^c\phi_w$ in probability as currents. The empirical law of $G$ satisfies a speed-$r$ large deviation principle with good rate $I_w(\rho)=\sup_{v\in C(Y)}(\rho v-P(w+v)+P(w))$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
