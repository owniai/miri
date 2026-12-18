# Proof `R-XHL679SQ`

<!-- navigation -->
[Statement](../README.md) `R-XHL679SQ` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-HWK88UY5](../../rees-formulas-for-analytic-weights/proofs/main.md) — Use the minimum over Rees orders to test analyticity and the intersection formula to compute the two positive coefficients.
<!-- /inputs -->

**Argument** Such a point $p$ exists since torsion is countable. Use $t$ given by a linear form nonzero at $p$. The associated graded algebra of $U_r$ in $\mathbb C[t,u,g]$ is bigraded by radial degree $j$ and transverse weight $\mu$. Indeed only finitely many homogeneous terms of a convergent series contribute to its initial form, with distinct radial powers, and each contributing part is itself the initial form of a homogeneous polynomial. Thus any finite generating set can be split into bihomogeneous generators. In degree $j$ one has $\mu\le3j$, with equality only for cubic powers. Factor out $G$ as often as possible. The remaining degree $l>0$ polynomial has restriction to $C$ of order strictly below $3l$ by nontorsion. This bounds its transverse order from above. Thus all positive-degree zero-defect initials, with defect $3j-\mu$, are divisible by the initial of $g$. If there were a finite set of bihomogeneous generators, the ratios of defect to degree for the generators of positive defect would have a positive lower bound $\epsilon>0$. Thus every positive-degree initial of defect below $\epsilon j$ would have the same divisibility as the zero-defect initials.

To contradict this divisibility, blow up nine successive points along $C$ starting at $p$. Its strict transform $C'=3H-\sum e_i$ in the basis of total transforms has square zero and is nef. For integral ample $Q$ take a base-point-free multiple of the ample class $hC'+Q$, say $dH-\sum m_i e_i$, and a member missing the last intersection of $C'$ with the exceptional locus. Adding back $\sum m_i e_i$ gives the pullback of a degree $d$ plane curve. In coordinates $(u,g/u^9)$ there its equation in the frame $t^d$ is $u^{\sum m_i}$ times a unit, because each total exceptional transform contributes order one. Thus $\mu/d=\sum m_i/d\to3$ as $h\to\infty$, and the transverse initial contains the term $u^{\sum m_i}$ with nonzero coefficient. It is not divisible by $g$, contradicting finite generation.

If $c\log|J|+O(1)$ had type $\lambda V$ on logarithms, with $V$ an integral rescaling of $U_r$, the Rees minimum would give $\min_W W(f)/W(J)=c\lambda V(f)$ over the Rees orders of $J$. Thus $\alpha=1/(c\lambda)$ is rational by testing any nonzero nonunit, and $\overline{J^k}=\{V\ge k\alpha\}$ by the Rees criterion. Write $\alpha=p'/q'$ and $P_k=\{V\ge k\}$. Then $P_{p'k}=\overline{J^{q'k}}$, so the $p'$-th Veronese of $\bigoplus_{k\ge0}P_k T^k$ is, after regrading, the normalization of the Rees algebra of $J^{q'}$. It is finite type over the excellent local ring. The full algebra is integral over it with finite fraction-field extension (adjoin $T$), hence finite by finiteness of normalization. Quotienting by $\bigoplus P_{k+1}T^k$ gives the impossible finite generation over $\mathcal O_0/P_1=\mathbb C$.

Return to the blowup of the origin in $\mathbb C^3$ and blow up the ideal supported at $p$ given by $(t,g,u^9)$. Its fiber is a projective plane since the generators form a regular sequence. The chart $(u,t/u^9,g/u^9)$ is smooth at the generic point of the fiber, so normalization gives only the new order $U_9$. Take a sufficiently positive relative polarization, using the negative of the ideal divisor together with a large multiple of the pullback of the negative first exceptional divisor. Use a sufficiently divisible relatively very ample multiple and take the logarithmic norm of generators of its direct image, a primary ideal. Its pullback generates the line bundle, so the induced map to the blowup of this ideal contracts no curve and is finite birational. Thus this model is the normalized blowup. The intersection formula gives $L=ae+bU_9$ with $a,b>0$ of rational ratio. Further resolution adds no positive intersection weights by the projection formula.

**Notes** The two cubic constructions require different configurations. Here the nine points are successive points along a smooth cubic, not the nine transverse base points of a pencil.

**References**

- [Question] [Rashkovskii, §7, Question 5, p. 20](https://arxiv.org/abs/0903.0849v2) — The question asks whether elementary weights representing Rees valuations are analytic. Here the obstruction already appears on logarithms of holomorphic germs.
