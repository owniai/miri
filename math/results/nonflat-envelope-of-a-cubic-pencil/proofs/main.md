# Proof `R-AFF4QIIJ`

<!-- navigation -->
[Statement](../README.md) `R-AFF4QIIJ` · [Q-Q4P5TQK7](../../../public-questions/flatness-of-the-extremal-envelope.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HWK88UY5](../../rees-formulas-for-analytic-weights/proofs/main.md) — Compute the positive divisorial coefficients from the restriction degrees and extend the order inequalities to psh tests.
- [R-GIAW0UKP](../../divisorial-orders-of-envelopes/proofs/main.md) — Bound the orders of the envelope at the first divisor and the nine new divisors, and use the extremal inequality on the pencil generators.
<!-- /inputs -->

**Argument** Use $dd^c=(i/\pi)\partial\bar\partial$. Write $\tau_\varphi=(dd^c\varphi)^n(\{0\})$, $\nu(g,\varphi)=(dd^cg\wedge(dd^c\varphi)^{n-1})(\{0\})$ and $L(g)=\nu(g,\varphi)/\tau_\varphi$. The type $\sigma(g,\varphi)$ is $\liminf_{z\to0}g(z)/\varphi(z)$. For an isolated maximal weight it equals the best coefficient in $g\le c\varphi+O(1)$. Flatness means $\sigma=L$ for every psh germ. The extremal envelope on a bounded hyperconvex neighborhood is the upper regularized supremum of nonpositive psh functions lying locally below finite maxima of tests with $L\ge1$.

Blow up the origin of $\mathbb C^3$ and then the nine transverse base points of a general cubic pencil without reducible members. A sufficiently divisible multiple of $-(dE^*+\sum_i F_i)$, where $E^*$ is the first total transform and $F_i$ are the new exceptional divisors, is relatively very ample for large $d$. Take generators of the direct image, a primary ideal, with logarithmic norm as weight. Their pullbacks generate the line bundle, so the map to the blowup of this ideal contracts no curve. It is finite birational and thus gives the normalized blowup. Write $H$ for the line class and $e_i$ for the exceptional classes on the transformed plane. The restrictions of the polarization before multiplication are $dH-\sum e_i$ on the transformed plane and the hyperplane classes on the nine new planes. Their squares are $d^2-9$ and one, giving by the Rees intersection formula the normalized functional $L=Ae+B\sum(V_i-e)$ where $e$ is ordinary order, $V_i$ the nine new orders and $A/B=d^2$.

Put $b=A+3B$. Bézout gives $L\le be$. Omitting any point gives an ample anticanonical class by irreducibility of the pencil fibers. Indeed after blowing up all nine points the pencil class is nef, and any irreducible plane curve pairing to zero is a pencil member passing through the omitted point. On eight blowups the class thus pairs positively with all curves and has square one. A general pencil avoids the reducible locus of dimension at most seven in the projective space of dimension nine. Hence the sum of the other multiplicities is at most $(3-\gamma)$ times degree for fixed $\gamma>0$, by subtracting $\gamma H$ from the ample class.

In degree $j$ one has $V_i=j+m_i$ with $m_i$ the point multiplicity. Thus $L\le(b-B\gamma)j+B m_i\le(b-B\gamma)V_i$ there, taking $\gamma$ small. On series each $V_i$ takes the minimum over homogeneous terms because radial powers are distinct. Since $A-9B>0$, $L$ on the series is at most its value on each term, giving both stated bounds.

Ideal approximation extends these bounds to psh tests. The divisorial envelope bound therefore gives $e(\psi)\ge1/b$ and $V_i(\psi)\ge1/(b-B\gamma)$. In particular $\psi$ has a pole and is locally bounded elsewhere by Proposition 2. For every nonzero linear form $\ell$, choose a base point off its line. Testing coefficients below the relative type gives $\sigma(\log|\ell|,\psi)\le V_i(\ell)/V_i(\psi)\le b-B\gamma$.

If $\psi$ is flat, type on logarithms is a valuation since generalized numbers are additive and the type of a sum of holomorphic functions is at least the smaller type. It is centered at zero by the extremal inequality $g\le L(g)\psi+O(1)$ and finite by the bound from $e(\psi)$. Let $s<b$ be the least linear value, attained on some coordinate $\ell$ by the valuation inequality. Both pencil generators have $L=3b$ and hence value at least $3b$ by the extremal inequality. In the plane chart of $\ell$ the valuation is nonnegative on the coordinate ring, and both ratios by $\ell^3$ have value at least $3(b-s)>0$. Its center is therefore a base point, where by transversality the ratios generate the local maximal ideal. A linear form through it, divided by $\ell$, belongs to this ideal. The form thus has value at least $s+3(b-s)>b$, contradicting the upper bound for nonzero linear forms.

**References**

- [Question + Result] [Rashkovskii, (2.7)–(2.9), Definitions 1–2, Proposition 2 and §7, pp. 4–5, 9–11, 20](https://arxiv.org/abs/0903.0849v2) — §7, Question 2 (p. 20). Flatness, the finite-maximum envelope and the extremal inequality.
