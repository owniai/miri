# Proof `R-5EWYXAQK`

<!-- navigation -->
[Statement](../README.md) `R-5EWYXAQK` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** First use a local generator $\tau$ of the canonical bundle at the center. On a log smooth model let $z_1,\ldots,z_r$ be equations of the boundary components through the center upstairs, including the exceptional locus there. Complete their differentials to a basis of regular differentials with $dz_{r+1},\dots,dz_n$, adding constants to make the extra functions units. Write $\pi^*\tau=h\,dz_1\wedge\cdots\wedge dz_n$. The test with all the $z_i$ gives $v(h)+\sum_{i\le r}v(z_i)$, the discrepancy of the monomial retraction. The supremum over models is $A_X(v)$ by Jonsson–Mustaţă, §5.2. Conversely resolve the zeros and poles of any fixed tuple of test functions. Their logarithmic differentials are regular combinations of $d\log z_i$ for $i\le r$ and $dz_j$ for $j>r$. The test is therefore bounded above by that retraction discrepancy. Scaling $\tau$ by $g$ adds $v(g)$.

For the finite-extension step the geometric identity is also the crepant discrepancy formula: on a smooth model with center take $K_X=\operatorname{div}\omega$, $B=-K_X$. On its normalization $f:X'\to X$ in the extension the crepant boundary is $B'=f^*B-R(f)=-\operatorname{div}(f^*\omega)$, where $R(f)$ is the ramification divisor. Reading the discrepancies on resolutions, the equality with the pulled-back form corresponds to $A_{X',B'}(u)=A_{X,B}(v)$, not equality for two unrelated local generators. We prove it directly using logarithmic differentials.

Take a finite Galois closure $E/L$ and extend the given valuation to $u$ on $E$. We use the usual valuation extension via a valuation ring dominating the localization of the integral closure at a prime over the maximal ideal. The new value group modulo the original one is torsion, by the two terms of least value in an algebraic relation, so the original scale extends. By separability all differentials may be viewed in $\Omega^1_{E/k}$. For $L\subseteq F\subseteq E$ let $M(F)$ be the $\mathcal O_u$-span of $d\log F^\times$. We show $M(E)=M(L)$, which gives the discrepancy equality for every intermediate field by taking top exterior powers and applying the valuation inequality. This is immediate for the trivial valuation.

We first give a test for expressing a logarithmic differential in terms of those over a smaller field. Suppose $z_1=z,z_2,\ldots,z_d$ are the distinct conjugates of $z\in E^\times$ over $F$ with $u(z_i)\ge u(z)$ and $u(z_i-z)=u(z)$ for $i>1$. For the monic minimal polynomial $P=\sum a_jT^j$, the symmetric functions give $u(a_j)\ge(d-j)u(z)$ and $u(P'(z))=(d-1)u(z)$. Thus

$$
d\log z=-\sum_{j<d,\ a_j\ne0}\frac{a_jz^j}{zP'(z)}\,d\log a_j\ \in M(F).
$$

Let $D$ be the stabilizer of $u$ in $\operatorname{Gal}(E/L)$. For each distinct conjugate valuation $u_i\ne u$, choose $t_i$ with $u(t_i)>0>u_i(t_i)$. Indeed take a large power of an element on which the two differ, inverting if necessary, and multiply by a suitable integral power of a fixed positive-value element of $L$. Choose $\lambda_i\in k^\times$ avoiding cancellation in $1+\lambda_i t_i$ for the finitely many conjugate valuations. Each excludes at most one scalar. Then $p=\prod_i(1+\lambda_i t_i)^{-1}$ has $u(p)=0$ and $u_i(p)>0$. The element $c=\prod_{\sigma\in D}\sigma p$ is fixed by $D$, and $u(\sigma c)>0$ outside $D$. Apply the conjugate test over $L$ to $c$ and to $c^Nz$ for $z\in(E^D)^\times$ and sufficiently large $N$. Subtracting gives $M(E^D)=M(L)$.

It remains to compare fixed fields within the stabilizer. For $U\subseteq V\subseteq D$ we prove $M(E^U)=M(E^V)$ by induction on the index. For $z\in(E^U)^\times$ put $a=|V|^{-1}\sum_{\sigma\in V}\sigma z$ and $b=z-a$. Both have value at least $u(z)$. Since $d\log z=(a/z)d\log a+(b/z)d\log b$ with zero terms omitted, only $b\ne0$ needs attention. The subgroup $H=\{\sigma\in V:u(\sigma b-b)>u(b)\}$ contains $U$ and is proper, since averaging the differences gives $-b$. If $H=U$, the distinct conjugates of $b$ satisfy the test over $E^V$. Otherwise use the induction hypothesis on both smaller indices. Taking $U$ trivial and $V=D$ proves the claim.

Finally split the numerators and denominators of any finite tuple of rational functions in $z$ over a finite extension of $L$. In a logarithmic wedge, use for $a\ne b$

$$
d\log(z-a)\wedge d\log(z-b)=\bigl(d\log(z-a)-d\log(z-b)\bigr)\wedge d\log(a-b).
$$

Every nonzero top-degree term reduces to one variable factor and a wedge from the base. Dividing by $\omega\wedge dz$ contributes the base ratio times $\pm1/(z-a)$. The finite-extension equality gives the upper bound. For the lower bound extend to $L(a)(z)$ and append $d\log(z-a)$ to any base test, then take the two suprema.

The distance supremum is independent of the chosen extension even when the base discrepancy is infinite. For any monic polynomial $p\in L[Z]$ with roots $a_i$ counted with multiplicity, the Gauss value of $p(z+T)$ at weight $s$ is $\sum_i\min(w(z-a_i),s)$. It is also the minimum of the values of the Taylor coefficients plus their indices times $s$, which only involves $w$ on $L(z)$. The smallest $s$ from which this function is constant is $\max_i w(z-a_i)$. Take the supremum over monic polynomials of positive degree.

**Notes** The averaging step needs every nonzero integer to be a valuation unit. On changing from the pulled-back form to a local generator one must subtract the valuation of the Jacobian. The finite-extension argument uses algebraic differentials of function fields.

**References**

- [Jonsson–Mustaţă, 1011.3699v3, §5.2, (5.2) and Remark 5.6](https://arxiv.org/abs/1011.3699v3) — Discrepancy via log-smooth retractions and birational change of model.
- [Comparison] [S. Yoshikawa, Lemma 3.2, (3.3), pp. 8–10](https://arxiv.org/abs/2610.09437v1) — The log ramification correction for finite surjections of normal complex varieties.
- [Comparison] [Jihao Liu, liuxiv 2611.0023v1, Lemma 3.2, pp. 14–16](https://jihaoliu.org/abs/2611.0023/) — The same finite crepant invariance for centered real valuations on normal integral excellent schemes in characteristic zero with dualizing complexes, via divisorial approximation. The increment for a transcendental variable is a separate assertion here.
