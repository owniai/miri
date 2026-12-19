# The inverse pairing and signature at arbitrary cone angles `R-VE5JGQZ4`

<!-- navigation -->
[T-KZVZAFY2](../../theory/cone-surface-currents.md) · [Q-DOZ4B1S9](../../public-questions/general-angle-volumes.md) · [Q-9G9I6NJK](../../public-questions/chen-mullane-higher-angles.md) · [Q-WV3A65T4](../../public-questions/cone-wall-crossing.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Put $B={\mathcal M}_{g,n}$, ${\overline B}={\overline{\mathcal M}}_{g,n}$, $K=2g-2+n>0$ and $D=3g-3+n$. For $I\subseteq[n]=\{1,\ldots,n\}$ write $t(I)=\sum_{i\in I}t_i$, where

$$
t_i=\frac{\theta_i}{2\pi}\ge0,\qquad V=K-t([n])>0 .
$$

Each pointed curve in $B$ carries a unique conformal hyperbolic metric with these angles and area $2\pi V$. A zero angle denotes a cusp with nontrivial parabolic holonomy. We take $\omega_t$ to be the pullback by holonomy of the relative Goldman form, normalized to agree with the usual Weil–Petersson form in the length–twist convention below one turn. At a positive integral turn we retain the marking and fix the peripheral holonomy at the identity.

Using the complex orientation, define

$$
U_d(t)=\frac1{d!}\left(\frac{\omega_t}{4\pi^2}\right)^d,\qquad {\mathcal V}_{g,n}(t)=\int_B U_D(t),\qquad {\mathcal V}_n={\mathcal V}_{0,n}.
$$

Write $\omega_t=\mathrm i\sum A_{j\bar l}\,ds_j\wedge d\bar s_l$. Let $a=\sum_i\lfloor t_i\rfloor$ and let $b$ count the **positive** integral turns. The Hermitian signature of $A$ (positive, negative, null) is

$$
(D-a,\ a-b,\ b).
$$

Thus the form has real rank $2(D-b)$ everywhere. Off resonance it defines a pseudo-Kähler metric. Under the pairing $\int Q\mu\,dx\,dy$ of quadratic differentials with Beltrami differentials its dual is the real-analytic continuation in the positive angles of the Petersson integral

$$
\int_C |Q|^2 e^{-\phi}\,dx\,dy,\qquad ds_{\rm hyp}^2=e^\phi |dz|^2 .
$$

Here $Q$ is the coefficient in the coordinate $z$, with at most simple poles at the marks. Use ordinary integrals at cusps. The continuation has a rank-one polar term at each positive integer, with independent directions at intersections. It is not the divergent positive integral at large angles.

For $d>D-b$ one has $U_d=0$ and also $T_{k,d}=0$ in (1.1) for $m_i=\max(1,\lceil kt_i\rceil)$ and all sufficiently large $k$. Off resonance $U_D$ has strict sign $(-1)^a$ relative to the complex orientation. In all cases

$$
\int_B|U_D(t)|=(-1)^a{\mathcal V}_{g,n}(t). \tag{10.5}
$$

Thus the integral of the absolute Weil–Petersson density is $(4\pi^2)^D|\mathcal V_{g,n}|$.

On $B$ the density $U_D(t)/\prod_i\operatorname{sinc}(\pi t_i)$, where $\operatorname{sinc}(x)=\sin(x)/x$ and $\operatorname{sinc}(0)=1$, extends continuously and is strictly positive, even at simultaneous resonances. This assertion is local on the moduli space. If one extra marking has angle $2\pi u$ and the other angles $t$ satisfy $V>0$, then locally on $\mathcal M_{g,n+1}$

$$
\lim_{u\to1}\frac{U_{D+1}(t,u)}{1-u}
=\pi^*U_D(t)\wedge\frac{d\mathrm{area}_{\rm hyp,t}}{2\pi}. \tag{10.6}
$$

Here $\pi$ forgets the last marking and only the fiberwise area form is needed.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
