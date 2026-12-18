# Proof `R-FQMKFI49`

<!-- navigation -->
[Statement](../README.md) `R-FQMKFI49` · [A-SSQKXN4L](../../../applications/geometric-recovery-in-stable-families.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-YTVZ6XHM](../../finite-dimensional-pressures/proofs/main.md) — Convergence of random section masses and divisor currents on each resolved component with the canonical density.
- [R-76J3MKFD](../../vanishing-filtration-domination/proofs/main.md) — Identify the finite-integral subspace and compute the rank proportions.
- [R-BC66FZLT](../../projective-evaluation-hyperplanes/proofs/main.md) — Continuity and semipositivity of the projective weights used in the block disintegration.
<!-- /inputs -->

**Argument** On a resolution $Y_i$ of a normalization branch the pullback $L_i$ of $K_X$ is big and semiample. By the conductor formula and log canonicity it is $K_{Y_i}+\sum a_jD_j$ with $a_j\le1$ and simple normal crossings support. In a smooth semipositive reference metric the intrinsic density becomes $|s|_{h_i^k}^{2/k}\sigma_i$ with $\sigma_i$ locally comparable to $\prod |z_j|^{-2a_j}$ times smooth volume. The finite-area characterization gives $W_{k,i}=H^0(Y_i,kL_i-D_i)$ for the reduced coefficient-one divisor $D_i$. Sections of the pulled-back bundle descend to the normal branch by the projection formula. Their values on both sides of each generic conductor vanish, so they glue at the ordinary double locus in codimension one. The $S_2$ property and invertibility of $kK_X$ extend the result uniquely, giving $W_k=\bigoplus_i W_{k,i}$. The ranks satisfy $r_i=\dim W_{k,i}=k^n L_i^n/n!+O(k^{n-1})$.

Berman–Guenancia gives on each resolution a finite-energy potential $\phi_i$ normalized by $\mu_i=\mathrm{MA}(\phi_i)=e^{\phi_i}\sigma_i$. This supplies the integrable trial and identifies the limit in the three-pressure result at $w=0$. In particular the branch direction sampled by the curvature power of $a_i=k\log A_i$ gives convergence of section volume in expected total variation to $\mu_i$, and of the divided zero current to $\theta_i+dd^c\phi_i$. It remains to identify the branch directions under sampling on the direct sum.

On the locus where all blocks are nonzero choose local projective representatives and let $z_i$ be their nonzero scales, the last one fixed to one. With $b$ branches and $R=\sum_i r_i$ define $u_i=\log|z_i|^2+a_i$ and $x_i=e^{u_i/k}/\sum_j e^{u_j/k}$. The total weight is $k\log\sum_i e^{u_i/k}$. For smooth weights its Hessian is $\sum_i x_i dd^c a_i$ plus the covariance term on the differentials of $u_i-u_b$ for $i<b$. Its coefficient matrix $M_{ij}=k^{-1}(x_i\delta_{ij}-x_ix_j)$ equals the Jacobian of $(x_i)_{i<b}$ with respect to $(\log|z_j|^2)_{j<b}$ and has determinant $k^{1-b}\prod_i x_i$. In the top power exactly $b-1$ covariance factors and $r_i-1$ factors from each block survive. Only the radial and angular parts of the covariance term then contribute. Integrating angles with probability $d\arg z_i/(2\pi)$ and changing radii to $x_i$ gives the joint law

$$
\frac{(R-1)!}{\prod_i(r_i-1)!}\,\prod_i x_i^{r_i-1}\,dx_1\cdots dx_{b-1}\ \prod_i(dd^c a_i)^{r_i-1}.
$$

The block weights are continuous semipositive by the projective construction. Unitary convolution and local uniform convergence extend the identity by Bedford–Taylor continuity on the nonzero locus. The complement is analytic and has zero mass for a continuous psh potential. Thus the directions are independent of the proportions, which have the Dirichlet law of parameters $r_i$. Their means $r_i/R$ tend to $L_i^n/K_X^n$ and their variances are $O(1/R)$. The total section volume is the mixture with weights $x_i$, so the triangle inequality and branch convergence prove the volume assertion. Zeros depend only on the directions, giving simultaneous convergence on the finitely many branches.

**Notes** A stable nodal curve with elliptic normalization has cusp density comparable to $dT/T^2$ with $T=-\log r$. A section vanishing to order $b$ gives a log density ratio growing as $2bT/k-2\log T$. Thus the uncut relative entropy can be infinite at every degree. The Dirichlet parameters contain no extra factor of $k$.

**References**

- [Berman–Guenancia, Theorems A, C and 3.2, arXiv:1304.2087v2](https://arxiv.org/abs/1304.2087v2) — the finite-energy Kähler–Einstein solution on the resolved log pair and its interpretation on a stable variety.
