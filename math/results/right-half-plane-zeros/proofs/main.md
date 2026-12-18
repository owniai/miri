# Proof `R-Z9FJJT9V`

<!-- navigation -->
[Statement](../README.md) `R-Z9FJJT9V` · [Q-VR3MBK10](../../../public-questions/zero-exclusion-in-the-maximal-strip.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Put $N=2k+1$, $s=\beta/k$, $P=\prod_{i<j}(1-x_i\cdot x_j)$ on the unit sphere and $Z_N(s)=\int P^s d\sigma^N$ for uniform probability $\sigma$. Vandermonde in stereographic coordinates identifies the canonical integral with $Z_N(s)$ times a nonzero constant and an exponential linear in $s$. This integral is holomorphic for $\operatorname{Re}s>0$.

For $F=\log P$ use the classification in Armentano et al., §4.1, Tables 5 and 6. In real ambient dimension three there are only the types below. The four-simplex in Table 6 has rank four and is excluded. The type $1:4$ has base height $-1/4$. A labeled full-rank Gram orbit splits into two rotation orbits, whereas reflection in the span fixes the planar tuples, giving one rotation orbit per planar Gram matrix.

For a critical type write $M=P(x)$, $J=\det(NI-\sum_i x_ix_i^\top)$ and $m$ for the number of labeled rotation orbits. Their volume is $m\sqrt J$ times a common constant, since angular velocity $a$ induces squared length $\sum|a\times x_i|^2$. Their Lagrangian restricts to $-F$ plus a constant. The normal Hessian $H$ of $F$ therefore has the nonzero spectra of the projected Hessians in the cited Tables 18–19 with signs reversed. For clarity the quadratic form on $v_i\perp x_i$ is the sum over $i<j$ of

$$
\frac{d_{ij}(|v_i|^2+|v_j|^2)-2v_i\cdot v_j}{1-d_{ij}}
 -\frac{(v_i\cdot x_j+x_i\cdot v_j)^2}{(1-d_{ij})^2},\qquad d_{ij}=x_i\cdot x_j.
$$

Writing repeated eigenvalues with superscript multiplicities gives the following tuples $(M,m,J,\operatorname{spec}H)$. The multiplicities $m$ are $N!$ divided by the orders $12,8,6,4,10$ of the respective rotation groups.
- Tetrahedron $T$ gives $((4/3)^6,2,512/27,(-3)^3\,(-3/2)^2)$.
- Square $S$ gives $(4,3,16,-4\,(-3)^3\,1)$.
- Bipyramid $B$ gives $(27/4,20,147/4,(-4)^3\,(-7/2)^2\,(-1/2)^2)$.
- Square pyramid $Q$ gives $(5^4 15^6/2^{30},30,9375/256,(-4)^3\,(-2)^2\,(-64/15)\,(4/15))$.
- Pentagon $U$ gives $(5^5/2^{10},12,125/4,(-6)^2\,(-4)^3\,2^2)$.

No other null directions occur. Near any collision simultaneously dilate one entire coincident cluster in a stereographic chart centered at the collision. For its Euler field $D$, $DF$ extends smoothly, equaling $h(h-1)$ at a collision of $h$ labels. Terms from other colliding clusters differentiate to zero. Repeated local integration by parts with $D/(DF)$ gains arbitrary powers of $s^{-1}$, first for large real part and then by holomorphy on the right half-plane. On a compact nonstationary region use $\nabla F/|\nabla F|^2$. Thus for $s=z+iL$, $L\to+\infty$, uniformly on compact subsets of $\operatorname{Re}z>0$, stationary phase in normal coordinates gives

$$
Z_N(s)=C_N L^{-(2N-3)/2}e^{-\pi i(2N-3)/4}
 \left(\sum_\tau i^{p_\tau} A_\tau M_\tau^s+O(L^{-1})\right).
$$

Here $C_N>0$, $A=m\sqrt{J/|\det H|}$ and $p$ counts positive eigenvalues. Indeed in Morse coordinates integrate the normal quadratic exponential by Fourier inversion against the smooth compact amplitude containing $e^{zF}$. The Gaussian Fourier multiplier after removing the leading factor differs from one by at most $C|\xi|^2/L$, giving the uniform remainder.

At four points $\ell=\log(M_T/M_S)=\log(1024/729)$ and $A_S^2/A_T^2=2187/2048>1$. At five take $\ell=\log(M_B/M_Q)$, which lies between $0.017$ and $0.019$. For either ordered pair of types $(i,j)$ put $x_*=\log(A_j/A_i)/\ell>0$, $L=(2\pi l-\pi/2)/\ell$ for positive integers $l$. Dividing by $iA_j M_j^s$ makes their sum $1-\exp(\ell(z-x_*))$. In the four-point case take small disjoint circles contained in the right half-plane. In the five-point case substitution gives $10<x_*<13$, $M_U/M_Q<1/2$, $A_U/A_Q<1/10$. On $|z-x_*|=1$ the pair sum has modulus exceeding $\ell/2$ by the exponential series, and the remaining term has modulus at most $2^{-9}/10$. In both cases Rouché gives one zero counted with multiplicity in each translated disk for large $l$.

**Notes** The five-particle case has integral order two. The four-particle case uses the permitted half-integral order. The imaginary parts tend to infinity, so the weaker real-neighborhood question requires a different test. Neither calculation asserts asymptotic failure at all sufficiently large levels.

**References**

- [Question] [Berman, 8ECM, arXiv:2112.04791v2, pp. 15–18](https://arxiv.org/abs/2112.04791v2) — §2.4.1 after Example 2.9, versus Remark 2.7 and (3.9).
- [Armentano et al., Appendix C, §3.1 and Tables 5, 6, 18, 19](https://arxiv.org/abs/2502.10152v3) — Tables 5, 6, 18 and 19 in dimension three. The projected spectra have opposite sign for the logarithm used here. Gram orbits of spanning configurations split into two labeled rotation orbits. Remove the rank-four simplex and the three rotational zero modes, reverse signs and double only full-rank Gram multiplicities.
