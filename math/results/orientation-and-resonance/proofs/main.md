# Proof of the inverse pairing and signature at arbitrary cone angles `R-VE5JGQZ4`

<!-- navigation -->
[Statement](../README.md) `R-VE5JGQZ4` · [T-KZVZAFY2](../../../theory/cone-surface-currents.md) · [Q-DOZ4B1S9](../../../public-questions/general-angle-volumes.md) · [Q-9G9I6NJK](../../../public-questions/chen-mullane-higher-angles.md) · [Q-WV3A65T4](../../../public-questions/cone-wall-crossing.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-VHGAOMWN](../../flat-area-comparison/proofs/main.md) — Identify the dual metric for small angles, continue the developing centers and use integrability of the top power.
- [R-VHGAOMWN.D2](../../flat-area-comparison/supporting-results/I-D2/proofs/main.md) — Use the real-analytic dependence in (6.1) and the local barriers (6.2), including cusp limits.
<!-- /inputs -->

**Argument** The inverse form detects the individual crossings even when the determinant vanishes to high order. First fix the curve and take positive angles. If all $t_i<1/2$, the horizontal calculation in the flat area comparison gives

$$
 A(v,v)=\int_C|\mu_v|^2 e^\phi\,dx\,dy
$$

for the harmonic representative $\mu_v$. Indeed $\omega_t(v,\mathrm i v)=2A(v,v)$ on real tangent vectors. Since $e^\phi\bar\mu_v$ is a holomorphic quadratic differential with at most simple poles, the dual Hermitian form on $H^0(C,K_C^2(\sum x_i))$ is the indicated Petersson integral. For $n=0$ the same identity follows by the horizontal computation without disk cutoffs, using the unmarked normalization of the comparison theorem. In particular the $D=0$ case needs no matrix inversion.

**Continuation of the inverse.** In a marked disk send the limiting value of the developing map to zero in the unit disk. Write it as $z^{t_i}h(z)$, $h(0)\ne0$, and put $H=t_i h+zh'$. The centered frame can be chosen real analytically in the positive angles even at an identity peripheral: use the fixed point of the normalized traceless part in the comparison proof. It is the developing center by continuity. Indeed the upper barrier preceding (6.2) bounds the remaining radial length from radius $r$ by $O(r^c)$ locally uniformly for $t_i\ge c>0$. This also gives continuity when other angles tend to cusps. Cauchy's formula on a fixed circle gives the same dependence for $h$ and its Taylor coefficients. Shrink the disk to keep $H$ nonzero.

In the area integral on $|z|<R$ write

$$
 |Q|^2 e^{-\phi}=|z|^{-2t_i}
 \left|\frac{zQ}{2H}\right|^2(1-|z|^{2t_i}|h|^2)^2,
 \qquad \frac{zQ}{2H}=\sum_{j\ge0} c_j(Q)z^j .
$$

The terms containing $|z|^{2t_i}$ inside the square are integrable and real analytic in positive angles. For the first term angular integration gives

$$
 \pi\sum_{j\ge0}|c_j(Q)|^2\frac{R^{2(j+1-t_i)}}{j+1-t_i}.
$$

Take $R$ smaller than the common radius of holomorphy. The series after removal of the finitely many local poles is real analytic by geometric convergence, also in a small complexification of the real parameters. The integrable terms satisfy the same assertion by a power bound with a margin. This defines a meromorphic continuation in real parameters, independent of the disks and frames by uniqueness. For ordinary convergence one needs $\operatorname{ord}_0(zQ)\ge\lfloor t_i\rfloor$ at each positive mark. On this subspace all obstructing Taylor coefficients vanish identically as the unit $1/(2H)$ varies, so continuation agrees with the ordinary integral.

Let $P$ denote the continued dual form. By the analytic dependence in (6.1), the matrix identity that $P$ is dual to $A$ continues from the small-angle locus: clear the denominators, for example by multiplying by $\prod_i\sin(\pi t_i)$, and use the connected positive simplex. This proves invertibility away from positive integral turns. At a cusp take the limit. The lower barrier in (6.2), or the fixed smaller metric obtained by slightly increasing all the angles, bounds $|Q|^2e^{-\phi}$ at that mark by $C|z|^{-2\epsilon}$ with $0<\epsilon<1$. Thus these integrals are continuous there, as are the regular parts at all other disks. The metric, the comparison form and these expressions vary continuously also in smooth family charts.

**Analyticity along a cusp face.** Fix the cusp set and the curve. Write $f=d\mathrm{area}_{\rm hyp}/dA_0$ in a smooth conformal background, with $\Delta_0$ nonpositive. For some $p>1$, $L=-\Delta_0+2f$ has a bounded weak inverse from $L^p+fL^\infty$ to $L^\infty$. Indeed use the energy space $H^1\cap L^2(f\,dA_0)$ with squared norm $\int(|\nabla v|^2+2f|v|^2)dA_0$. This controls $H^1$ by Poincaré and a disk on which $f$ is bounded below. Both summands of the data are continuous functionals there by two-dimensional Sobolev embedding and finite area. For real data $g+fw$ compare the weak solution in both directions with

$$
(-\Delta_0+2f_*)^{-1}|g|+\|w\|_\infty/2,
$$

where $f_*\le f$ is obtained by slightly increasing every angle. Choose $p>1$ close enough to one for the all-positive $W^{2,p}$ inverse in the local concentration proof at $f_*$. The comparison function is nonnegative and bounded; testing by positive parts gives the required estimate. Complexify by linearity.

For increments $\eta$ of the positive turns put $S=\sum\eta_i\chi_i\log|z_i|^2$ with disjoint cutoffs equal to one near those marks and zero near the cusps. Write the change of log density as $S+v$. The equation for $v$ is

$$
v=L^{-1}\big[\Delta_{0,\rm off}S-2f\{(e^S-1)e^v+e^v-1-v\}\big],
$$

where the first term omits the point masses and is smooth. Shrinking $p$ if necessary, $f(e^S-1)$ is analytic into $L^p$ by the positive cone exponents with a margin. The remaining nonlinear term uses $fL^\infty$. The right side is analytic in $(\eta,v)$ on a neighborhood of zero in parameter space times $L^\infty$, with zero $v$-derivative there. The implicit function theorem gives a bounded analytic correction. For real increments it is the metric correction: the latter is bounded and of finite energy after subtraction of $S$ by the estimates following (6.2); testing the difference equation with the difference, using logarithmic cutoffs at the marks, gives uniqueness by monotonicity. Interior elliptic regularity upgrades the dependence on closed subdisks off the marks (bootstrap the equation for the complexified solution). The frame and circle argument therefore applies at every positive mark on this face. On a cusp disk the inverse integrand is its fixed integrable value times $e^{-v}$, analytic in $L^1$. This proves the asserted continuation along the face.

**Simultaneous crossings.** At the point in question let $I$ consist of the $b$ resonant marks, with turns $p_i$. Put $s_i=p_i-t_i$ in a neighborhood and use $\ell_i=c_{p_i-1}$ at mark $i$. There

$$
 P(Q,Q)=\pi\sum_{i\in I}\frac{|\ell_i(Q)|^2}{s_i}+P_0(Q,Q)
$$

with $P_0$ continuous across the walls. The $\ell_i$ are independent. In fact the $p_i$ jets of $zQ$ at all these marks can be prescribed: the obstruction is dual to sections of $T_C(-\sum_j x_j+\sum_{i\in I}p_ix_i)$, of degree $-K+\sum_{i\in I}p_i<0$. Multiplication by the units $1/(2H)$ preserves jet surjectivity.

Use a varying cotangent basis whose first $b$ coordinates are the $\ell_i$, with dual tangent basis starting with these vectors. With $A(v,w)=v^T A\bar w$ and the same convention on covectors, write $M=P^T$, so the identity to continue is $AM=I$. In the moving basis put $S=\operatorname{diag}((s_i)_{i\in I},1,\ldots,1)$. Then $R=MS$ extends continuously, $AR=S$, and at the crossing $R=\left(\begin{smallmatrix}\pi I&*\\0&B\end{smallmatrix}\right)$. The first columns force $Ae_i=0$; then $A_{22}B=I$. Hence $R$ stays invertible and $A=SR^{-1}$, so $\det A/\prod s_i=1/\det R$ extends without a restriction on the relative rates of approach. On the complement of the walls elimination of the bounded invertible block leaves $\operatorname{diag}(\pi/s_i)+O(1)$; its inertia is that of the diagonal since $\min_i|\pi/s_i|\to\infty$.

Along a generic path increasing the angles from small positive values to nonresonant ones each crossing changes one positive direction to a negative one. Cusp values follow by continuity without a crossing at zero. Approaching a simultaneous resonance from below removes exactly $b$ positive directions. This yields the signature, (10.5) by integrability from (1.1), and the positive continuous quotient since each sinc factor has a simple zero with the corresponding sign change. Off resonance closedness follows from the relative cup pairing, or from (6.1).

**One ordinary marking.** At $u=1$ the form is pulled back from the curve without that marking: the metric is unchanged and the representation factors through the filled surface. First assume no other resonance. Use a coordinate $z$ for the last point moving in a fixed fiber. A velocity $v$ pairs with $Q$ as $-\pi v\,(zQ)(0)$ by integrating $Q\bar\partial(\chi v)$ with $\chi=1$ near zero and supported in the disk. At the limit the tangent vector $\ell$ for the pole is therefore $-1/(2\pi H(0))$ times the unit coordinate velocity. In the moving dual basis the first diagonal entry of $A$ is $(1-u)/\pi+O((1-u)^2)$ and its off-diagonal entries in this row are $O(1-u)$ by block inversion. For the determinant relative to the coordinate velocity the resulting factor is $4\pi |H(0)|^2(1-u)$, since the change of basis has the indicated limit. As $e^{\phi(0)}=4|H(0)|^2$, inserting $\mathrm i\,dz\wedge d\bar z/(4\pi^2)$ gives (10.6). At other simultaneous resonances both sides vanish; the continuous quotient also gives the joint limit if the other angles vary.

**Finite orders.** For large $k$, exactly the $b$ resonant markings satisfy $k\mid m_i$. Label the $N$ simple zeros. On the canonical cover let $\lambda^k=q$ after pullback; the cover is connected by a simple zero. At ramification index $e=k/\gcd(k,m_i)$ the root order is $m_i/\gcd(k,m_i)-1\ge0$. Take the faithful character of $\lambda$. In a triangulation downstairs with all labels among the vertices, each open cell contributes one copy of the character upstairs except the $n+N-b$ vertices with nontrivial stabilizer. As $H^0,H^2$ are trivial representations, the absolute $H^1$ eigenspace has complex dimension $2g-2+n+N-b=r+D-b$. The area is its Hermitian intersection norm $(\mathrm i/2k)\int\lambda\wedge\bar\lambda$ evaluated on the absolute period. These periods vary holomorphically by integration away from the branch points along locally fixed paths, as in Costantini–Möller–Zachhuber, §2. Scaling $q$ scales them locally by a $k$th root. The log-norm curvature thus pulls back from positive lines in a space of projective dimension $m+D-b$. This upper bound on rank suffices to give the finite-order vanishing.

**References**

- [Method] [Costantini, Möller and Zachhuber, The area is a good enough metric](https://arxiv.org/abs/1910.14151v3) — §2, pp. 5–7: canonical covers, area and eigenspace periods.
- [Comparison] [Mondello, Poisson structures on the Teichmueller space of hyperbolic surfaces with conical points](https://arxiv.org/abs/0812.1602v2) — Theorem 1.1, Theorem 1.2 and Corollary 1.3, pp. 2–3: holonomy and comparison of the dual pairings where the integrals converge. Here the continued inverse also acts on the divergent directions off resonance.
- [Comparison] [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — (8), Theorem 1.5 and §1.3, pp. 4–5: the volume divided by sines and the geometric problem at integral turns. The sinc normalization also removes the artificial singularity at zero; pointwise continuation alone does not commute with integration over moduli.
- [Comparison] [Sauvaget, Volumes of moduli spaces of flat surfaces](https://arxiv.org/abs/2004.03198v4) — (2), Lemma 1.1 and (9), pp. 2, 8–9: determinant sign for nonintegral flat angles. For the free zeros the $N$ additional angles $1+1/k$ contribute twice to the parity, through the number of marks and the sum of floors.
