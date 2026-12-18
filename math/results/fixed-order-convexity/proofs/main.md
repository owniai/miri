# Proof `R-ZKPVUWHG`

<!-- navigation -->
[Statement](../README.md) `R-ZKPVUWHG` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** For a nonzero $f\in R$, $v_t(f)$ is the minimum of finitely many affine functions, given by the componentwise minimal exponents of the monomial expansion. If some weights vanish, grouping the corresponding terms into coefficients gives the same formula on the face. Choose $g\in\mathfrak b$ attaining its order at an interior point. The nonnegative concave difference $v_t(g)-p_t$ vanishes there, hence everywhere.

For $0<s<1$ the pair $\ell(f)=(v_s(f),\partial_{t,+}v_t(f)|_{t=s})$ is a valuation with lexicographic order, by applying the valuation laws just to the right of $s$. Write $L_i(a,b)=a+(i-s)b$ for $i=0,s,1$. Concavity gives $L_i(\ell(f))\ge v_i(f)$, with equality at $s$, and $L_i(\ell(g))=p_i$.

In $G=\operatorname{gr}_\ell R$, lift a homogeneous vector space basis of $G/(\operatorname{in}_\ell g)$, recording its degrees with multiplicities in $\mathcal B$. All nonnegative powers of $\operatorname{in}_\ell g$ times these lifts form a basis of $G$. Multiplication is injective in this domain, and division after subtracting the residue modulo $\operatorname{in}_\ell g$ lowers the first degree by $p_s>0$. The part of $G$ with first degree below $T$ has dimension $\ell_R(R/\{v_s\ge T\})=O(T^n)$ by $v_s(\mathfrak m)>0$ and the Hilbert–Samuel estimate. Consequently only $O(T^{n-1})$ degrees in $\mathcal B$ have first coordinate below $T$, since each has at least a constant times $T$ translates below $2T$.

Lift the basis to $R$. For each $i$, those elements of degree $\alpha$ with $L_i(\alpha)<mA_i$ are independent modulo $\{v_i\ge mA_i\}$. Indeed any finite nonzero combination has $\ell$-value the least occurring degree, by independence of initial forms. Its $v_i$-value is at most $L_i$ of that degree. This also proves finiteness of the selected set. At $s$ the elements span by the finite filtration on that quotient. Counting allowed translates for each degree yields

$$
S_i(m)=\sum_{\alpha\in\mathcal B}(mA_i-L_i(\alpha))_+\le p_i\,\ell_R(R/\{v_i\ge mA_i\}).
$$

At $s$ the two sides differ by $O(m^{n-1})$, since rounding costs at most $p_s$ per contributing degree. Each positive part is convex as a function of $i$, so $S_s\le(1-s)S_0+sS_1$. Divide by $m^n/n!$ and use the volume limits for the valuation ideals, squeezing real levels between adjacent integers. This gives the asserted inequality on every subsegment.

Convexity in raw weights can fail. For the smooth plane the toric rays $(1,1)$ and $(4,3)$ are neighbors on a regular subdivision, since their determinant has absolute value one. The simplex count gives normalized volume $(a+b)^2/(ab)$ at weights $(a,b)$. At the midpoint this is $81/20>97/24$, the average of the endpoint values.

**Notes** The rounding estimate is needed only at the interior parameter. The raw-weight counterexample concerns a different affine section from the usual discrepancy-one normalization.

**References**

- [Cutkosky, 1301.5613v2, Theorem 11.5](https://arxiv.org/abs/1301.5613v2) — Asymptotic multiplicity for analytically unramified local rings.
- [Comparison] [Blum–Liu–Qi, 2208.04902v2, Corollary 1.2](https://arxiv.org/abs/2208.04902v2) — Earlier convexity result on the discrepancy-one section.
