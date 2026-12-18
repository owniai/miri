# Proof `R-D3HGCTMO`

<!-- navigation -->
[Statement](../README.md) `R-D3HGCTMO` · [Q-FR1Y0A0M](../../../public-questions/vanishing-extremal-envelope.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$. Write $\tau_\varphi=(dd^c\varphi)^n(\{0\})$, $\nu(g,\varphi)=(dd^cg\wedge(dd^c\varphi)^{n-1})(\{0\})$ and $L(g)=\nu(g,\varphi)/\tau_\varphi$. The extremal envelope on a bounded hyperconvex neighborhood is the upper regularized supremum of nonpositive psh functions lying locally below finite maxima of tests with $L\ge1$.

Let $\Omega$ be the bounded hyperconvex neighborhood and denote the weight under construction by $\varphi$. Write $r=\max|z_i|$. For Question 1 take $d_j=2^{j^2}$, $c_j=2^{-j}/d_j$ and cyclic $f_{ij}=e^{-d_j^2}z_i-z_{i+1}^{d_j}$. Start with $\log r$. With coefficient $c_j$, add one term for each $j\ge1$ and $1\le i\le n$, namely $\log\max(|f_{ij}|,\max_{k\ne i+1}|z_k|^{d_j})$. The logarithms eventually differ from $d_j\log r$ by at most $\log2$ on each compact annulus. Thus the negative series near zero converges uniformly off the pole on compact annuli.

Since $\varphi\le\log r$ near zero, comparison with the unit mass of $\log r$ gives $\tau=\tau_\varphi\ge1$. The mass is finite by local finiteness of the product for isolated poles. On $f_{ij}=0$ the model powers have exponents $d_j^2,d_j,\ldots,d_j$, by substituting $z_i=e^{d_j^2}z_{i+1}^{d_j}$. Thus on this smooth hypersurface the summand before scaling has mass $d_j^2 d_j^{n-2}$ by the diagonal formula, since the constant factor in the substitution changes the weight by a bounded term. Poincaré–Lelong and comparison with the single weighted summand give $\nu(\log|f_{ij}|,\varphi)$ at least $M_j=c_j^{n-1}d_j^n=2^{j^2-j(n-1)}\to\infty$.

The $f_{ij}$ form coordinates for fixed $j$. Thus $2\tau\log(r/R)/M_j$ for $R>\sup_\Omega r$ lies below the allowed local maximum of the normalized logarithms near zero. Indeed $\max_i\log|f_{ij}|=\log r+O_j(1)$, and each local test $(\tau/M_j)\log|f_{ij}|$ has $L\ge1$. The global competitors tend to zero off the origin. Their envelope regularizes to zero.

**References**

- [Question + Result] [Rashkovskii, Theorems 2–3, Definition 1 and §7, pp. 4–5, 9–10, 20](https://arxiv.org/abs/0903.0849v2) — §7, Question 1 (p. 20). Comparison and the regularized finite-maximum envelope. The isolated poles are continuous off the pole and have positive normalized mass.
- [Demailly, Complex Analytic and Differential Geometry, June 21, 2012, III (4.3), §6.10, (7.1), (7.4), pp. 152, 165–167](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf) — Products for isolated poles, Poincaré–Lelong, comparison and diagonal masses.
