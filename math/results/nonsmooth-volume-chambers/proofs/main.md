# Proof `R-5YNZ37HC`

<!-- navigation -->
[Statement](../README.md) `R-5YNZ37HC` · [Q-5HT4VRZE](../../../public-questions/smoothness-of-volume.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-YKBE6GL2](../../complete-intersection-binary-forms/proofs/main.md) — Use the explicit chamber cubic, the positive cone and the integral changes of basis.
<!-- /inputs -->

**Argument** On the complete intersection threefold $Y$ of the binary-form calculation take $H=(1,1,1)$ and $L=(2,3,4)$. Let $X=\mathbf P_Y(\mathcal O\oplus\mathcal O(-H))$ in the quotient convention with projection $\pi$ and tautological class $\xi$. The direction $\xi+\pi^*L$ is ample since both $L$ and $L-H$ are ample. Write $V$ for the threefold volume. For $l>0$ the fourfold volume satisfies

$$
\mathcal V(l,D)=\operatorname{vol}_X(l\xi+\pi^*D)=4\int_0^l V(D-tH)\,dt .
$$

Indeed for rational data and divisible $m$ the section dimension is the sum of $h^0(Y,mD-jH)$ for $0\le j\le ml$. On any fixed rational partition clear all denominators and use monotonicity in $j$ to bound the sum from both sides by endpoint sums. Divide by $m^4/24$ and pass to the limit using volume asymptotics only at the finitely many endpoints. Refining the partition and using continuity proves the formula, also for real classes.

Take $D$ in the positive octant with $D,H,L$ independent. Require the segment $D-tH$ to exit the positive definite cone at a nonzero rank-one matrix $Z=D-t_0H$ with $0<t_0<l$. These open conditions hold for $D=(2,1,1)$ and $l>1$. The integral is positive and these parameters give a full open set by the projective bundle formula. Weak Lefschetz on $Y$ and the bundle formula also show that the divisor classes span all of $H^{1,1}(X,\mathbf R)$. The exit time is a simple generalized eigenvalue. At nearby points $(l+z,D+zL)$ the projective direction of the exit is a local analytic coordinate in $z$. Indeed modding out by $\mathbf RH$ gives a projective coordinate with nonzero derivative by independence, and this projection is locally invertible on the projectivized rank-one conic because $H$ is outside every tangent plane to the nonzero cone. Thus exits of rational slope are dense.

Fix such an exit $M(Z)=A(p,r)^t(p,r)$ with $(p,r)$ primitive and $A>0$. Choose a unimodular matrix $g$ with second row $(r,-p)$, acting on forms by congruence, so $gZ=(A,0,0)$. In transformed coordinates write $y=b+c$, $x=(b-c)/2$, $q=ay+y^2/4-x^2$. Put $B=y(gH)>0$, $\mu=x(gH)/B$, $h=a(gH)/B$, $\lambda=h+1/4-\mu^2=q(H)/B^2>0$. Modifying the first row by sign and integral multiples of the second, arrange $|\mu|<1/2$. Equality would place $H$ on an integral orthogonality wall, excluded by its open octant. Set $v=g^{-1}(2\mu,1,-1)$. For the polarization of $q$, $v$ is orthogonal to both $H$ and $Z$ with $q(v)=-1$. Write $L=\alpha H+\gamma Z+\eta v$. Near any fixed exit the coefficients are bounded and $|\eta|$ is bounded below. In fact $H^\perp$ is negative definite and the pairing of $Z$ with $H$ is bounded away from zero, so the bases and inverses remain bounded. Independence rules out $\eta=0$ even in the limit.

For $s\ge0$ small, let $\delta=As/\eta$. We prove

$$
\mathcal V(l+\delta,D+\delta L)=P(s)+\frac{36A^4}{B}\big(s^4\log(1/s)+O(s^4)\big)
$$

with $P$ a polynomial of degree at most four. The radius and error bound in parentheses can be chosen uniformly along any sequence of rational exits converging inside the open set with $A\to0$, $B\to\infty$ and $|\mu|\le1/2-\epsilon$ for fixed $\epsilon>0$. The coefficients of $P$ need no uniform bound.

Set $u=B(t_0+\delta\alpha-t)/A$. After applying $g$ and dividing the class by $A$ we have $y=u$, $x=\mu u+s$, $a=1+\delta\gamma+hu+2\mu s$, and determinant $Q=(1+\delta\gamma)u+\lambda u^2-s^2$. The part $u\le0$ contributes zero. The integral of the normalized cubic divided by nine has prefactor $36A^4/B$ by homogeneity and the Jacobian. Its upper limit is $U=B(t_0+\delta\alpha)/A$. Work first up to $u_0=1$ when $U>1$, as for all large indices in the uniform assertion. At a fixed point take any smaller positive $u_0$ below $U$ if necessary.

For $u>0$ reflect $b$ or $c$ to replace $x$ by $-u-x$ or $u-x$, respectively. This preserves $Q,u$ and brings $x$ to $x'$ with $|x'|\le u/2$. Then $J=u^2/4-(x')^2$ lies in $[0,u^2/4]$, and $a'=(Q-J)/u$. For $4s^2\le u\le u_0$ one has $Q/u\ge1/2$ since $1+\delta\gamma\ge3/4$. Thus $a'>0$. The chamber cubic divided by nine is

$$
(a'+u)Q+a'J=Q^2/u+uQ-J^2/u .
$$

On $0<u<4s^2$ a nonpositive determinant contributes nothing. For $Q>0$ one has $Q/u=O(1)$. If $a'\ge0$ the formula gives $O(u)$, otherwise $-u/4\le a'<0$ and all folded coordinates are $O(u)$, giving $O(u^3)$ by continuity and homogeneity on the finitely many models. This entire interval costs $O(s^4)$.

Choose $M$ large so $|\mu|+1/M<1/2$, uniformly when there is a fixed margin. On $[4s^2,Ms]$ the term $J^2/u$ is bounded by $u^3/16$, hence integrates to $O(s^4)$. In $Q^2/u+uQ$ the sole nonpolynomial term is $s^4/u$. Its integral is $s^4\log(1/s)+O(s^4)$. Integration of the polynomial part leaves a polynomial up to degree four and a uniformly bounded higher-order remainder, since all its coefficients are bounded.

From $Ms$ to $u_0$ the unreflected coordinates already lie in the standard chamber. The integral there is a polynomial of degree at most four because the integrand is cubic in affine parameters.

For the remaining segment, from $u_0$ to $U$, both endpoints lie in fixed open chambers. The chamber of the second endpoint is the transform of the chamber containing $D+\delta L$. This persists for all small $s$ with a common radius in the stated uniform case. Convexity keeps this segment positive definite. By local finiteness there are finitely many crossings at $s=0$. The separating walls are fixed by the endpoint signs and their order cannot change since walls are disjoint. Each crossing parameter is affine in $s$ since the segment direction is fixed. Integrating on these subsegments therefore adds a polynomial of degree at most four. This proves the expansion. Its nonzero logarithmic term excludes even a fourth-order one-sided Peano expansion at every rational exit, proving the claim.

**Notes** The density question occurs immediately after the conjecture. The word “large” is undefined in the conjecture itself. The log term survives only in the middle interval. The argument by density alone gives no almost-everywhere conclusion.

**References**

- [Question] [Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, after Conjecture 2.18](https://arxiv.org/abs/math/0505054v1) — for the explicit density question.
- [Result + Comparison] [Cao–Tosatti, Remarks 1.5–1.6 and proof of Proposition 3.1, pp. 3, 8–9](https://arxiv.org/abs/2505.14495v2) — For directional and almost-everywhere differentiability. In the proof of Proposition 3.1 they credit the projective bundle integral formula to Wolfe’s thesis, Theorem 6.3. Here the coefficient follows directly from the section count.
