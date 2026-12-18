# Proof `R-83GULFTV`

<!-- navigation -->
[Statement](../README.md) `R-83GULFTV` · [Q-2VTAL030](../../../public-questions/saturation-under-reduction.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** For a regular model with simple normal crossings special fibre write $p_{\mathcal Y}$ for its monomial retraction. It replaces a valuation by the monomial one at the corresponding stratum, keeping the orders of the vertical components. Use the normalization $\operatorname{val}(\varpi)=1$.

Write $b=\sup\phi$, $U=\{\phi<b\}$. By Boucksom–Jonsson Theorem 87(iii), the centre on $\mathcal X$ is $\operatorname{red}_{\mathcal X}(U)$. Suppose $\mathcal X$ determines $\omega$ and take $\xi$ in this image, with closure $B$ and a point $z\in U$ reducing to $\xi$. Principalize the ideal of $B$ on a dominating snc model $\mathcal Y$. By Lemma 72(ii) take it high enough that $\phi(p_{\mathcal Y}z)<b$. The associated stratum has closure dominating $B$ since the inverse image of $B$ is a union of components and the closure contains the reduction of $z$. By continuity on the face, choose a rational point of the same open face with strict inequality. This point is divisorial by §8.3, hence a vertex on some higher snc model. Its centre on $\mathcal X$ is still $\xi$ by the open-face description of reduction. Thus on a fixed higher $\mathcal Y$ some component mapping onto $B$ has positive vertex deficit $b-\phi(x_i)$.

Write $\mathcal Y_0=\sum m_i E_i$ with vertices $x_i$. The components with image exactly $B$ cover the fibre over $\xi$: by principalization the inverse image of $B$ is a union of components, and those with smaller image miss this fibre. Since the target is normal, the fibres are connected, so the intersection graph of these components over $\xi$ is connected.

Let $\phi_\alpha$ decrease to $\phi$ through $\omega$-psh PL functions and $b_\alpha=\sup\phi_\alpha$. Compactness gives $b_\alpha\downarrow b$. On an snc model $g\colon\mathcal Z\to\mathcal Y$ determining an approximant, let $-D_\alpha$ represent $\phi_\alpha-b_\alpha$. Then $D_\alpha\ge0$ and $-D_\alpha$ is nef over $\mathcal X$ since $\omega$ comes from there. Put $D_{\alpha,\mathcal Y}=\sum_i m_i(b_\alpha-\phi_\alpha(x_i))E_i$. At each vertex upstairs the approximant is bounded above by its value after retraction to $\mathcal Y$ and then by affine interpolation of vertex values, by Lemma 72. Hence $D_\alpha\ge g^*D_{\alpha,\mathcal Y}$, with equality on strict transforms.

Put $d=\dim B$, $f=\dim X-d$. For $f>0$ choose relatively very ample $H,J$ on $\mathcal Y,\mathcal X$ and use the same letters for pullbacks. For every $E_j$ with image $B$, with strict transform $E'_j$, one has

$$
0\ge D_\alpha E'_j H^{f-1}J^d\ge D_{\alpha,\mathcal Y} E_j H^{f-1}J^d .
$$

The first intersection uses curves contracted over $\mathcal X$ after cutting the base to points. The second uses the effective difference missing $E'_j$ and the projection formula. In the rightmost expression all off-diagonal coefficients are nonnegative and those of neighbours over $\xi$ are strictly positive, since their intersection dominates $B$. Passing to the limit shows that zero deficit at $j$ forces zero deficit at each neighbour. This contradicts connectedness and the strict vertex already found. For $f=0$ the fibre is a point by normality in codimension one. Every point reducing to $\xi$ has positive retraction weight on at least one of the indicated components, so convexity and retraction force its value below $b$.

Without the model hypothesis, start with the standard projective line over the valuation ring. Blow up a special-fibre point to obtain $E$, then a smooth nonnodal point of $E$ to obtain $F$. Use the form determined by $H-E/2$ on the first blowup for $H$ the pulled-back hyperplane. It has degrees $1/2,1/2$ on the components. The potential of $-F/4$ on the second blowup makes the resulting degrees $1/2,1/4,1/4$, hence is psh. Its supremum is zero. The vertices of $E,F$ have the same reduction on the original model and values $0,-1/4$, disproving saturation there.

**References**

- [Question + Result] [Boucksom–Jonsson, §§8.1–8.7, Lemma 72, Theorem 87 and Question 88, pp. 32–37](https://doi.org/10.5802/crmath.579) — Approximation, convexity on skeleta, the centre of the strict submaximum set and the inverse-image question.
