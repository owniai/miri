# Proof `R-WML7DDYA`

<!-- navigation -->
[Statement](../README.md) `R-WML7DDYA` · [Q-12NV7FEH](../../../public-questions/hyperelliptic-volume.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Put $m=n-3$. The sphere metric lifts to the smooth hyperbolic metric on the double cover: the local map $w\mapsto w^2$ doubles the angle $\pi$. The Weil–Petersson form also doubles. Indeed, a harmonic Beltrami differential downstairs is the conjugate of a quadratic differential with at most simple poles divided by the hyperbolic metric (Schumacher–Trapani, §3). In the coordinate $z=w^2$, the pullback of $(c/z+O(1))\,dz^2$ is $(4c+O(w^2))\,dw^2$. The lift is therefore harmonic. It represents the lifted deformation: off the branch points the pullback of a Beltrami coefficient $\mu$ is $(\mu\circ f)\overline{f'}/f'$, and the extended coefficient is invariant under the involution. Its squared norm doubles by integration over the two sheets. Thus the volume form acquires a factor $2^m$. The branch divisor determines the double cover, and the hyperelliptic pencil is unique for $g\ge2$. A generic branch divisor has $n!$ orderings and no Möbius symmetries, while its double cover has stabilizer of order two. This gives $2^{m-1}W_n$ on the stack and $2^mW_n$ after rigidification, in agreement with the class and degree calculations of Faber–Pandharipande, §4.

Let $P_n$ be the genus-zero Weil–Petersson volume polynomial evaluated at $n$ copies of $i\pi$. For $n=2g+2$ we have $P_n=n!W_n$. Indeed, equal angles just below $\pi$ lie in the main chamber by Anagnostou–Norbury, Corollary 1.2. At the endpoint $n/2>2$ ensures positive area. On the fixed space $\mathcal M_{0,n}$ the Petersson pairings converge pointwise as the common angle increases to $\pi$ (Schumacher–Trapani, §3). For angles in $[\pi/2,\pi]$ the tangent metrics are bounded above by the one at $\pi/2$ by Anagnostou–Norbury (13). Taking determinants gives an integrable majorant by the same corollary. Dominated convergence thus identifies the actual integral at the intersection of the walls.

Set $G(x)=\sum_{n\ge3}P_n x^n/n!$. In the genus-zero generating function of Budd, use the normalization of Budd–Zonneveld (10), (21), (58) and give one length $L$ weight $x$. The identities specialize coefficientwise to $L=i\pi$ by polynomiality. Since $I_0(iw)=J_0(w)$, the change of variable $z=ar$ in their integral gives

$$
 G''(x)=\frac1a\int_0^{u(x)} A(z)^2\,dz,\qquad u=x a F(u),\quad u(0)=0.
$$

Indeed the equation for the upper endpoint becomes $u B(u)/a=x A(u)$. Lagrange inversion now gives

$$
 W_n=\frac{a^{n-3}}{n(n-1)(n-2)}[z^{n-3}]\,B(z)^2 F(z)^n.
$$

To locate the saddle, let $b$ be the first positive zero of $B$. It lies below $4$: the alternating series $B(z)=\sum_{j\ge0}(-z)^j/(j!(j+1)!)$ gives $B(4)\le-1/45$ by truncation at $j=4$. Every zero $\zeta$ of $B$ is positive real. In fact $y(t)=B(\zeta t)$ solves $(t^2y')'+\zeta t y=0$ with $y(1)=0$ and $y(0)=1$, so integration against $\bar y$ gives $\zeta\int_0^1t|y|^2dt=\int_0^1t^2|y'|^2dt$. Also $A(x)\ge1-x/4>0$ for $0\le x\le b$ by its alternating series.

Write $P=-zA'/A$, $Q=-zB'/B$. The Bessel equations read

$$
 zP'=P^2+z/4,\qquad zQ'=Q^2-Q+z.
$$

Their Taylor coefficients satisfy $Q_j\ge2P_j>0$ for $j\ge1$: the first pair is $1/2,1/4$, and for $j\ge2$ the two convolutions are divided by $j+1$ and $j$, respectively, with $4/(j+1)\ge2/j$. Hence $M=Q-P$ has positive Taylor coefficients. Since $zF'=MF$ and $F(0)=1$, so does $F$ throughout its disk of convergence. For $0<x<b$, $M(x)$ is the mean of the distribution with masses $[z^j]F(z)\,x^j/F(x)$, and $xM'(x)$ is its variance. The mean increases from zero to infinity at the pole $b$. This proves uniqueness and gives $s=\rho M'(\rho)>0$.

On the Cauchy circle $z=\rho e^{it}$, put

$$
 \Phi(t)=\log(F(z)/F(\rho))-it,\qquad h(t)=e^{3it}B(z)^2.
$$

Only the germ of the logarithm at zero is needed. The integrand after removing $\rho^{3-n}F(\rho)^n$ is $h(t)e^{n\Phi(t)}$ there. Away from any fixed neighborhood of $0$ in $[-\pi,\pi]$ the contribution is exponentially small, since the constant and linear coefficients of $F$ are positive and all coefficients are nonnegative.

As $\Phi(t)=-st^2/2+O(t^3)$, the analytic coordinate $w=\sqrt{-2\Phi(t)}$ with $w'(0)=\sqrt s$ has a local inverse $t(w)$. Put $H(w)=h(t(w))t'(w)$, so $H(0)=B(\rho)^2/\sqrt s$. Deform the image of a short symmetric interval to a real interval $[-\epsilon,\epsilon]$ with end segments in $\Re(w^2)>c>0$: take $\epsilon=\sqrt s$ times the original half-length, so the end displacements are $O(\epsilon^2)$. These segments contribute exponentially little. Integrate the Taylor polynomial of $H$ through degree $2J+1$ against $e^{-nw^2/2}\,dw/(2\pi)$. Odd powers vanish and the remainder is $O_J(n^{-J-3/2})$. The Gaussian moments therefore give, as a formal power series,

$$
 \sum_{j\ge0}c_j u^j=\frac{1}{(1-u)(1-2u)}
 \sum_{j\ge0}\frac{H^{(2j)}(0)}{2^j j!\,H(0)}u^j .
$$

The two linear factors come from $n(n-1)(n-2)$ in the exact coefficient formula. In particular $c_1=3+H''(0)/(2H(0))$. The leading Gaussian integral contributes $H(0)/\sqrt{2\pi n}$, giving $C$ and $R$ as stated. For example, $P_6=43\pi^6/12$, so the induced stack volume in genus two is $4W_6=43\pi^6/2160$.

**References**

- [Question] [Ancona and Gayet](https://arxiv.org/abs/2605.19788v1), pp. 2–3, (1.2)–(1.3) and the question immediately following (1.3). The sphere expression in (1.3) is $W_n$; the induced form and the stack degree give the separate factor above.
- [Result] [Schumacher and Trapani](https://arxiv.org/abs/0809.0058v3), pp. 6–8, Remark 2.4, Definitions 3.1 and 3.3, Proposition 3.4 and the tangent pairing, for continuity and harmonic representatives at weights strictly between zero and one.
- [Comparison] [Faber and Pandharipande](https://arxiv.org/abs/math/0002112v3), §4, the calculation of $h_1$ before Proposition 3 and the proof of its corollary. On the ordered rational model $h_1=2\kappa_1-\tfrac12\sum_i\psi_i$; integration on the stack divides by $2n!$.
- [Result] [Anagnostou and Norbury](https://arxiv.org/abs/2212.13701v4), Corollary 1.2, p. 5, for pairwise angle sums strictly below $2\pi$, and (13), p. 8, for monotonicity in the weights.
- [Comparison] [Anagnostou, Mullane and Norbury](https://arxiv.org/abs/2310.13281v1), (18) and Lemma 3.6, for the main chamber and continuity across walls.
- [Comparison] [Mertens and Turiaci](https://arxiv.org/abs/2006.07072v5), (7.25), (7.54)–(7.55), for an equivalent exact genus-zero volume formula before taking the large-$n$ limit.
- [Result] [Budd](https://arxiv.org/abs/2012.11318v2), Theorem 3 and the genus-zero derivatives on pp. 8–9, for the generating function of the volume polynomials.
- [Result] [Budd and Zonneveld](https://arxiv.org/abs/2307.04708v1), (10), (21) and (58), pp. 4, 6 and 18, for the exponential generating function, its endpoint equation and its second derivative in a single boundary weight.
