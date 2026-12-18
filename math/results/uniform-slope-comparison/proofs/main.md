# Proof `R-0APNVLRS`

<!-- navigation -->
[Statement](../README.md) `R-0APNVLRS` · [Q-X0WZZD8H](../../../public-questions/uniform-slope-comparison.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Use Pan's normalization. The slope is the supremum of $\gamma\ge0$ with $\phi\le\gamma\log|\mathfrak m_x|+O(1)$, using the norm of local generators. On a projective log resolution write $\mathfrak m_x\mathcal O=\mathcal O(-D)$ with $D=\sum_{i=1}^r m_iE_i$. Denote the generic Lelong numbers of the pullback by $a_i$. Pan's formulas give

$$
s=\min_i a_i/m_i,\qquad \nu=\sum_i a_i E_i(-D)^{n-1},\qquad -\left(\sum_j a_j E_j\right)|_{E_i}\ \text{pseudoeffective}.
$$

Here $n=\dim_x X\ge1$. The intersection weights are nonnegative since $-D$ is relatively generated. Their sum with coefficients $m_i$ is $e(x)=\nu(\log|\mathfrak m_x|,x)$, the Hilbert–Samuel multiplicity as in Pan's (1.2).

**Control on compact sets.** For $n=1$ the normalization has one point over $x$ and the constant is one. For $n\ge2$ let $H$ be an integral relatively ample line bundle and $q_{ij}=E_iE_jH^{n-2}$. Pseudoeffectivity gives $\sum_j a_jq_{ij}\le0$. Distinct meeting components have $q_{ij}\ge1$, so on every edge $a_j\le|q_{ii}|a_i$. The fibre is connected by local irreducibility and connectedness over the normalization. A simple path from a minimizing vertex to any vertex has at most $r-1$ steps, hence

$$
\max_i a_i/m_i\le C s,\qquad C=\max_i m_i\,\max(1,\max_i|q_{ii}|)^{r-1}.
$$

This also applies at slope zero. Take $F(X,x)$ to be the minimum of these positive integers over local projective resolutions and polarizations.

Summing against the nonnegative weights $m_i E_i(-D)^{n-1}$ gives $\nu(\phi,x)\le F(X,x)\operatorname{mult}(X,x)s(\phi,x)$.

It remains to bound this minimum uniformly near a varying centre. In a local representative $U$ fix any irreducible closed analytic parameter germ $T\subset U$. Principalize the ideal of the graph $\Gamma$ of $t\mapsto t$ in $U\times T$ by a local projective log resolution, also principalizing the pullback of the singular locus of $U$. Take the map to be an isomorphism over $(U_{\mathrm{reg}}\times T_{\mathrm{reg}})\setminus\Gamma$. Work near the graph and include all exceptional divisors in the normal crossing support. The support of the inverse graph and the closed intersection strata involving one of its components are proper over $T$, because the graph is isomorphic to $T$ and the modification is proper. Shrinking at the original germ leaves only finitely many such strata. Fix a relatively ample integral bundle on this resolution.

Delete the singular locus of $T$, the images of nondominant strata and the critical values of the remaining projections. The rank loci are defined even over the singular locus by testing rank $<\dim T$ after embedding $T$ in a polydisc. Their images are analytic by properness and do not contain $T$ by Sard's theorem over the smooth locus. Over the remaining open set each fibre of the resolved space is smooth near the inverse graph and transverse to all incident divisors, since the deepest stratum through each point maps submersively. The graph ideal restricts to the maximal ideal by restriction of its generators. Thus the restricted divisor principalizes this maximal ideal with unchanged coefficients. Properness permits shrinking the target near the fibre to keep this smooth part. No fibre component near it is contained in the exceptional locus or the inverse singular locus, by transversality, so the restricted map is birational and gives the required local resolution.

Each divisor over the graph now forms a proper smooth family. The connected components of its fibres are exactly their irreducible components. Their number and the integrals defining $e(x)$ and (for $n\ge2$) $q_{ii}$ are locally constant up to permutation by differentiable local triviality. Indeed the self-intersection is computed by restricting the ambient component's line bundle, since different branches of its smooth fibre are disjoint. Monodromy only permutes the finite list. We therefore obtain a single bound on the connected dense open set of the irreducible representative.

Apply this argument first to $T=U$, then induct on dimension by applying it to each irreducible germ of the excluded set. Finiteness of the local branches gives a common neighbourhood with finitely many bounds, and a finite subcover handles a compact set.

If boundedness in Question 3.6 is instead required globally on every noncompact space, take an entire function $g$ with precisely the zeros $n\ge2$ of multiplicities $n$, by the Weierstrass product theorem. The connected normal surface $xy=g(z)$ has local equations $xy=w^n$. Here $\log|x|$ has slope one by the axis $y=w=0$ and Demailly–Lelong number $n$ by its divisor $n(x=w=0)$. The surface multiplicity is two, so no finite global bound exists.

**Notes** Pan's fixed-centre resolution formulas apply to locally irreducible reduced germs. The order of the embedded defining ideal printed on p. 2 need not equal the multiplicity used on p. 6. Even with that order in place of multiplicity, wherever defined, the bound holds with the locally bounded invariant $e(x)F(X,x)$, since the order is at least one. Uniformity uses only the proper strata over the graph. The ambient resolution need not be proper over the parameter alone.

**References**

- [Question + Result] [Pan, Question 3.6 (p. 14), Theorem A, Lemmas 1.4–1.6 and (1.2) (pp. 2, 5–6)](https://arxiv.org/abs/2403.08620v2) — The compact bound and the fixed-centre resolution formulas.
