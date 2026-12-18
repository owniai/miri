# Proof `R-U3HC2ILS`

<!-- navigation -->
[Statement](../README.md) `R-U3HC2ILS` · [Q-MJVMK91Z](../../../public-questions/restriction-of-retraction-invariant-potentials.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** For a regular model with simple normal crossings special fibre write $p_{\mathcal Y}$ for its monomial retraction. It replaces a valuation by the monomial one at the corresponding stratum, keeping the orders of the vertical components. Invariance means $\phi=\phi\circ p_{\mathcal Y}$ for some such model. Use the normalization $\operatorname{val}(\varpi)=1$.

Choose an snc model $\mathcal X$ with $\phi=\phi\circ p_{\mathcal X}$. For the inclusion $i\colon Y\hookrightarrow X$, resolve the closure of $Y$ in $\mathcal X$ to obtain an snc model $\mathcal Y$ mapping to $\mathcal X$. On the resulting snc model retraction preserves orders of the pullbacks of all ambient vertical components. For $z\in Y^{\mathrm{an}}$, the ambient reductions of $i(z)$ and $i(p_{\mathcal Y}z)$ are related by specialization and lie on exactly the same components. They therefore lie on the same connected branch of their smooth intersection, so their ambient retractions agree. Thus $\phi(i(z))=\phi(i(p_{\mathcal Y}z))$, proving invariance of the restriction.

To check plurisubharmonicity, consider each $\omega$-psh PL approximant separately. Take an ambient model determining both the approximant and $\omega$, and normalize the closure of $Y$ there. The vertical $\mathbf Q$-Cartier divisor pulls back to one representing the restriction, and the total nef class remains nef on vertical curves. The restricted approximants decrease to the continuous restriction of $\phi$, which is therefore $\omega|_Y$-psh.

**Notes** Retraction invariance alone does not assert piecewise linearity.

**References**

- [Question + Result] [Boucksom–Jonsson, §§8.1–8.4, Definition 75 and Question 83, pp. 32–36](https://doi.org/10.5802/crmath.579) — Restriction, monomial retraction and approximation by model potentials.
