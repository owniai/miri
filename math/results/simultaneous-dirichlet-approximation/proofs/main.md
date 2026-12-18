# Proof `R-LXCDW2R3`

<!-- navigation -->
[Statement](../README.md) `R-LXCDW2R3` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Here $\mathcal E_0$ consists of bounded negative psh functions with zero boundary limit and finite total mass. The class $\mathcal F$ consists of decreasing limits of such functions with uniformly bounded masses. Products use Cegrell's decreasing extension. Fix a smooth strictly psh defining function $-1\le\rho\le0$ and $\omega=dd^c\rho$. To obtain one, replace a defining function $r$ by $r+Ar^2$ in a collar, then join it by a regularized maximum to a small positive quadratic minus a constant in the interior. We suppress wedge signs.

**Approximation.** For a nonzero continuous $\mathcal E_0$ function $h$ and $\eta>0$ choose $V\Subset\Omega$ with $|h|<\eta/8$ outside $V$ and $0\le\theta\le1$ compactly supported, equal to one near $\bar V$. Choose $\alpha>0$ small with $\alpha\|h\|_\infty<\eta/8$, then $0<4\beta<\min_{\operatorname{supp}\theta}(-\alpha h)$. On a larger interior domain $W$ with $-\alpha h<\beta/4$ near its boundary take $a=(1-\alpha)h_\delta$ for a convolution satisfying $0\le h_\delta-h<\min(\beta/4,\eta/8)$. The maximum of $h,a-\beta$ agrees with $a-\beta$ near the cutoff support and pastes to $h$ outside $W$. Call it $g$.

Solve for a smooth zero-boundary strictly psh $s$ with $(dd^cs)^n=\theta(dd^ca)^n+t^n\omega^n$, $0<t<\eta/4$. Using $dd^c=(i/2)\partial\bar\partial$ throughout this calculation, Guan–Li applies to $s-\rho$ with background $dd^c\rho$ and subsolution $(A-1)\rho$ for large $A$. Comparison with $g+t\rho$ gives $s\ge g+t\rho\ge h+t\rho$. On $V$ comparison gives $s\le a+\eta/8$, since the boundary inequality holds there. Elsewhere $s\le0$. Thus $\|s-h\|_\infty<\eta$. For $h=0$ take $t\rho$.

Start with Cegrell's decreasing continuous approximants to every input. Their mixed masses converge by Proposition 5.1 with test $-1$. Scale level $j$ by $1-2^{-j}$ so successive nonzero terms have a positive gap on each compact exhaustion set. Take the above errors sufficiently small for eventual decrease on every such set, choosing decreasing $t$ for zero inputs. Local convergence of each mixed measure follows by decreasing continuity on interior subdomains.

To bound the total mass of the sum of the smooth terms, add $Nt\rho$ to the sum of the continuous potentials, where $N$ is the number of terms. The total mass of this modified potential gives an upper bound by the one-sided estimate and comparison for bounded zero-boundary functions. Include $\rho$ as a fixed summand. By Corollary 5.6 the mixed expansion is finite, so choose $t$ to make the increase arbitrarily small. Local convergence gives the opposite lower bound for each mixed total mass. Positivity of all multinomial coefficients forces convergence termwise, hence tightness.

**Boundary identity.** Let $p=q+r$ for the smooth approximants to $v,w$ with $q$ approximating $v$. Set $H=dd^cp$, $Q=dd^cq$, $f=q/p$, $D_a=da\,d^ca$, $L=Q-fH$. The ratio lies in $[0,1]$ and extends smoothly by the nonvanishing normal derivative of $p$. For $2\le k\le n$ put $T=H^{k-2}\omega^{n-k}$. Every smooth $\chi$ on the closure satisfies

$$
\int p^2D_f\,dd^c\chi\,T+2\int\chi(-p)D_f H T=-\int\chi L^2T.
$$

Indeed $B=(q^2/p)H-qQ$ satisfies $dd^c B=2pD_f H-L^2$. Both $B$ and the tangential restriction of $d^cB$ vanish on the boundary, using $d^cq=f\,d^cp$ and $Q=df\,d^cp+fH$ after restriction. Integrating twice and then integrating the $H,Q$ terms of $\int B\,dd^c\chi\,T$ once gives the identity since $D_q-d(q^2/p)d^cp=p^2D_f$ after pairing with forms of complementary bidegree. Diagonalizing $Q$ relative to $H$ gives $|L^2T|\le H^2T$.

**Descent through mixed degrees.** For $1\le k<n$ put $P=H^{k-1}\omega^{n-k}$. Uniformly in the approximation,
$\int(D_p+D_q+p^2D_f)P\le C$.
Indeed $p^2D_f\le2(D_p+D_q)$ and $\int D_q P=\int(-q)QP\le\int D_pP=\int(-\rho)H^{k+1}\omega^{n-k-1}$ by integration by parts. On each fixed compact subset $-p$ is eventually bounded below by a positive constant by upper semicontinuity and local decrease.

We prove for every compact $K\Subset\Omega$ and every $\delta>0$ that
$\int_{K\cap\{p>b+\delta\}}p^2D_f H^{k-2}\omega^{n-k+1}\to0$
by descending from $k=n$ to $2$. Choose a nonnegative smooth convex $\phi$ zero on $(-\infty,0]$ with positive derivative on $(0,\infty)$. Use $\chi=\phi(p-b+\delta\rho/4-\delta/4)$. It is uniformly bounded and psh, with $dd^c\chi\ge c_\delta\omega$ where $p>b+\delta$. At the top degree $\int\chi H^n\to0$. Indeed on each compact subset dominate $\chi$ by the corresponding continuous test at a fixed earlier stage using eventual decrease, pass to the weak limit with a compact cutoff, then let the earlier stage increase. The limiting test vanishes on $\{u\le b\}$. Tightness removes the compact cutoff. The boundary identity gives the assertion.

For $k<n$ let $\xi=\theta\chi$ with a fixed smooth interior cutoff. Since $L=d(p\,d^cf)+df\,d^cp$ and $dL=-df H$, integration by parts and $-H\le L\le H$ bound $|\int\xi L^2 T|$ by a constant times

$$
\int \big(|p|\,|df|_P |d\xi|_P+|\xi|(-p)|df|_P^2+|\xi|\,|df|_P|dp|_P\big).
$$

Here $|da|_P^2$ denotes the density of $D_aP$ against ordinary volume. The mixed pairings are bounded by Cauchy–Schwarz since $-P\le LT\le P$. All terms are supported inside $\operatorname{supp}\theta\cap\{p>b+\delta/4\}$ and $\int D_\xi P\le C_{\theta,\delta}\int(\omega+D_p)P$ is bounded. Thus the preceding degree, with $\delta/4$, makes the entire expression tend to zero. Remove $\theta$ by tightness and $|L^2T|\le H^k\omega^{n-k}$. Apply the boundary identity again. This proves the descent.

The energy bound for $k=1$ makes the smooth ratios locally bounded in $W^{1,2}$. Their bounded pointwise almost everywhere limit is $v/u$. On $K\cap\{u>b+2\delta\}$ the smooth sums eventually satisfy $p>b+\delta$. Weak lower semicontinuity on this measurable set and the last descent step give a zero gradient there. Exhaust and let $\delta$ decrease to zero.

**Notes** The cutoff is differentiated only once in the signed error estimate. Its derivative is bounded in the mixed energy integral, with no uniform smooth norm assumed. The argument does not require openness of the strict superlevel set.

**References**

- [Cegrell (2004), Theorems 2.1, 4.2 and 4.5, Proposition 5.1 and Corollary 5.6](https://www.numdam.org/item/AIF_2004__54_1_159_0.pdf) — Continuous decreasing approximation and mixed mass estimates, including constant test $-1$ in Proposition 5.1.
- [Guan–Li, Theorem 1.2](https://arxiv.org/abs/0906.3548v1) — Apply the Dirichlet theorem with background proportional to $dd^c\rho$ and unknown $b-\rho$.
