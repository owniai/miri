# Proof `R-PAPI18RK`

<!-- navigation -->
[Statement](../README.md) `R-PAPI18RK` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** For fixed $z$ write $f_z(s)=M(g_{-s}z)$. Its derivative at zero is $-\widehat{\mathsf B}(z)$ and the derivatives up to order two are uniformly bounded by averaging on $X$. Also $\ell(g_s x)-\ell(x)=O(|s|)$. Thus all possible preimages lie in $|s|\le2\alpha\ell(z)$, where the symmetric part of $-df_z$ dominates $\ell(z)I/2$ for sufficiently small $\alpha_0$. Strict monotonicity along segments gives uniqueness and invertibility. In the pullback formula the transverse determinant is $|\det df_z(s)|$. To see this, differentiate $g_{-s}g_s x=x$ and project with $dM_x$ after factoring out $dg_s$ from the spatial Jacobian. Equivalently evaluate the defining Gelfand–Leray identity on a tangent frame followed by the $r$ transverse columns. Apply the distortion estimate and the singular value bounds.

The omitted divisors are invariant. If their intersection with a regular fiber had positive smooth fiber volume, varying the transverse parameters in the orbit chart would give a set of positive ambient volume contained in the divisors. Thus the intersection has fiber volume zero. Consequently the inequalities apply to the regular-locus integrals with the prescribed densities.

**Notes** The chart shrinks at singular orbits. Only the coefficient of the radius is uniform.
