# Proof `R-LK6X0K3I`

<!-- navigation -->
[Statement](../README.md) `R-LK6X0K3I` · [Q-26CGUUU0](../../../public-questions/relative-extremal-functions.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-LXCDW2R3](../../simultaneous-dirichlet-approximation/proofs/main.md) — Apply the quotient estimate at the contact level and propagate constancy across the contact set.
<!-- /inputs -->

**Argument** Let $u$ be the upper regularization of the supremum of nonpositive psh functions at most $-1$ on $K$. Thus $-1\le u\le0$ and $u\ge A\rho$ for a smooth strictly psh defining function $\rho$ and large $A$. Choose continuous admissible $a_j$ increasing to $u$ almost everywhere, with $a_j\ge\max(-1,A\rho)$. Indeed by Choquet's lemma it suffices to approximate each of countably many competitors bounded below by $-1$. Cegrell's continuous decreasing zero-boundary approximants are eventually below $-1+\epsilon$ on $K$ by compactness. Divide by $1-\epsilon$, take the indicated maximum, then successive finite maxima. If $u=0$, a subsequence of the $a_j$ with summable local $L^1$ norms would sum to a psh pole on $K$, impossible. All these functions, including $u$, are in $\mathcal E_0$ by the barrier and mass comparison.

**Contact.** We give the measure argument also for irregular $K$. Write $\omega=dd^c\rho$ and $H=dd^cu$. For a fixed product $T$ of $n-1$ forms $dd^cf_i$ with bounded zero-boundary finite-mass potentials $f_i$, the form $Q_T(f,g)=\int(-f)dd^cg\,T$ on their differences is symmetric positive semidefinite. Indeed symmetry is Cegrell integration by parts. For smooth differences vanishing at the boundary, positivity follows by integration by parts against the positive closed current, using compact cutoffs in collars of width $\delta$. The error is bounded by a constant times the trace mass of the collar since the difference is $O(\delta)$ there. The same holds for continuous potentials by uniform smooth approximation as in the quotient estimate and symmetry. For the uniform approximation from above by $s\ge h+t\rho$, mixed comparison gives $\int dd^cs\,T\le\int dd^c(h+t\rho)\,T$, providing a uniform mass bound. For decreasing continuous approximants $f_i,g_i$ to bounded potentials, $\int(-f_i)dd^cg_i\,T$ tends to $\int(-f)dd^cg\,T$. For the upper bound use symmetry and monotonicity in both slots. For the lower bound fix $-f_m$ in place of $-f_i$ for $i\ge m$, pass to the limit on compact cutoffs by weak convergence, then let $m$ increase. This proves positivity by polarization.

In particular for any $a_j\le b_j\le u$ with $b_j$ psh, $Q_T(b_j,b_j)$ is uniformly bounded. Smooth approximants $s$ to $u$ can be taken arbitrarily close to $u$ in $Q_T$ by the preceding convergence and the uniform approximation of each continuous stage. The same approximation applies to each fixed bounded $\mathcal E_0$ potential $f$. Hence for every fixed finite list of such functions

$$
\int (u-b_j)\, dd^c f_1\cdots dd^c f_k\,\omega^{n-k}\longrightarrow0\qquad(0\le k\le n).
$$

The case $k=0$ is bounded convergence. For the next step replace $dd^c f_k$ by $dd^cs$ with $T$ the product of the remaining factors. The error is uniformly small by Cauchy–Schwarz for $Q_T$, and $dd^cs\le C_s\omega$ gives the previous case. For $b_j=a_j$ and $f_i=u$ this shows $u=-1$ almost everywhere on $K$ for $H^n$.

To see that $H^n$ vanishes off $K$, take a closed ball away from $K$ in the domain. Replace $a_j$ there by the continuous zero-Monge–Ampère solution for its boundary data. It dominates $a_j$ and the pasted function $b_j$ remains admissible.

To construct the solution, first solve the problem with smooth approximating boundary data and positive density $t^n$ relative to the standard form on the ball. Guan–Li applies after subtracting the quadratic potential of that form, using a smooth extension of the data plus a large multiple of the ball defining function as subsolution in the original variable. Two solutions differ in uniform norm by at most the boundary error plus $|t-t'|$ times the sup norm of the defining quadratic. This follows by adding $|t-t'|$ times that negative quadratic to the smaller-density solution and comparing in both directions. Thus as $t\to0$ the solutions converge uniformly and their limit has zero measure by integration by parts in the mixed expansion. The same comparison with a small quadratic perturbation of $a_j$ gives domination. Comparison also gives $b_i\le b_j$ for $i\le j$.

Write $B_i=dd^cb_i$ and $E_i=\int(-b_i)B_i^{n-1}\omega$. Integration by parts telescopes for $j\ge i$ to

$$
E_i-E_j=\sum_{s=0}^{n-1}\int (b_j-b_i) B_i^{n-1-s}B_j^s\omega.
$$

All terms are nonnegative, so $E_i$ decreases to a finite limit $E_\infty$. Keep only $s=0$ and let $j$ increase with $i$ fixed. The fixed-product convergence just proved gives $\int(u-b_i)B_i^{n-1}\omega\le E_i-E_\infty\to0$.

For any interior smooth compactly supported test, expand the difference of the two top powers and integrate by parts. Its pairing is bounded by a constant times
$\sum_{i=0}^{n-1}\int(u-b_j)\omega H^i(dd^cb_j)^{n-1-i}$.
Replacing a factor $dd^cb_j$ by $H$ changes the integral by $-Q_T(u-b_j,u-b_j)\le0$ with the remaining factors as $T$. Thus every term is at most the term with no $H$, which tends to zero by the energy bound. Thus $H^n$ is carried by $\{u=-1\}$.

In a decomposition $u=v+w$, both summands are nonpositive, bounded and dominate $u$, hence belong to $\mathcal E_0$ by comparison. The quotient estimate with $b=-1$ gives $d(v/u)=0$ almost everywhere where $u>-1$. This includes a connected outer collar. Indeed a bounded connected smooth strictly pseudoconvex domain in dimension at least two has no inner boundary component. At a farthest point of the enclosed hole from an interior point of that hole, the squared distance has nonpositive tangential Hessian on the boundary. Its ambient Hessian is positive and the derivative of the defining function directed out of the hole is negative. The Lagrange multiplier rule gives a negative definite tangential Hessian of the defining function, contradicting positivity on a complex tangent line.

Write $v/u=c$ on the collar, $h=v/u-c$ and $G=hu=v-cu$. Both $h,G$ are bounded compactly supported Sobolev functions. Since $\nabla u=0$ almost everywhere on the level set $\{u=-1\}$, one has $\nabla h\cdot\nabla u=0$ almost everywhere. Put $\mu=\Delta u$. For uniformly bounded smooth approximants $h_j$ with fixed compact support, converging in $W^{1,2}$ and almost everywhere, the squares converge in $W^{1,2}$. Thus $\int h_j^2\,d\mu\to-2\int h\nabla h\cdot\nabla u=0$. As $|\Delta G|\le\mu$, testing against $h_j u_j$ for bounded smooth local approximants $u_j$ of $u$ gives a limit zero by Cauchy–Schwarz. The products converge in $W^{1,2}$, so $\int|\nabla G|^2=0$. Compact support and uniqueness of psh representatives yield proportionality everywhere.

This extremality descends along any finite proper surjective holomorphic map $\pi:D\to\Omega$ from such a domain $D$ onto a bounded domain. For the unregularized envelopes pullback gives one inequality, and taking the maximum over each finite fiber gives the other. The fiber maximum is psh off the branch locus by the inverse branches. It is upper semicontinuous by properness and agrees across the branch locus with the removable extension, since a psh function upstairs is the upper limit of its values off the inverse branch locus by the submean inequality. After regularization the identity holds off the branch locus and thus everywhere by uniqueness of representatives. Also $\pi^{-1}K$ is nonpluripolar if $K$ is. Otherwise off the branch locus push a local pole down by summing poles on the finitely many sheets. At a branch point, choose disjoint neighborhoods of the finitely many preimages and a local negative pole on each neighborhood. Sum the poles over the inverse sheets, counting multiplicities. This is locally bounded above, extends across the branch locus and is $-\infty$ on $K$ there by upper semicontinuity of the original poles. It is finite almost everywhere off the branch locus. This contradicts nonpluripolarity. Pull back any decomposition and use surjectivity.

For the counterexample take the preimage of $(-2,2)^2$ in logarithmic coordinates $X=(x,y)=(\log|z_1|,\log|z_2|)$. It is hyperconvex by the exhaustion $\max(|x|,|y|)-2$. Take $K$ over the four vertices of the diamond $|x|+|y|\le1$. Its relative extremal function is
$U=\max(-1,|x|-2,|y|-2,(|x|+|y|-4)/3)$.
It is an admissible convex function of logarithmic coordinates. Conversely the supremum of the coordinate rotations of any competitor is still psh by compactness and is convex in $X$. Interpolate on the diamond, then on the four triangles from an outer edge to the nearest diamond vertex and the four from an outer vertex to the nearest diamond edge. Use interior dilates and take limits at the outer boundary. This gives the indicated upper bound.

Let $h=x$ on the diamond, zero at the four outer vertices and affine on each triangle. For small $\epsilon>0$, $U\pm\epsilon h$ remain convex. Each supporting plane was strictly below the values at all subdivision vertices outside its own face, and all these finitely many strict inequalities persist. Both perturbations vanish at the boundary, are negative inside and average to $U$. Neither is proportional to $U$. The same example works for a connected compact set with interior, by taking the entire preimage of the closed diamond. Indeed $U=-1$ there and the larger constraint set can only decrease the envelope.

**Notes** The original wording leaves the domain unspecified. In the contact proof the energy difference controls the moving measure first. Replacing a moving factor by the limiting Hessian decreases the error. The negative example has corners on the ambient boundary and a continuous unregularized extremal function. The contact property is proved directly.

**References**

- [Question] [Carlehed–Wiegerinck, p. 3](https://arxiv.org/abs/math/0203156v1) — The wording leaves the ambient domain and “sufficiently regular” unspecified. The question follows the concentric-ball example; see pp. 1–3 for the cone convention.
- [Cegrell (2004), Theorems 2.1, 3.2 and 4.2, remark after Definition 4.6, Proposition 5.1 and Corollary 5.6, pp. 160–167, 169–170](https://www.numdam.org/item/AIF_2004__54_1_159_0.pdf) — Continuous approximation, integration by parts and finite mixed masses on bounded hyperconvex domains.
- [Guan–Li, Theorem 1.2, p. 3](https://arxiv.org/abs/0906.3548v1) — Smooth positive-density Dirichlet problems on interior balls with smooth boundary values and a strict subsolution. A large quadratic gives the required continuous subsolution, smooth near the boundary.
