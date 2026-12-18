# Proof `R-SFXWB7QH`

<!-- navigation -->
[Statement](../README.md) `R-SFXWB7QH` · [A-Q7AB76B6](../../../applications/partition-functions-and-secondary-scales.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-EENHF3WK](../../uniform-gibbs-polystability/proofs/main.md) — Strict centered entropy margin and orbit properness for KE pairs.
- [R-GZVC1KMY](../../resolution-entropy-comparison/proofs/main.md) — Entropy comparison, independent recovery and the centered determinant moment.
- [R-ZOSZJM6R](../../normalized-potential-compactness/proofs/main.md) — Uniform hyperplane inverse moments after lifting to a resolution.
- [R-O70N2B10](../../klt-energy-graph-thresholds/proofs/main.md) — Use the joint energy graph LDP at zero tilt for a klt pair.
<!-- /inputs -->

**Argument** Write $L=-(K_X+\Delta)$, $N=h^0(kL)$, and $H_k=-\log\|\det\|^2/(kN)$ for an orthonormal basis. The threshold is the supremum of $t$ with finite integral of $e^{NtH_k}$ against the product of the adapted probability $\nu$. Use a maximal-compact-invariant Hermitian form on $W=H^0(pL)^*$ for a fixed sufficiently divisible embedding degree $p$, with root Fubini–Study metric. For the adapted reference, entropy minus dual energy evaluated on a normalized Monge–Ampère measure is the Mabuchi functional by Definition 4.2(ii) of Berman et al. Finite entropy gives finite energy by their Theorem 2.17. Thus Theorem 4.8 identifies the minimizing measures with KE measures. Theorem 5.1 relates any two by a complex one-parameter subgroup whose imaginary part fixes the initial metric. Theorem 5.2 gives the complexification of its compact isometry group.

Here $h$ is the largest weight on the dual of the degree-$p$ sections divided by $p$, $r$ is the sum of positive roots and $w_k$ the log modulus of the determinant character along $\exp a$. The natural lift has $h>0$ off zero and $w_k=o(kN)$ on unit directions by vanishing Futaki character and the integral energy formula. Indeed the largest weight bounds the derivative of the orbit log norm, whose mean against curvature probability vanishes and which is nonconstant for a nonzero effective direction. For fixed $g$, write $w_g=-\log(g^*\nu/\nu)$. The energy change under pushforward is $\rho w_g$ by Futaki vanishing, whereas the exact determinant change is $\sigma_N w_g+\log|\chi_k(g)|^2/(kN)$, $\chi_k$ the determinant of the section action $(g^{-1})^*$ and $\sigma_N$ the empirical law. Indeed evaluation at $gx$ uses pullback by $g$ on sections, of determinant $\chi_k(g)^{-1}$, and the lift contributes the product of the volume ratios. Taking independent means on a basis of torus directions gives the uniform character estimate.

A strict centered margin extends to a small band by mixing $O(|M|)$ mass from fixed regular balls whose moments surround zero, then using entropy convexity and a normalized dual test for the energy. Entropy comparison gives a uniformly higher determinant moment on this band. Average over group elements moving a configuration into the band. Let $D=\dim W$. In general position any $D$ lifts span $W$. Along a divergent Cartan sequence, pass to limiting directions and compact factors. All but at most $D-1$ points have nonzero projection to the limiting highest-weight space. Their log norms grow at the maximal limiting slope, uniformly positive on unit directions. The other slopes have a fixed lower bound. Thus for $N$ large the empirical orbit weight is proper. At a minimum its derivative is zero moment and a fixed ball there stays in the band.

For the reverse estimate, restrict to a compact patch of positive volume in the band. Choose the patch in general position, avoiding the kernel of the normalized group matrix as well as the determinant and boundary divisors. Such patches exist by sampling the centered curvature law for a fixed band and then perturbing within it. The set of translations hitting this patch has bounded Haar volume. Otherwise some divergent matrices take one patch point to another. Normalizing by operator norm yields a nonzero singular limit since opposite maximal slopes are positive. At least $N-D+1\ge D$ image points then lie in a proper subspace, impossible on a compact general-position patch. Finitely many patches suffice by compactness of normalized matrices. For $T=g/\|g\|$, put $f_T=-p^{-1}\log(\|Tz\|^2/\|z\|^2)$. A maximizing unit linear form and normalized potential exponential integrability on a resolution give a uniform small exponential moment under the adapted law, by Hölder and klt integrability. The exact change of variables leaves $e^{NtH_k+(1-t)N\sigma_N f_T}$ inside the Haar integral. Hölder with the higher centered moment bounds this integral over the band from above, and $f_T$ is bounded on the chosen reverse patches. These bounds need only be uniform in $g$ and $t$ near one at fixed $k$. Hence at fixed large $k$ near $t=1$, the partition function is comparable to the Haar integral of $|\chi_k(g)|^{2t/k}\|g\|^{-2(1-t)N/p}$.

The Cartan Jacobian is proportional to $\prod_{\alpha>0}\sinh^2\alpha(a)$. Translating into the chamber by a fixed interior vector bounds the wall factors from below. On each simplicial cone of linearity the resulting exponential integral is a product of reciprocal ray slopes $(1-t)Nh-tw_k/k-r$. This proves the threshold and gives pole order equal to the largest dimension of a minimizing face.

For the Grassmannian the connected group is projective linear. Indeed automorphisms preserve the generator of the Picard group and thus lines. The maximal linear families of adjacent $s$-planes are those containing a fixed $(s-1)$-plane or contained in a fixed $(s+1)$-plane, as is seen by fixing two members and considering their intersection and sum. The identity component preserves both types. Incidence therefore induces an action on $(s-1)$-planes preserving adjacency. Iteration reduces to projective space and incidence recovers the original action. The tangent bundle is the homomorphism bundle from the tautological bundle to the quotient, so the Plücker power is $d$. The homogeneous metric in this class is KE by isotropy irreducibility. The determinant character is trivial by semisimplicity. For decreasing chamber coordinates summing to zero one has $h=d\sum_{i\le s}a_i$, $r=\sum_{i<j}(a_i-a_j)$, and the ratio $r/h$ on the $j$th fundamental ray is $j(d-j)/[\min(j,s)(d-\max(j,s))]$. Maximization gives the formula, with a double pole exactly for $d=2s\ge4$.

**Centered reduction.** Let $\sigma$ be the empirical measure and $q_N(\sigma)$ the indicator of $|M(\sigma)|<N^{-1/4}$ divided by the Haar mass of transformations sending $\sigma$ into this ball. On the general-position set the denominator is finite by the positive radial lower slope above. A ball of radius $cN^{-1/4}$ around a centering transformation stays in the band by the uniform derivative bound. Thus $q_N\le N^{O(1)}$ and $\int_G q_N(g_*\sigma)dg=1$. Near a centered law of finite entropy the denominator is uniformly bounded above. Otherwise divergent transformations would send laws approaching it into the shrinking band. Pass to limiting compact factors and unit Cartan direction. Outside a small neighborhood of the kernel of the top weight projection the orbit log norms grow at uniformly positive slope. The excluded mass can be made arbitrarily small by absolute continuity, and its slopes are bounded below. The final radial derivative dominates this positive secant slope, contradicting the band constraint.

The measures $dP_k=q_N(\sigma)e^{Nt_kH_k}d\nu^N$ have speed-$N$ empirical cost $F$ on $M=0$, infinite elsewhere. The strict margin gives a higher moment $e^{O(N)}$ on the band. Cut off high energies, use the joint rate at zero tilt and remove the cutoff. For the lower bound sample iid from the prescribed centered finite-entropy law. The band has probability tending to one by variance, the denominator is bounded above, and energy recovery and the likelihood law apply.

The unique centered minimizer $\mu_*$ is KE. Start with a KE law invariant under the chosen maximal compact group, by conjugacy. The orbit weight has second derivative the integral of a squared generating field, strictly positive along nonzero imaginary directions for a full-support law. Properness as above gives a unique minimizing coset in the symmetric space characterized by zero moment. This coset is compact-group fixed, so its positive representative commutes with that group and the translated law is still invariant. All centered translates thus coincide. The orbit theorem gives the assertion. In particular $\|P_k\|=e^{-N\min F+o(N)}$.

**Cone formula.** For nonnegative empirical tests $f$ the original integral is exactly

$$
\int_G |\chi_k(g)|^{2t_k/k}\int f(g_*\sigma)e^{-a_k\sigma w_g}\,dP_k\,dg .
$$

This is the orbit identity followed by change of variables and Haar inversion. Write $g=u\exp(x)v$ with compact factors and subdivide the positive chamber into finitely many full-dimensional rational simplicial cones $C$ where $h$ is linear. Use integral generators $v_j$ and coordinates $x=\sum_j y_jv_j$ with $y_j\ge0$. Set

$$
d_{kj}=2(a_k h(v_j)-t_k w_k(v_j)/k-r(v_j))>0,\qquad
B_{kC}=\sum_j\log^+(1/d_{kj}),\qquad B_k=\max_C B_{kC}.
$$

Positivity is exactly integrability. Testing a semisimple direction or opposite central directions shows $t_k<1$. After extracting $\exp(-\sum d_{kj}y_j)$, the Haar factor left over is a constant times $J(x)=\prod_{\alpha>0}(1-e^{-2\alpha(x)})^2$, bounded and bounded below after an arbitrarily small fixed shift into the cone interior. The remaining empirical factor is $e^{a_k\sigma f_T}$.

At speed $s_k=N$, or $s_k=a_k\to\infty$, choose any subsequence on which the following parameters converge on each cone, allowing positive infinity for the last two:

$$
l_j=\lim d_{kj}/s_k,\quad b_j=\lim s_k^{-1}\log^+(1/d_{kj}),\quad
b_C=\lim (B_k-B_{kC})/s_k .
$$

The $l_j$ are bounded. At the first speed they vanish by the character estimate. At the second speed test opposite central directions in the integrability inequalities and use that the character vanishes on the derived group. Thus $\log^+d_{kj}=o(s_k)$ at both speeds. Compactify each coordinate to $[0,\infty]$ and keep both compact factors. At a parameter $z=(C,u,y,v)$ define

$$
I(z)=b_C+\sum_{y_j<\infty}(l_j y_j+b_j)
          +\sum_{y_j=\infty}\begin{cases}0&l_j=0,\\+\infty&l_j>0.\end{cases}
$$

The measures of density $e^{-B_k}J(x)\exp(-\sum d_{kj}y_j)$ against product Lebesgue and compact Haar measure have this LDP. On a bounded interval of positive length the log integral divided by $s_k$ tends to minus $l_j$ times its left endpoint. On $(R,\infty)$ the integral is $e^{-d_{kj}R}/d_{kj}$. Subtract the corresponding term of $B_{kC}$ and then let $R\to\infty$. The small interior shift for lower bounds costs at most a constant times its length on the rate scale. Rectangles, compactness and finite unions prove the assertion, including the constants from coordinate changes.

Use the defining representation on $W$. The normalized matrix $T=g/e^{p h(x)}$ extends continuously over each compactified cone and is never the zero matrix. Each weight ratio is a product of exponentials with nonpositive coordinate exponents and one common maximal weight survives. Let $T_*\rho$ denote its projective pushforward, defined for finite-entropy $\rho$ since its kernel section is null. If parameters and empirical laws converge to $z,\rho$ with finite entropy then outputs converge to $T_*\rho$ by uniformity off small kernel neighborhoods. The image is supported on $X$.

**First speed.** Multiply the original measures by $e^{-B_k}$. Their speed-$N$ cost at $\tau$ is

$$
\inf\{I(z)+F(\rho): M(\rho)=0,\ D_\nu(\rho)<\infty,\ T_*\rho=\tau\}.
$$

Indeed the remaining tilt $e^{a_k\sigma f_T}$ is at least one. Under $P_k$ the integrals of $e^{cN\sigma f_T}$ are at most $e^{O(N)}$ for fixed small $c>0$ by the band margin, Hölder and the uniform one-body exponential moment. Hence cutting $\sigma f_T$ at a large fixed bound loses only arbitrarily small exponential tails and there the tilt is $e^{o(N)}$. Take the product of the two established LDPs and contract. At every finite-cost point all convergent sequences of admissible parameters and tuples have the specified output limit. Thus a small neighborhood suffices for open lower bounds, and the closure of the inverse image of a closed set contains no additional finite-cost points. Compactness gives the upper bound and goodness.

Under the subexponential gap condition $B_k=o(N)$ since $d_{kj}\ge cN(\gamma_k-t_k)$. The cost then equals $\overline F$. Indeed for each centered $\rho$ every limiting projective pushforward is a limit of $g_*\rho$ with the same $F$ by invariance. This gives one comparison, and every finite-entropy law admits a centering by the same properness argument. Lower semicontinuity gives the reverse comparison after relaxation. In general the log mass is $B_k-N\min F+o(N)$, since $I$ has minimum zero. The subsequence argument proves the mass formula without any convergent-parameter assumption.

**Second speed.** Normalize $P_k$ to a probability. It concentrates at $\mu_*$ with exponential speed $N$. Uniformly for normalized $T$,

$$
a_k^{-1}\log\mathbb E\exp(a_k\sigma f_T)=\mu_* f_T+o(1).
$$

Indeed the probability tilted by this exponential still concentrates at $\mu_*$ uniformly by the preceding tail estimate. Under both laws $H_k$ tends in mean to $E(\mu_*)$ by the joint upper bound and the band margin. Its negative part is uniformly bounded by the polynomial evaluation bound. Both relative entropies per particle against $\nu^N$ therefore have upper limit at most $E(\mu_*)+\min F=D_\nu(\mu_*)$, using $q_N\le N^{O(1)}$ and $a_k=o(N)$. By symmetry and entropy superadditivity their first marginals converge weakly and in entropy to $\mu_*$.

For any sequence $T\to T_0$, bounded truncations of $f_T$ converge uniformly. To see that the marginal expectations of the tails vanish in the iterated limit, apply entropy duality to a continuous test $b$ plus $\epsilon(f_T-L)_+$ for small fixed $\epsilon$. The uniform higher exponential moment removes the tail inside the reference exponential integral as $L\to\infty$. Taking the supremum over $b$ exhausts the limiting entropy. Jensen under the two laws now gives the displayed estimate. The same tail argument makes $\mu_* f_T$ continuous. The tilted output is exponentially concentrated at $T_*\mu_*$ uniformly at speed $N$ by the kernel argument and compactness.

Thus the normalized second rate is the infimum of $I(z)-\mu_* f_T$ over $T_*\mu_*=\tau$, minus its unrestricted minimum. A change of reference weight by a continuous potential $\psi$ multiplies the original density by $e^{-a_k\sigma\psi}$ up to a constant, so adds $\tau\psi$ before subtracting the minimum. In the negligible-character case all $l_j=2h(v_j)>0$, so only finite coordinates enter and $I-\mu_* f_T=\mu_* w_g=D_\nu(g_*\mu_*)-D_\nu(\mu_*)$. This gives the entropy formula.

**Notes** The sign uses $(g^{-1})^*$ on sections. The first speed needs no convergence of character ratios. At the second speed retain the limiting parameters unless their contribution is negligible. Compactified pushforward need only be continuous at finite-cost pairs. A non-KE degeneration has no such fixed centered orbit argument. The section action is inverse pullback. No family uniformity theorem is required.

**References**

- [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, arXiv:1111.7158v3](https://arxiv.org/abs/1111.7158v3) — Theorem 2.17, Definition 4.2(ii) and Theorems 4.8, 5.1 and 5.2. These identify minimizers of entropy minus energy, describe their orbit and supply reductivity.
- [Comparison] [Andreasson–Berman–Svensson, Proposition 2.8, p. 16](https://arxiv.org/abs/2511.16173v4) — For $\operatorname{Gr}(1,2)=\mathbb P^1$ the threshold reduces to the value $1-1/N$ found there.
