# Proof `R-Z8KSNS3C`

<!-- navigation -->
[Statement](../README.md) `R-Z8KSNS3C` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-7G0GLGWL](../../failed-extension-certificate/proofs/main.md) — A failed extension yields finitely many strict inequalities which persist under the chosen subnet.
- [R-5EWYXAQK](../../finite-extension-discrepancy/proofs/main.md) — Compute the exact discrepancy loss under Gauss truncation and bound discrepancies at the limit.
<!-- /inputs -->

**Argument** Induct on $n$. A nontrivial valuation in dimension one has positive rational rank, so the assertion there is vacuous. Write $R_0=k[x_1,\ldots,x_{n-1}]$, $L=\operatorname{Frac}R_0$, $z=x_n$, $u=v|_L$, and $c=\sup_{a\in\overline L}v(z-a)$ on a chosen extension. The discrepancy decomposition for the standard coordinate forms gives $A(v)=A(u)+c$, so $0<v(z)\le c<\infty$ and $A(u)<\infty$. Factoring in $z$ over $\overline L$ gives $v(\partial_z^j f)\ge v(f)-jc$, since each differentiated product loses at most $j$ linear factors.

For $0<s<c$ outside the rational span of $v((\operatorname{Frac}R)^\times)$, let $v_s$ be obtained by substituting $z+T$ and taking the Gauss valuation of weight $s$ on $T$ over the original valued field. Such $s$ exist arbitrarily near $c$ since a finite-dimensional rational span is countable. For $a\in\overline L$ the new value of $z-a$ is $\min(v(z-a),s)$. The distance supremum becomes $s$, so $A(v_s)=A(u)+s$. The coordinates retain positive values, hence the center stays at the origin. For a polynomial $f$ let $m_s(f)$ count the roots $a$ of $f$ in the last variable with $v(z-a)>s$, including multiplicities. Each nonzero $z-a$ lies in an algebraic extension of $\operatorname{Frac}R$, so its value belongs to the original rational span by its algebraic relation. In each linear factor after substitution the minimum is unique. Hence the least weighted Taylor term of $f$ is unique, of degree $m_s(f)$ in $T$, and

$$
0\le v(f)-v_s(f)=\sum_a (v(z-a)-s)_+\le(c-s)m_s(f).
$$

Here $x_+=\max(x,0)$. If for some such $s$ with $c-s<t_*$ one has $m_s(f)\le\epsilon\deg f$ for all $f$, take $t=c-s$ and $w=v_s$ for every $H$. Suppose instead that no such truncation works for all polynomials. Then, with $b=\min(\epsilon,1/2)$, for every admissible $s$ sufficiently close to $c$ there is a polynomial $P$ of positive degree $d$ with $m=m_s(P)\ge bd$. Powers make $d$ arbitrarily large while preserving this ratio. For $0\le j\le m$ the unique least term survives differentiation and shifts to row $m-j$, so $v_s(\partial_z^jP)=v_s(P)-js$.

**The base has deficient rank.** Suppose to the contrary $\operatorname{ratrk}u=n-1$. Then $v$ has the same rational rank. The value groups on $\overline L$ and $\overline L(z)$ are equal since the first is divisible and the second lies in the same rational span by algebraicity of $\overline L(z)/L(z)$ and equality of the ranks of $u$ and $v$. Both residue fields are $k$, by algebraicity of residue extensions. Thus one can subtract from any $z-a$ an element of $\overline L$ with the same initial term, first matching its value and then its residue. In particular $c$ is not attained.

Fix a large integer $B$. The set $S$ of values of nonzero polynomials of total degree at most $B$ has size $\binom{B+n}{n}$. Distinct values give independent vectors, and each successive quotient has dimension one since the residue field is $k$. For $B$ large, $S$ spans the full rational value space since polynomial values generate the value group. Choose one representative per value and then $s$ close enough to $c$ that $v_s$ preserves their values, possible by nonattainment. In rational coordinates for the value space $S$ has affine dimension $n-1$ since $0\in S$. Triangulate its convex hull with every point a vertex, inserting points successively by subdividing the containing face and adjacent simplices. There are at least $|S|/n$ top simplices. For each simplex take positive integral combinations of its vertices with coefficients summing to $\ell$. These give distinct points of the $\ell$-fold sumset $\ell S$: after division by $\ell$, the barycentric coordinates distinguish points within a simplex, and the relative interiors of distinct top simplices are disjoint. Thus $|\ell S|\ge(|S|/n)\binom{\ell-1}{n-1}$.

Choose $P$ for this $s$. Multiply each $\partial_z^jP$, $0\le j\le m$, by one product of $\ell$ representatives for each element of $\ell S$. There are $(m+1)|\ell S|$ products, all of degree at most $d+\ell B$. Their $v_s$-values are distinct because the derivative values lie in distinct cosets of the original rational span. Therefore $(m+1)|\ell S|\le\binom{d+\ell B+n}{n}$. Along powers of $P$ set $\ell=\lfloor d/B\rfloor$, divide by $d^n$ and let $d\to\infty$. This gives $b|S|/B^{n-1}\le 2^n$, impossible for arbitrarily large $B$.

**One protected determinant.** The restriction $u$ is centered at the origin and has residue field $k$. Apply induction to $u$ with $\epsilon_0=b\epsilon/1000$ to choose $t<t_*$ so small that $\eta=\epsilon t<\min_i v(x_i)/2$. Put $\eta_0=\epsilon_0t$. We now fix $H$ of degree $h>0$. Constant tests require only the lower bounds and may be replaced by any nonconstant test. Choose an admissible $s$ with $0<c-s<\min(t_*,\eta_0)$. Take $P$ as above, allowing powers, and put $D=4d$, $J=\lfloor D/(3h)\rfloor$.

For an $L$-basis $B=(B_i)_{i=0}^D$ of $L[z]_{\le D}$ with columns in $R$ of total degree at most $D$, compute $\det B$ in $1,z,\ldots,z^D$. Minimize up to error one the quantity

$$
\sigma(B)=u(\det B)-\sum_i v(B_i).
$$

Its infimum is finite since Taylor translation $z\mapsto z+T$ preserves the determinant and the derivative bound gives $\sigma(B)\ge-cD(D+1)/2$. Start with such a basis $B^0$. We may insert the $m+1$ columns $E_j=H^J\partial_z^j P$ at a cost of at most $(m+1)(c-s)D$ in $\sigma$.

Indeed, in the Taylor matrix of the $E_j$ the unique least weighted rows are $r_j=Jm_s(H)+m-j$. They are distinct and below $D$. The minor on those rows has value $\sum_j v_s(E_j)-s\sum_jr_j$, since exactly one determinant term attains the minimum. Write $E=B^0M$ over $L$. Cauchy–Binet and the lower bound on the Taylor minors of $B^0$ give a column set $I$ of size $m+1$ with

$$
\sum_{i\in I}v_s(B_i^0)+u(\det M_I)\le\sum_jv_s(E_j),
$$

where $M_I$ uses the rows in $I$. Indeed some term in the expansion has value at most that of the sum. Replacing columns $I$ by $E$ multiplies the determinant by $\pm\det M_I$. Since $v_s(B_i^0)\ge v(B_i^0)-(c-s)D$ and $v(E_j)\ge v_s(E_j)$, the resulting basis $B$ has the asserted cost.

Every allowed determinant belongs to $R_0$ and has degree at most $D(D+1)$ by expansion. Apply the inductive choice of $t$ with the single test $\det B$. Obtain $u_D$ with $A(u_D)\le A(u)-t$, the lower bound $u_D(g)\ge u(g)-\eta_0\deg g$ for every nonzero $g\in R_0$, and $u_D(\det B)\le u(\det B)+\eta_0D(D+1)$. For any other allowed basis $C$, put $\sigma_D(C)=u_D(\det C)-\sum_i v(C_i)$. The columns retain their original values in this definition. The uniform lower bound at $\det C$ and the upper bound at $\det B$ give

$$
\sigma_D(B)-\sigma_D(C)\le1+(m+1)\eta_0D+2\eta_0D(D+1).
$$

**Excluding the extension obstruction.** Along a cofinal subnet take a pointwise limit $u'$ of the $u_D$. Indeed $0\le u_D(g)\le A(u)\deg g$ for each fixed nonzero $g\in R_0$. Replacing one coordinate by $g$ in the logarithmic wedge test gives $u_D(\partial_i g)\ge u_D(g)-A(u_D)$ since the other coordinates have nonnegative values. Iterate to a nonzero constant. Product compactness now applies, and the valuation laws pass to the limit, hence to fractions. Coordinate values stay positive. The supremum of logarithmic wedge tests is lower semicontinuous, so $A(u')\le A(u)-t$.

An extension of $u'$ from the finite certificate criterion with parameters $v,c,\eta,H$ would have all the desired bounds, including $A(w)\le A(u')+c$. The coordinate lower bounds force its center to be the origin. If it does not exist, there is a finite identity

$$
1=\sum_i a_i f_i H^{-j_i},\qquad u'(a_i)+v(f_i)-j_i v(H)>\eta(\deg f_i+j_i h),
$$

with $a_i\in L^\times$, $0\ne f_i\in R$ and $j_i\ge0$ integral. Terms of zero cost $\deg f_i+j_i h$ are constants in the last variable of positive $u'$-value. Move them to the left and divide by the resulting element of value zero. All remaining costs are positive integers. Since the identity is fixed and the inequalities are strict, they hold simultaneously with $u_D$ in place of the limiting valuation for all sufficiently late terms of the subnet.

In the resulting sum, repeatedly multiply each term by the identity, stopping along each branch as soon as its cumulative cost reaches $D/8$. Costs add under products. Since the original identity is fixed, for large $D$ the resulting terms $a f H^{-j}$ have costs in $[D/8,D/4]$ and satisfy the strict inequality with $u_D$. In each column $E_l$ this gives a sum of terms $aF$ with

$$
F=fH^{J-j}\partial_z^lP,\qquad u_D(a)+v(F)>v(E_l)+\eta D/8.
$$

Here $jh\le D/4$ gives $j\le J$ and $\deg F\le D/4+D/3+D/4<D$. Expand the determinant simultaneously in the $m+1$ replaced columns. Some nonzero term $(\prod_l a_l)\det C$ has $u_D$-value at most $u_D(\det B)$. Its columns form an allowed basis. Adding the displayed inequalities gives $\sigma_D(B)-\sigma_D(C)>(m+1)\eta D/8$. This contradicts the previous upper bound since $m\ge bD/4$, $\eta_0=b\eta/1000$ and $D$ is unbounded. The extension exists for the prescribed $H$, with $t$ fixed before its choice.

**Notes** The drop $t$ precedes the test $H$. The base perturbation may vary with the determinant. Only the fixed finite obstruction is passed to the subnet. This lemma does not use the real-boundary consequence or the quasi-monomiality statement.

**References**

- [Jonsson–Mustaţă, 1011.3699v3, §5.2](https://arxiv.org/abs/1011.3699v3) — Discrepancy on affine space.
