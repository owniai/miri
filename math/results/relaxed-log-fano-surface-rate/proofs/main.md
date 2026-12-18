# Proof `R-3R3CMHBD`

<!-- navigation -->
[Statement](../README.md) `R-3R3CMHBD` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ACJBAUWU](../../log-fano-surface-contractions/proofs/main.md) — Use finite positive masses, the uniform box and line-factor estimates, radial shifts of the determinant and dual energy, and the Gram comparison.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Use zero-tilt graph bounds for the smooth reference on translated pieces and for the original reference in the open lower bound.
<!-- /inputs -->

**Argument** Use the surface calculation, including its box estimate and contraction identities. Write $\tau_k=(4k+2)/(9k+6)$, $\tau=4/9$, $\varphi=\arg z$ and $d\lambda=dx\,d\varphi/(2\pi)\,dm_{\mathrm{FS}}(w)$ with the base Fubini–Study probability. In $d\nu=C e^{ax-\psi(x)}W_0d\lambda$ write

$$
 W_j=\prod_{i=1}^4\left| e^{(x-j)/2+\mathrm{i}\varphi}+
 \frac{i+i^2 w}{\sqrt{1+|w|^2}}\right|^{-2e}.
$$

For a configuration of original mean $x$-coordinate $m$ take $j=\max(0,\lceil-m\rceil)$ and pull back by $T_j:z\mapsto e^{-j/2}z$. The new mean lies in $[0,1)$ when $j>0$ and is nonnegative when $j=0$. The determinant contraction identity changes the density exactly to

$$
e^{-Nj(a-b\tau_k)}e^{NbH_k}\xi_j^N,\qquad
 d\xi_j=C e^{ax-b\psi(x)-(1-b)\psi(x-j)}W_j\,d\lambda .
$$

The weights sum to $(1-e^{-N(a-b\tau_k)})^{-1}=e^{o(N)}$ since $\tau-\tau_k=2/(27k+18)$. The references $\xi_j$ have uniformly bounded $L^{1+\eta}$ densities relative to a smooth positive probability $m_0$ for small $\eta>0$. Indeed on unit boxes the same line-factor bound works at a slightly higher power and $ax-b\psi(x)\le-c|x|$ since $0<a<b$. In bounded base charts $dm_0/d\lambda$ is comparable to $e^{-|x|}$ by using $z$ near zero and $1/z$ near infinity, so take $\eta<c$. Moreover $\log(d\xi_j/dm_0)\ge-C(1+|x|)$ by the upper bound on each linear form. The log densities thus have uniform small exponential moments under $m_0$. As $j\to\infty$, the densities converge almost everywhere and in $L^1(m_0)$ to the expression with $\psi(x-j)=0$ and the exponential inside $W_j$ removed. Denote the limiting measure by $\xi_\infty$.

As in the surface calculation, order the unit boxes for $x(P_i)$ by their integer left endpoints $n_i$, write $\bar n=N^{-1}\sum_i n_i$ and match them with the ordered exponents $p_i$ of $z$ in the columns $z^p w^q$, $0\le p\le k$, $0\le q\le2k-p$. On every translated piece the integral of $e^{Nb'H_k}$ against $\xi_j^N$ is at most $e^{CN}$ uniformly, for some $b<b'<1/10$. To see this, the ordered box exponent, up to $O(N)$, becomes

$$
\sum_i[(a-b'p_i/k)n_i+(b'-b)\psi(n_i)-(1-b)\psi(n_i-j)] .
$$

The rearrangement gain $\sum_i(p_i/k-\tau_k)n_i$ is at least $c\sum|n_i-\bar n|$. Write the increasing sequence as a constant and a nonnegative sum of step functions. At a cut after $l$ labels the gain for the unit step is $l(N-l)/N$ times the difference of the upper and lower group means of $p_i/k$. This difference is uniformly positive. For cuts with an interior limit, use the limiting density proportional to $2-u$ on $[0,1]$. If the cuts approach either extreme, the mean of the smaller group tends to the corresponding endpoint. The unit step has centered absolute sum $2l(N-l)/N$. The triangle inequality gives the assertion. For $j>0$, $|\bar n|\le1$ so the gain absorbs $(b'-b)\sum\psi(n_i)$ after allowing $O(N)$. For $j=0$, $\bar n\ge-1$ and the combined coefficient of $\psi(n_i)$ is $-(1-b')$. Jensen then also controls the positive mean. In both cases the box exponent is at most $CN-c'\sum|n_i|$ for $b'$ close enough. Summing in the original labels proves the higher moment.

Fix a closed set of output laws $A$, imposing $(T_j)_*\sigma_N\in A$ on each translated piece. Discarding translated $H_k>L$ costs at most $e^{CN-N(b'-b)L}$ after summing shifts. Also $H_k\ge-C$ by Hadamard and the smooth Bergman bound since $\nu$ dominates smooth volume. On $[-C,L]$ the summed mass is bounded by $e^{o(N)}$ times the supremum of the piece integrals without their geometric weights. Along a subsequence realizing a nontrivial upper exponent take pieces within a factor two of this supremum, with $j$ constant or tending to infinity. Cover the compact space of joint coordinates by $e^{o(N)}$ balls of radius tending sufficiently slowly to zero. Keeping a largest contribution and taking a subsequence localizes $(\sigma_N,H_k)$ at some $(\rho,h)$ without lowering this exponent.

Write $\xi_*$ for the limiting reference. Testing the products $\xi_j^N$ by $e^{N\sigma_N f}$ for continuous $f$ gives upper exponent at most $\log\xi_*(e^f)-\rho f$ on these balls by $L^1$ convergence, hence at most $-D_{\xi_*}(\rho)$ (entropy against the finite, unnormalized reference). The tilt adds $bh$ to the upper bound. Thus the balls must also have finite exponential cost under $m_0^N$ by Hölder and the uniform $L^{1+\eta}$ estimate. The zero-tilt graph upper bound on each fixed closed neighborhood and goodness imply $D_{m_0}(\rho)<\infty$ and $h=E(\rho)$, using the vanishing normalized Gram cost from the surface calculation. Thus $\rho$ misses the exceptional curve. The outputs converge to $\rho'=(T_j)_*\rho$ for a fixed shift, or to the projection of $\rho$ to $D$ along the ruling for unbounded shifts, by local uniform convergence off that curve. In either case $\rho'\in A$.

The log densities converge in $L^1(\rho)$: Young's inequality bounds the large-log tail by a constant times the integrals there of the positive entropy density relative to $m_0$ and a smaller exponential, uniformly small by absolute continuity and the exponential margin. Since $\log(d\xi_j/d(T_j^*\nu))=aj+b[\psi(x-j)-\psi(x)]$, the contraction identity and $a-b\tau=0$ give

$$
\overline F(\rho')\le\lim_k F((T_{j_k})_*\rho)=\lim_k[D_{\xi_{j_k}}(\rho)-bE(\rho)]=D_{\xi_*}(\rho)-bh
$$

along the chosen shifts $j=j_k$. Thus the upper exponent is at most $-\inf_A\overline F$ after $L\to\infty$.

For the lower bound, recall that the reference $\nu=\xi_0$ dominates smooth volume and satisfies the $L^{1+\eta}$ bound above. The original zero-tilt graph lower bound at each finite-entropy law, restricting energy to a small open neighborhood before tilting, gives the open-set bound since relaxation preserves open-set infima. The uniform exponential mass bound and this lower bound imply $\inf F>-\infty$; smooth laws give finite cost. Applying both bounds to the whole space yields the partition limit and the normalized rate.

**References**

- [Question] [Andreasson–Berman–Svensson, arXiv:2511.16173v4](https://arxiv.org/abs/2511.16173v4) — §3.1, §3.2.7 after (3.17), pp. 23–24, 27, and §§4.2.3–4.3, pp. 40–41, Conjecture 4.7 B(ii) (unrelaxed rate for the normalized ambient laws).
