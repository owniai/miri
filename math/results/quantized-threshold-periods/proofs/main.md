# Proof `R-AHFI9TZL`

<!-- navigation -->
[Statement](../README.md) `R-AHFI9TZL` · [Q-ZIBSGFCM](../../../public-questions/periods-of-quantized-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-D99ADVYX](../../tensor-product-basis-divisors/proofs/main.md) — Control arbitrary paired adapted bases on the product divisor.
<!-- /inputs -->

**Argument** For $N=h^0(X,kL)$ the quantized threshold is the infimum of log canonical thresholds of $(kN)^{-1}\sum \operatorname{div}(s_i)$ over bases of $H^0(kL)$. Equivalently $\delta_k=\inf_v A_X(v)/S_k(v)$ over divisorial valuations, where $S_k$ is the mean order of an adapted basis divided by $k$. Indeed such a basis maximizes the order of the basis divisor for each fixed $v$.

**Construction.** Put $b=2q$, $u=4q^2-1$, $h=u-b-2$, $r=u-qb=2q^2-1$. On $\mathbf P^{u-1}\times B$ with $B=\mathbf P^b$ write $\xi,H$ for the two hyperplane classes and define

$$
Q_i(x)=\sum_{j=1}^u x_j^q/(i+j),\qquad A_i(y)=y_i^b,\qquad 1\le i\le b+1 .
$$

Let $X$ be the locus $Q(x)\in\mathbf C A(y)$. This is the zero scheme of a section of $(\mathcal O_B^{b+1}/\mathcal O_B(-bH))\otimes\mathcal O(q\xi)$, where the subbundle is given by $A$. On it $Q+zA=0$ determines a section $z$ of $q\xi-bH$.

All square minors of the Cauchy matrix $C=(1/(i+j))$ are nonzero, so any $b+1$ columns of $[C\mid I]$ are independent. On $z=0$ a solution has at least $b+2$ nonzero $x$ coordinates, giving full Jacobian rank for $Q$. Off $z=0$ normalize $z=1$ in homogeneous coordinates. The nonzero coordinates in $(x,y)$ number at least $b+2$, so the derivatives of the nonzero powers again give full rank. These tests can be done on the coordinate cones with $x,y\ne0$ before the smooth quotient by the two scalings. Each fibre over $B$ is the inverse image of a codimension-$b$ linear subspace by the finite coordinate power map, hence a positive-dimensional complete intersection, connected by the Koszul resolution. Thus $X$ is smooth connected of dimension $u-1$. Adjunction gives $-K_X=r\xi+H$, very ample. The smooth divisor $F=(z=0)$ is $Z\times B$ with $Z=(Q=0)\subset\mathbf P^{u-1}$, a connected complete intersection of dimension $h$ with $-K_Z=(r-q)H_Z$.

The coordinate $q$th powers on $Z$ give a finite Galois map onto $\mathbf P^h$, with branch boundary the $u$ coordinate hyperplane sections of coefficient $1-1/q$. They are in general position by the same minors. Their total weight falls short of $h+1$ by $(r-q)/q>0$. At any codimension-$j$ intersection the sum is $j$ times one weight, strictly below $j/(h+1)$ times the total. Fujita's criterion yields K-stability of the pair, and the canonical bundle formula for the cover and Zhuang's result yield K-semistability of $Z$. Also $B$ is K-semistable.

**Computing the threshold.** At order $j$ along $F$, the class $-kK_X-jF$ has bidegree $m=rk-qj$, $\ell=k+bj$. For $m\ge0$ restriction to $F$ is onto, since sections of $\mathcal O_Z(m)$ lift to the ambient projective space by the complete intersection resolution. For $m<0$ there are no sections on a general fibre over $B$. Thus the graded blocks are exactly $H^0(Z,mH_Z)\otimes H^0(B,\ell H)$ for $0\le j\le\lfloor rk/q\rfloor$. Let their dimensions be $n_j$, put $N=\sum n_j$, $T=\sum jn_j$ and $\beta=kN/T$.

The Hilbert polynomials and Riemann sums give $\lim\beta^{-1}$ as the mean of $s$ on $[0,r/q]$ with density proportional to $(r-qs)^h(1+bs)^b$. The shift $v=s+1/b$ produces the density $v^b(R-v)^h$ on $[0,R]$ conditioned on $v\ge1/b$, where $R=r/q+1/b$. Before conditioning the mean is $R(b+1)/(h+b+2)=1+1/b$ by integration. Conditioning increases it strictly, so $\beta$ tends to a positive limit less than one.

Fix any $v$ divisorial over $X$. Choose a basis simultaneously adapted to $v$ and $\operatorname{ord}_F$ by splitting the two flags. Its basis divisor $D_k$ satisfies $\beta D_k=F+G_k$ with $G_k$ effective and $F$ absent. Restriction of $G_k$ to $F$ is a sum of the average basis divisors of the tensor blocks, with coefficients $c_j=\beta n_j/(kN)$. Their weighted degrees satisfy

$$
\sum c_jm=r\beta-q,\qquad \sum c_j\ell=\beta+b.
$$

These lie below $r-q$ and $b+1$ by fixed margins at large $k$. For the constant $C$ of the weighted tensor-product result, the limsup of $C(H^0(Z,mH_Z))/m$ is at most $1/(r-q)$ by K-semistability, homogeneity and convergence of quantized thresholds. The bound on $B$ is $1/(b+1)$. In each sum the finitely many degrees below any fixed cutoff contribute $O(\sum c_j)=O(1/k)$. Hence both weighted strict inequalities hold for every sufficiently large $k$, independently of $v$.

The tensor-product bound gives klt on $F$, so $F+G_k$ is plt near $F$ by inversion of adjunction. The class $-(K_X+\beta D_k)\sim_{\mathbf Q}(1-\beta)(-K_X)$ is ample. The connectedness theorem gives a connected non-klt locus. Equivalently, by Nadel vanishing, the constants surject onto the global sections of the quotient by the multiplier ideal. It equals $F$ in a neighbourhood of $F$, hence globally. Thus $\beta D_k$ is log canonical everywhere. This proves $\beta S_k(v)\le A_X(v)$ for all $v$ and equality for $\operatorname{ord}_F$. In particular $\delta_k=kN/T$.

**Period.** The Hilbert series of $Z$ gives

$$
T=[s^{rk}]\,\frac{(1-s^q)^{b+1}}{(1-s)^u}
             \sum_{j\ge0} j\binom{k+bj+b}{b}s^{qj}.
$$

The summand is polynomial in $j$ of degree $b+1$ and leading coefficient $b^b/b!$. Thus the series has highest pole term $b^b(b+1)/(1-s^q)^{b+2}$ by differentiating the geometric series. After multiplication, each $q$th root of unity $\zeta$ other than one gives a simple pole. The contribution at $1$ is polynomial in $k$ because the partial fraction coefficients there are polynomial in $k$. For large $k$,

$$
T=P(k)+\frac{b^b(b+1)}q\sum_{\zeta^q=1,\ \zeta\ne1}
                   \frac{\zeta^{-rk}}{(1-\zeta)^u}.
$$

Here $kN$ is eventually polynomial of degree $u$ and the limit of $\beta$ forces $\deg P=u$. Because $r\equiv-1\pmod q$, all nonzero frequencies occur. The finite sum therefore has least period $q$. Subtracting $kN/P(k)$ from $\delta_k$ and multiplying by $k^u$ yields along each residue class a limit equal to the finite sum times a fixed nonzero constant. This gives the first varying coefficient and excludes any smaller modulus even for eventual rational formulas.

**Curve.** On a smooth genus-two curve let $L=K_C^3\otimes\eta$ for a torsion line bundle of order $d>1$. For $M=L^k$, $m=6k$ and $N=m-1$, all prime orders are at points. Riemann–Roch gives $h^0(M(-jP))=N-j$ for $j\le m-3$. Relative to the ordinary sequence $0,\ldots,N-1$ the remaining terms of $\sum_{j\ge1}h^0(M(-jP))$ can each add one, precisely for $M(-(m-2)P)=K_C$, $M(-(m-1)P)$ effective and $M=\mathcal O_C(mP)$ respectively. All three occur together exactly when $2P$ is canonical and $M=\mathcal O_C(mP)$. Such a point exists precisely for $d\mid k$, by the ramification of the canonical double cover. Hence $\delta_k^{-1}=3-1/k+W_k/(k(6k-1))$ where the maximum excess $W_k$ equals three when $d\mid k$ and is at most two otherwise. No constant second-order coefficient works, and inversion preserves the existence of such an expansion since the leading term is nonzero.

**Notes** Fujita v1 Theorem 1.5(2) uses strict inequalities on all proper intersection strata. In general position each codimension-$j$ stratum lies on exactly $j$ hyperplanes, so equal weights reduce every such test to $u>h+1$. The coordinate power map is finite Galois with the required canonical pullback in Zhuang Corollary 4.13(1). Blum–Jonsson v2 Theorems A–C give convergence, the Fano criterion and the divisorial formula. Corollary 3.6 is uniform over valuations of linear growth. The proof uses the smooth product restriction argument and no assertion comparing Gibbs and stability thresholds. Fixed divisible subsequences are compatible with this obstruction.

**References**

- [Question + Comparison] [Jin–Rubinstein, Problem 1.2 and Corollary 2.12, pp. 3, 10](https://arxiv.org/abs/2406.18969v2) — The problem asks for a full expansion with coefficients independent of the level. The corollary gives such an expansion for ample toric line bundles.
- [Fujita, Theorem 1.5(2)](https://arxiv.org/abs/1709.08213v1) — for hyperplane arrangements.
- [Zhuang, Corollary 4.13(1)](https://arxiv.org/abs/2004.09413v3) — K-polystability under finite log crepant Galois covers, attributed there to Liu–Zhu, Theorem 1.2.
- [Blum–Jonsson, Theorems A–C and Corollary 3.6](https://arxiv.org/abs/1706.04548v2) — for convergence, the Fano criterion, the valuation formula and the uniform comparison.
