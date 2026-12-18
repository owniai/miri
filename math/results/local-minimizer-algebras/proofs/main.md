# Proof `R-AUGXOG9N`

<!-- navigation -->
[Statement](../README.md) `R-AUGXOG9N` · [Q-WO682CBF](../../../public-questions/weighted-minimizers-on-fano-cones.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-48PNBIFW](../../cone-comparison-criterion/proofs/main.md) — Apply strict comparison after shifting the local minimizer to the vertex by a positive Reeb grading.
<!-- /inputs -->

**Argument** Let $v$ be a minimizer. Write $n=\dim C$, $A=A_{C,B}$ and $d$ for a positive integral Reeb grading. On $Q_m=R/\{p\ge m\}$, $S(p;z)$ has the formula

$$
S(p;z)=\frac{(n+1)A(p)n!}{n\operatorname{vol}(p)}\lim_{m\to\infty}m^{-n-1}\int_0^\infty\dim\operatorname{im}(\{z\ge a\}\to Q_m)\,da.
$$

The integral sums the jumps of the induced filtration, with multiplicities. Here $\operatorname{vol}(p)=\lim_m n!\dim Q_m/m^n$ is positive and finite by the two linear bounds comparing $p$ to maximal-ideal order. Kim defines the same expression by integrating a limsup after the change $a=mt$. Indeed for fixed $t\ge0$ apply Cutkosky to $J_m=\{z\ge mt\}$ and $I_m=J_m\cap\{p\ge m\}$ in the analytically unramified local ring at the vertex. The quotient is supported there and $\mathfrak m^{cm}\subseteq\{p\ge m\}$ for fixed integral $c\ge1/p(\mathfrak m)$.

The closed-center Izumi estimate $z(h)\le C A(z)\operatorname{ord}_o h$ extends to centers specializing to the vertex. On a log resolution of the function, vertex ideal and boundary, each component $E$ meeting the closed fiber satisfies the estimate: if not itself over $o$, it meets a component over $o$, so take monomial weights $1,\epsilon$ along the two at a generic intersection and let $\epsilon\downarrow0$. All components through the center of $z$ meet the closed fiber by properness. Retraction preserves $z(h)$ and does not increase discrepancy, giving the estimate by summation. A representative of a nonzero quotient class has order at the vertex below $m/p(\mathfrak m)$. Thus the normalized support is bounded and dominated convergence applies. Real scales follow by squeezing between adjacent integer scales with error at most $\dim(\{p\ge m\}/\{p\ge m+1\})=o(m^n)$ in the dimension counts.

For invariant finite-discrepancy valuations, if $u\ge bv$ pointwise on $R$ with $b\ge0$ then for each nonconstant eigenfunction $f$ one has $S(p;u)-bS(p;v)\ge e_f(u(f)-bv(f))$ with $e_f>0$ independent of the comparison. Indeed $p(h)\le Kd(h)$ for homogeneous $h$ by Izumi and $\operatorname{ord}_o h\le d(h)$, and for small fixed $\theta>0$ the entire degree range through $(1+d(f))\ell$, $\ell=\lfloor\theta m\rfloor$, survives in $Q_m$. Extend a $v$-adapted basis of $f^\ell R_{\le\ell}$ to one of the quotient degree by degree. The dimension of $R_{\le\ell}$ is at least a constant times $\ell^n$ by counting monomials in $n$ algebraically independent homogeneous elements. The quotient filtration agrees with the original one in the surviving degrees. Thus at least a constant times $m^n$ vectors gain $\ell$ times the indicated gap. The sum of the induced $u$-values on this basis is at most the $u$-jump sum. Every other basis vector has nonnegative excess by domination. In fact one can lift degree by degree in finite-dimensional spaces, so each jump is attained.

The support estimate gives $S(p;z)\le C' A(z)$, and the strict comparison with $b=0$ gives positivity for nontrivial invariant $z$ by choosing an eigenfunction of positive value. Hence $\delta=\inf A(z)/S(p;z)>0$. The minimizer’s ideals $\{v\ge j\}$ have asymptotic order $\inf_{0<v(h)<\infty}u(h)/v(h)$ at $u$ by taking powers, so their threshold is at most $A(v)$. Apply Kim’s Lemma 2.7 even for nonclosed center, using Xu’s localization at a scheme point. Normalize the invariant quasi-monomial threshold valuation $u$ to have asymptotic order one. Thus $u\ge v$ and $A(u)\le A(v)$. Its center specializes to $o$ by invariance. Minimality forces $S(p;u)=S(p;v)$, so strict comparison on eigenfunctions gives $u=v$.

For an invariant quasi-monomial valuation $y$ set $y'=y+\lambda d$ on eigenfunctions, extending by the minimum. Allow either sign of $\lambda$ provided $y'$ is nonnegative on $R$. The filtration splits by torus weight $\chi$, so its associated graded algebra just replaces degree $(\chi,\alpha)$ by $(\chi,\alpha+\lambda d(\chi))$. It remains a domain, making $y'$ a valuation. We show $A(y')=A(y)+\lambda A(d)$.

Choose eigenfunctions $h_1,\ldots,h_n$ with algebraically independent $y$-initials by Abhyankar equality as in the cone criterion. Their initials remain independent for $y'$ by regrading, and for $d$ since the lifts are algebraically independent. Resolve their divisors and the boundary. For each of $y,y',d$, if the center $Z$ lies on $s$ components with parameters $t_j$, the initials are $\bar u_i T^{m_i}$ from $h_i=u_i t^{m_i}$ with $u_i$ units and $T_j$ parameter initials. Independence forces $n\le\dim Z+s\le n$, so $Z$ is a stratum, the $T_j$ are independent over $k(Z)$ and the valuation is monomial there. This includes the generic stratum for a trivial twist.

Put $\omega=\bigwedge_i d\log h_i$. Along $Z$ the logarithmic differentials reduce to $d\log\bar u_i+\sum_j m_{ij}d\log T_j$ in the residue differentials and formal logarithmic directions. They are independent by separability in $k(Z)(T_1,\ldots,T_s)$, so $\omega$ generates the log canonical sheaf at the generic point of $Z$. For $N>0$ with $N(K_C+B)$ Cartier, lift a generator of its fiber at $o$ to an eigensection $\sigma$ using affineness and the natural torus linearization of log pluriforms. It is nowhere vanishing since any nonempty invariant closed zero set contains $o$. Thus the rational function $H=\sigma/\omega^N$ is monomial up to a unit at the generic point of $Z$: the pulled-back pluriform $\sigma$ has divisor supported on the exceptional and boundary components, and $\omega$ has simple poles along the log components. Consequently $\operatorname{ord}_E H=N A(E)$ on each component through $Z$, giving $y(H)=NA(y)$ and likewise for $y',d$. As $H$ is a rational eigenfunction, matching weight components in a numerator and denominator expresses it as a quotient of eigenfunctions. Hence $y'(H)-y(H)=\lambda d(H)$ as required.

For $\rho>0$ the shift $w=v+\rho d$ is vertex-centered, invariant and of finite discrepancy. To use minimality for an invariant quasi-monomial competitor $u\ge bw$ on $R$ with $b\ge0$, first subtract $b\rho d$ to obtain $z\ge bv$. This invariant valuation is nonnegative on $R$ and its center has $o$ in its closure. Minimality gives $A(u)-bA(w)=A(z)-bA(v)\ge\delta(S(p;z)-bS(p;v))$. The strict comparison just proved gives the required gap since $z(f)-bv(f)=u(f)-bw(f)$. The cone criterion thus applies to $w$ with $c_f=\delta e_f$. It gives finite generation of $\operatorname{gr}_wR$ and hence of $\operatorname{gr}_vR$ by regrading. If $z$ is trivial use $A(z)=S(p;z)=0$.

**Notes** The local reference is vertex-centered. The minimizer may have nonclosed center. The shift must be removed from the competing valuation before using minimality. The conclusion concerns the associated graded algebra.

**References**

- [Question + Result + Comparison] [Kim, Theorem 1.1, Definitions 2.1 and 2.6, Lemma 2.7 and Question 4.4, pp. 2, 5, 8, 26](https://arxiv.org/abs/2608.23019v1) — Theorem 1.1 gives an invariant quasi-monomial minimizer. After Question 4.4, Kim records finite generation for a Reeb reference or a minimizer of normalized volume.
- [Cutkosky, 1301.5613v2, Theorem 11.1](https://arxiv.org/abs/1301.5613v2) — Length limits for pairs of graded families.
- [Blum–Liu, 1802.09658v2, Theorem 20](https://arxiv.org/abs/1802.09658v2) — The Izumi estimate on a fixed klt germ.
- [Xu, 1907.01114v2, Theorem 1.1 and proof](https://arxiv.org/abs/1907.01114v2) — Existence, including localization at a scheme point.
- [Comparison] [Han–Miao–Qi–Wang–Zhang, Theorems 6.4–6.5, pp. 54–55](https://arxiv.org/abs/2603.09269v2) — For log Fano fibration germs, Theorem 6.4 gives complements for invariant weakly special valuations at threshold at most one when the minimizer equals the reference or the reference is a Reeb weight. Theorem 6.5 concerns minimizers of the H-invariant.
- [Comparison] [L. Wang, Theorem 1.3, p. 2](https://arxiv.org/abs/2505.10828v2) — For the threshold defined by a Reeb vector, a quasi-monomial minimizer is a Kollár valuation. The reference valuation here need not come from a Reeb vector.
