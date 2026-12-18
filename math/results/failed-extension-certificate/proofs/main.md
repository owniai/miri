# Proof `R-7G0GLGWL`

<!-- navigation -->
[Statement](../README.md) `R-7G0GLGWL` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-5EWYXAQK](../../finite-extension-discrepancy/proofs/main.md) — Convert the Gauss radius bound into a discrepancy bound, including when the intermediate semivaluation has a kernel.
<!-- /inputs -->

**Argument** An extension precludes the identity by the valuation inequality. Conversely, in $B=L[z,H^{-1}]$ take the set $S$ of finite sums of the displayed terms admitting a representation with each weight $u'(a_i)+\alpha(f_i)-j_i\beta$ nonnegative. Those admitting strictly positive weights form a subset $I$. Weights add on multiplying representations since total degrees add. Thus $S$ is a ring and $I$ a proper ideal by hypothesis. For $b\in L$ with $d_0=u'(b)>0$, every $x\in B$ satisfies $b^Nx\in S$ for large $N$.

Choose a valuation ring in $L(z)$ dominating the localization of $S$ at a maximal ideal containing $I$. Indeed take a maximal dominating local subring $(V,\mathfrak p)$ by Zorn’s lemma. If $x\notin V$, then $\mathfrak pV[x]=V[x]$ by maximality. Expressing $1$ as a polynomial in $x$ with all coefficients in $\mathfrak p$ shows $x^{-1}$ integral over $V$. Lying over and maximality give $x^{-1}\in V$. The valuation $\lambda$ of this ring has the same order on $L$ as $u'$ because positive-value base elements lie in $I$, while elements of base value zero and their inverses lie in $S$.

Set $\mu(0)=+\infty$ and for $0\ne x\in B$ set

$$
\mu(x)=d_0\sup\{m/n:m\in\mathbb Z,\ n>0\text{ integral},\ n\lambda(x)\ge m\lambda(b)\}.
$$

The lower bound from $b^Nx\in S$ excludes $-\infty$. Adding rational lower approximations gives $\mu(xy)\ge\mu(x)+\mu(y)$, and adding strict upper approximations gives the reverse when both cuts are finite. The valuation inequality for sums passes to cuts, and $\mu|_L=u'$. Testing membership of $b^{-m}f^n$ whenever $md_0\le n\alpha(f)$ gives $\mu(f)\ge\alpha(f)$. Doing the same with $H^{-1}$ gives $\mu(H^{-1})\ge-\beta$, hence $\mu(H)\le\beta$ as $H$ is invertible.

The ideal of elements of infinite value is prime, and $\mu$ induces a valuation on the fraction field $E$ of the quotient. Write $\bar z$ for the image of $z$. To obtain a field embedding, send $z$ to $\bar z+T$ with $T$ transcendental over $E$, keeping $L$ fixed. Pull back the Gauss valuation of weight $c$ on $T$. Thus $w(f)=\min_j\{\mu(\partial_z^jf/j!)+jc\}$, even if $\bar z$ is algebraic over $L$. Since $\deg\partial_z^jf\le\deg f-j$ for nonzero derivatives, every term is at least $\alpha(f)$. The constant term gives $w(H)\le\mu(H)$. Extending the coefficient valuation to an algebraic closure of $E$ gives $w(z-a)=\min(\mu(\bar z-a),c)$ for all $a\in\overline L$. The one-variable discrepancy formula gives the final estimate.

**Notes** The valuation initially obtained by domination may have higher rank. The rational cut can have a kernel, which is removed only at the Gauss step. Clearing denominators inside the weight would change the error budget.

**References**

- [Jonsson–Mustaţă, 1011.3699v3, §5.2](https://arxiv.org/abs/1011.3699v3) — Discrepancy convention for the geometric consequence.
