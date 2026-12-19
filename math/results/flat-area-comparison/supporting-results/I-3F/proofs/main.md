# Proof of testing area curvature by incidence classes `R-VHGAOMWN.3F`

<!-- navigation -->
[Statement](../README.md) `R-VHGAOMWN.3F` · [T-KZVZAFY2](../../../../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../../../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Duality gives $H^1(L)=0$ on each smooth curve for $L=\omega_{\log}^k(-\sum m_i x_i)$. At degree at least $2g$ the system is base point free, by the same argument after removing any point. At degree $2g-1$, a base point $p$ occurs precisely when $L\simeq\omega_C(p)$, by duality and Riemann–Roch. The moving part is then canonical, with a single simple fixed point. For $g\ge2$ the canonical series is base point free. The fixed point cannot be a given mark $x_i$ on the general pointed curve: that equality would require

$$
 \omega_C^{k-1}\simeq\mathcal O_C\left(\sum_j(m_j-k+\mathbf1_{i=j})x_j\right).
$$

The coefficients sum to $(k-1)(2g-2)>0$. Varying any mark with nonzero coefficient gives a nonconstant map to the Picard variety, since multiplication by a nonzero integer has finite kernel. For $g=1$, $N=1$, the same test fails only when every coefficient is zero, exactly the exception in the statement. Outside that exception the general member has the indicated simple zeros: a general hyperplane cuts the moving curve transversely away from the finitely many branch values and prescribed points. For a degree-one elliptic system there is just the fixed point.

**Simple zeros.** Label the $N$ free simple zeros. The resulting stratum has finite area since $m_i-k>-k$, and a simple zero rules out a nontrivial power. On its projectivized multiscale compactification apply Costantini–Möller–Zachhuber, Theorem 1.4. On the tautological line of $q$ the squared norm in their (1) is $h=(kA)^k$, $A=\int_C|q|^{2/k}$. Thus $\mathrm i\bar\partial\partial\log h/(2\pi)=-\alpha_k$. In comparing the curvature power on the ordinary stratum with the corresponding Chern power, dualization reverses both signs. In degree zero use the fundamental class.

This tautological line comes from incidence. For all $n+N$ labels take $M=\omega_{\log}^k$ and $Z=\sum_j(k-a_j)x_j$, where $a_j$ are the allowed pole orders, zero at the extra labels. The lines with these bounds are cut out in $\mathbb P\pi_*M$ by the vanishing of the map from the tautological line to the pulled-back jet bundle $\pi_*(M|_Z)$. Both bundles commute with base change by duality and stability for $M$ and finite flatness for $Z$. This uses no local freeness of $\pi_*M(-Z)$ on the boundary.

Forgetting one free label $y$, let $c$ contract the unstable components of the universal curve. Then

$$
(\omega_{\log})_{\rm new}=c^*(\omega_{\log})_{\rm old}\otimes\mathcal O(y).
$$

Away from contractions this just adds $y$. In codimension one the only contraction is a tail from collision with an old marking; the exceptional term of the relative canonical bundle cancels the correction to that marking's proper transform. Contraction of a bridge requires two nodes and gives no further divisor. The identity extends by normality. Taking $k$th powers gives a subbundle inclusion of the old ambient bundle pulled back to the new base into the new log bundle of sections. Indeed the log bundles of sections commute with base change by duality and stability, and a nonzero section stays nonzero on a retained component. The incidence image lies in this projective subbundle by closure from the smooth stratum. Iterate to obtain the map to $\mathsf X_{g,n}(\boldsymbol m,k)$ preserving the tautological line. Projectivization scales $q$ and does not retain a choice of root. The generic degree, summed over components with stack multiplicities, is therefore $N!$, the number of labelings. The projection formula and $(-k^2)^{-d}$ now give (10.2).

**The elliptic exception.** Here the section line is $\mathbb E^{\otimes k}$, where $\mathbb E$ is the Hodge line. This remains a subbundle of the full log system over $\overline B$: a nonzero dualizing differential is nonzero on some component, and so is its $k$th power. Thus the incidence closure is the base, $\xi=-k c_1(\mathbb E)$, and the area metric is the $k$th power of the Hodge metric. Both come by forgetting all but one mark. The line identification follows on the boundary as well: differentials on a contracted rational tail vanish, and on a contracted bridge the two residues are opposite and determine the differential.

In a period frame the squared Hodge norm is a constant times $\Im\tau$. Near the nodal cubic the parameter $u=e^{2\pi\mathrm i\tau}$ gives the smoothing (glue the two ends of $\mathbb C^*/u^{\mathbb Z}$), and $dz/z$ gives a nonvanishing dualizing frame. On the pointed base $u$ pulls back to a unit times a monomial in the local boundary parameters. Consequently $dd^c\log(-\log|u|)$ has no extra boundary term. Indeed the potential is locally integrable; for any parameter $s$ of positive multiplicity the boundary flux at $|s|=\epsilon$ is $O(1/|\log\epsilon|)$, and the diagonal density is bounded by $C/(|s|^2\log^2|s|)$ there. Mixed terms are integrable by the rank-one formula, and integration by parts on truncated polydisks gives the zero extension. This proves (10.2) for $d=1$. For $d>1$ both powers vanish by pullback from a curve, and $d=0$ is immediate.

**References**

- [Result] [Costantini, Möller and Zachhuber, The area is a good enough metric](https://arxiv.org/abs/1910.14151v3) — (1), the incidence map and Theorem 1.4, p. 4, under the strict finite-area hypothesis: powers of the curvature represent powers of the Chern class. This is a closed-test comparison, not convergence on nonclosed tests.
