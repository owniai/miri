# Proof `R-DT0OGD6S`

<!-- navigation -->
[Statement](../README.md) `R-DT0OGD6S` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Let $G_y=\int_0^\infty(p_s(\cdot,y)-1)\,ds$ for the heat kernel relative to $m$. Positivity, mass conservation and the spectral gap give $G_y\ge-a$, $\sup_y\|G_y\|_1\le b$ and $\|P_tG_y-G_y\|_1\le2t$ by shifting the integral. For $\Delta v\le C$, Green's formula gives $v-mv=G*(Cm-\Delta v)$ with a positive measure of mass $C$. This applies on almost every slice by Fubini and separability of the test function space.

Set $g_t=P_t^{\otimes N} H_N$. When differentiating the heat kernel in one coordinate, first subtract the mean of the corresponding slice. The centered slice has $L^1$ norm at most $bC$. All the other heat kernels are probabilities. Thus one can take $L_t=bC\sup|\nabla p_t|$. By symmetry and optimal matching between equal-weight arrays, $|g_t(\mathbf x)-g_t(\mathbf y)|/N\le L_tW_1(\widehat\mu_{\mathbf x},\widehat\mu_{\mathbf y})$. Now $g_t/N\le h_N+Ct$. Integrate the comparison in $\mathbf y$ against the product law to get the heat matching inequality. A product of optimal couplings gives the Lipschitz assertion. Projecting to a $\delta$-net of size $l$ bounds $e_N$ by $2\delta+\operatorname{diam}(X)\sqrt{l/N}$, by the variances of the frequencies.

Replace one coordinate at a time by $m$. The slice lower bound gives the pointwise assertion first for $g_s$ and then in the canonical limit. For product densities the $L^1$ bound gives the first inequality in the heat bias bounds. For the second, replace one $\mu$ by $P_t^*\mu$ at a time and use the estimate for $P_tG_y-G_y$. Division by $N$ cancels the number of replacements.

**Notes** The constants may depend on the manifold, real dimension and heat time. Averaging cancels the label count. The canonical heat representative gives $P_t^{\otimes N}H_N/N\le H_N/N+Ct$, and the Green lower bound gives $H_N/N\ge M_N(m)-aC$.
