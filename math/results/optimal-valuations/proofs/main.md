# Proof `R-N7AEA5S7`

<!-- navigation -->
[Statement](../README.md) `R-N7AEA5S7` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-L2D9NJNE](../../affine-slice-flag-types/proofs/main.md) — The affine frame argument, Gauss transport, cocharacter description and incidence proof, applied to the single total marking after the moduli check here. The proportional slice remains available for zero original boundary.
- [R-OHBCVKSQ](../../marked-label-localization/proofs/main.md) — A uniform strict mean-order margin for divisorial centres missing the closed flag incidence on the semistable family.
<!-- /inputs -->

**Argument** **A single semistable marking.** By Liu–Xu–Zhuang, $d$ is positive rational and is attained by a prime divisor. If $d<1$ take $n+1$ general members $D_i\in|mM|$ in sufficiently divisible degree with empty intersection, $n=\dim X$. Put $B_i=(1-d)D_i/m$ and let $B$ be their mean. Each $(X,\Delta+B_i)$ is K-semistable by their Theorem 5.4. Since the log polarizations are all rationally equivalent to $dM$, the valuative inequalities $A(v)-v(B_i)\ge dS_M(v)$ average to semistability for $\Theta=\Delta+B$. Equality in the mean requires equality in every summand. One member misses the generic centre. Conversely original equality forces $v(B_i)=0$ for every $i$. Thus

$$
A_{X,\Theta}(v)=dS_M(v)\quad\Longleftrightarrow\quad A(v)=dS_M(v),
 \qquad v(B)=0\ \text{in either case}.
$$

At $d=1$ put $B=0$.

Use the K-moduli stack for the **total** boundary $\Theta$, with fixed dimension, volume and denominator. Xu's Theorems 7.36 and 8.14 give a finite-type stack with affine diagonal and separated good moduli space. Indeed the presentation on each Hilbert component is a quotient of a separated scheme by an affine group. Xu's Theorems 8.5–8.6 give a Cartesian chart at the closed object with its reductive stabilizer. After passage to the reduced geometric fibre this yields the affine slice of the input on flag types. Write $G$ for the connected stabilizer, $u$ for the point of our pair and $P=-p(K+\Theta)$ for a common relatively very ample log lift, with $q=pd$ integral and $P|_X\sim qM$ after increasing $p$. The dual section representation is $W$. The slice argument for admissibility, weights and closed incidence applies to this single marking. By Theorem 1.1 of Blum–Liu–Zhou, an optimal divisor at threshold one gives a special degeneration with semistable limit. The closure of the single integral marking along the smooth parameter curve is a relative Mumford divisor, K-flat by Xu's Lemma 7.16. The klt family and rational Cartier relative log canonical class give the required divisorial base change in Definition 7.19, by the index-cover argument below. The good-moduli image is constant by separatedness. Conversely, a nonzero cocharacter with a limit on $u$ gives a special degeneration with zero Futaki invariant, by semistability of the limiting pair for both signs of the product action. Proposition 2.5 of Blum–Liu–Zhou gives equality. The equivariant frame and incidence arguments use only the log lift and the affine presentation. In particular the induced valuation $w$ has $a=A(w)=A_{X,\Theta}(w)>0$ and $pa$ is the maximal weight on $W$. The argument applies on every fibre for the total marking, with its own log discrepancy.

**All Cartier degrees.** For $m$ divisible by $q$, transport in the log lattice of degree $mP/q$ has order $w(s)-ma/d$ on a nonzero section $s$ of $mM$. We also need a finite list of directions extremizing $S_k^M(w)/a$ simultaneously for *all* large admissible $k$. For $\Delta=0$ one may use the proportional slice of the flag input directly. Its original determinant character has pairing $kN_k(S_k^M(w)-a)$, $N_k=h^0(kM)$. In general there is no need for the two markings $\Delta,B$ to be distinguished on the moduli stack.

Fix a maximal torus and conjugate the input point to $hu$ for $h\in G$. Stratify $G$ into finitely many smooth connected locally closed strata $S$ according to the support of $hu$ in the affine weight spaces, refining by smooth stratification as necessary. On each stratum admissibility is a fixed rational polyhedral cone of nonnegative weights on this support. Subdivide by comparisons of the weights on $W$, so $a$ is linear and each cone pointed by strict positivity on nonzero rational directions. Triangulate into finitely many simplicial cones. For a cone with independent integral ray generators $\lambda_1,\ldots,\lambda_l$, the map

$$
(h,t)\longmapsto \lambda_1(t_1)\cdots\lambda_l(t_l)hu
$$

extends on $S\times\mathbb A^l$ by the support inequalities. Pull back the universal slice family. On $S\times(\mathbb C^*)^l$ it is the product of the original pair by the indicated action. Close the two horizontal boundaries separately as Weil divisors $\overline\Delta,\overline B$. Their sum is the given relative boundary, as none has a vertical component. The total effective marking contains no fibre, so neither effective summand contains one. Only the total marking is used for semistability on the central fibre. We do not specialize individual discrepancy equalities for the original boundary. Write $\mathcal M=-(K_{\mathrm{rel}}+\overline\Delta)$. Over the open torus $P\sim q\mathcal M$. This relation extends over the entire chart because after subtracting a principal divisor the difference is supported over coordinate hyperplanes. By flatness and geometrically integral reduced fibres each such vertical prime is exactly the principal pullback of that hyperplane. Thus $\mathcal M$ is rational Cartier and relatively ample, and $k\mathcal M$ is integral Weil for every $k$ under consideration.

Here and for a parameter curve the total pair is klt. Indeed cut the smooth base by coordinate flags. Each pullback is flat with normal fibres and hence normal. The different is ordinary restriction by relative smoothness at codimension-one points of each fibre. Inversion of adjunction lifts klt after deleting the cutting divisor. Deletion rules out any surviving lc centre contained in the cut. To rule out a centre meeting the cut but not contained in it, add a small local effective Cartier divisor through that centre but missing the generic point of the cut, and apply adjunction again.

The reflexive sheaf of an integral rational Cartier Weil divisor is Cohen–Macaulay. Locally it is a summand of the finite direct image from its index cover, which is quasi-étale and klt with the pulled boundary by the discrepancy formula, hence Cohen–Macaulay by rationality of klt singularities. Base parameters form a regular sequence by flatness of the space and full support of the sheaf. Thus the sheaf is flat over the smooth base and its restrictions are Cohen–Macaulay, agreeing with the divisorial restrictions in codimension one. In particular they are reflexive. Relative Serre vanishing in the finitely many residues modulo $q$ and base change now give section bundles for all sufficiently large $k$ on each whole chart.

The chart torus $(\mathbb C^*)^l$ acts by translation on the coordinates and the corresponding cocharacters on the family, preserving the closures and the natural lift of $k\mathcal M$. Its weight multiplicities on the section bundle over $S\times\{0\}$ are constant because $S$ is connected. For fixed $h$, lift a weight basis there to homogeneous sections over $\mathbb A^l$ by affineness and reductivity. This is a frame since any nonempty invariant closed failure set would contain zero. Along $t_i=t^{b_i}$, $b_i\ge0$ integral and not all zero, the determinant weight is therefore one fixed linear form in $b$, even on faces. The central order in this lift is $w(s)-kA(w)$ by the Gauss frame calculation of the slice input, now with $\overline\Delta$ only. Indeed the relative log canonical comparison is made at the generic point of the integral central fibre where there is no marking. A reflexive degree is computed by taking a Cartier power and dividing back. In more detail the relative reflexive sheaf restricts to the analogous reflexive sheaf on the monomial parameter curve. Indeed after pulling back, flatness with reflexive fibres implies depth at least two across the complement of the relative smooth locus. On the relative smooth locus the separate integral marking restricts by its local equation, with no fibre contained in the support. On the curve it is thus the closure of the punctured marking. This also explains why no normalization of a choice of isomorphism $P\sim q\mathcal M$ enters the discrepancy shift. The lifted frame gives an adapted basis since every nonzero combination of equal weight survives on the central fibre. Hence the linear form is exactly $kN_k(S_k^M(w)-a)$. No comparison of individual components in a split moduli problem is involved.

It follows that $S_k^M(w)/a$ has both extrema on the finite set of rays, taking one conjugating element per stratum. Each ray represents an original optimal divisor up to scale. In particular these ratios converge uniformly to $1/d$ by divisorial convergence on that fixed finite set.

**Choosing an arc.** First take a rational multiple $v$ of a divisorial valuation. Extend it by Gauss with parameter of order one, allowing Puiseux base change and measuring all orders in the original parameter. For a group arc $g$ with $gu$ extending, let $pC$ be the minimum order of the transformed evaluation vector in $W$, normalized initially to minimum order zero. After adding the reduced special fibre to the boundary $\Theta$ of the family, the discrepancy of the transported valuation is

$$
A'=A(v)-v(B)-C\ge0.
$$

Indeed the product Gauss discrepancy with fibre added is $A(v)-v(B)$ by a monomial calculation on a resolution. The tautological vector on the log canonical line acquires factor of order $pC$, hence the transported log volume frame has order $-C$. Comparing along the valuation on a common model gives the formula, with the logarithmic base differential unchanged up to a unit. Nonnegativity follows by inversion of adjunction.

In a basis adapted to $v$ with orders $\nu_j$ and dual vectors $e_j$, Gauss independence gives $pC=\min_j(\nu_j+\operatorname{ord}(ge_j))$. Every such value is bounded above by the value on a constant conjugate of a real cocharacter. Indeed on a positive real sequence use compact polar factors and a radial factor $t^{\lambda_t}$. The $\lambda_t$ are bounded by the pole orders of a faithful matrix representation and its inverse. Extract limits $\lambda,h$ for the directions and right compact factors. For each nonzero weight projection of $he_j$ its norm before radial scaling stays bounded below, so $\operatorname{ord}(ge_j)$ is at most that weight on $\lambda$. The same test on $hu$ forces nonnegative weights on its support. Conversely every rational direction with these inequalities gives an arc by constant conjugation. Maximizing the minimum of the affine weights $\nu_j+\alpha(\lambda)$ for each of finitely many support patterns of $hu,he_j$ is a rational linear program. It is bounded on rational points by the discrepancy inequality, hence attains a rational optimum. Allow the zero direction with $a=w=0$.

At this maximum the transported centre lies in no admissible highest weight face on the limiting fibre. Otherwise compose on the left with a sufficiently small positive rational power of the face cocharacter. The constant term of the base still extends, as do higher terms by their positive orders. After removing common order the vector lies initially in the strictly positive top weight space. All other components have strictly higher order, so the composition improves the maximum.

**Comparing lattices.** Mark a tuple spanning the transported centre in projective space, padding it to $\dim W$ by repetitions. It avoids the closed incidence of highest weight faces. For $m$ large divisible by $q$ the single-valuation localization estimate on the central fibre gives the relative bound $(1-\eta)A'$ for $d/m$ times the mean order of any integral basis of the log lattice. Indeed the normalized basis divisor on the fibre has threshold at least $1/(1-\eta)$ at the generic centre by testing all divisorial centres containing it. Apply inversion of adjunction. For a single integral section nonzero centrally the same bound with $n+1$ follows from $T_P\le(n+1)S_P$. For zero relative discrepancy the same statements mean that the transported valuation lies over the generic point of the central fibre. Dividing the transport of $s$ by its common parameter power gives

$$
0\le d(v(s)-w(s))/m+a-C\le(n+1)A'.
$$

Generatedness allows first $v(s)=0$, then $w(s)=0$. Thus $0\le a-C\le(n+1)A'$ and $dD_M(v,w)\le(n+1)E$ with $D_M=\sup_{m,s\ne0}|v(s)-w(s)|/m$, $E=A(v)-C=A'+v(B)$. Powers remove restrictions on $m$.

In the transported $v$-adapted basis $(f_i)$, the order of a linear combination with coefficients $b_i$ equals $\min_i(\operatorname{ord} b_i+v(f_i))-mC/d$. An integral lattice basis can attain the determinant bound for the sum of these minima. Scale rows by the powers $v(f_i)$ after ramification and use elementary integral column operations to cancel the row of a least-order pivot in all other columns, then iterate. The transition determinant to an integral basis has order $-mN_m(S_m^M(w)-a/d)$ by the weight formula. Hence

$$
0\le d(S_m^M(v)-S_m^M(w))+a-C\le(1-\eta)A'.
$$

Subtracting gives $A(v)-a-d(S_m^M(v)-S_m^M(w))\ge\eta E$. In the limit $\eta E\le A(v)-dS_M(v)\le E$.

**Perturbation.** Set $\rho=\|[L-M]\|$. Choose multiples $m,b$ of $q$ just outside $k\pm H(k\rho+1)$ for fixed sufficiently large $H$. Both difference bundles remain ample after subtracting $n$ times a fixed very ample divisor, by openness of the ample cone. Kawamata–Viehweg vanishing on $(X,\Delta)$ and regularity give generatedness, since $-(K_X+\Delta)$ is ample. Multiplication by sections missing both generic centres embeds the three spaces in succession preserving both orders. The quotient dimension is $O((\rho+1/k)k^n)$ by Riemann–Roch. On the middle space the filtrations differ by shifts at most $bD_M$, hence so do their quotient filtrations. Additivity of sums of weights, including the changes of normalization, gives

$$
|(S_k^L-S_m^M)(v)-(S_k^L-S_m^M)(w)|\le C_1(\rho+1/k)D_M.
$$

Completing a large divisible multiple of $D$ to a multiple of $M$ by the same argument gives $|v(D)-w(D)|\le C_1\|[D]\|D_M$. These estimates also apply comparing $w$ with zero, where $D_M(w,0)\le(n+1)a/d$. Thus the infimum $t$ of $(A(w)-w(D))/S_k^L(w)$ on the admissible nonzero rational directions tends uniformly to $d$ as the perturbations and $1/k$ tend to zero. Subtract the nonnegative perturbed slack at $w$. The resulting error is bounded by $[C_1\|[D]\|+C_1t(\rho+1/k)+|t-d|]D_M$ and can be absorbed by $\eta E/2$. In detail the remaining slack is at least $\eta E/2\ge(\eta/2)[A(v)-dS_M(v)]$. The per-valuation estimate $v(D)\le C_1\|[D]\|D_M(v,0)$ also guarantees klt for sufficiently small boundary by the bound on $T_M$. This proves the claim with $c=\eta/2$ and identifies the restricted infimum with the unrestricted one. The same calculation passes to limiting means.

For real valuations use monomial retractions on models resolving $D,\Delta$ and the divisors of chosen adapted bases, also approximating discrepancy by its defining supremum. Approximate the weights rationally from below. Orders are bounded above by the original orders by the retraction inequality and approach them on the chosen finite sets. Thus fixed means converge. For limiting means use the same upper bound and a large fixed adapted basis for the lower bound by uniform upper approximation of finite means. This proves the inequality for all valuations.

At $L=M$ and $D=0$, the unrestricted infimum equals the infimum over admissible rational directions. Since $S_k^M(w)/A(w)$ attains its maximum on the same finite set of rays for every sufficiently large admissible $k$, the prime divisors representing these rays form the required set $\mathcal E$.

**Notes** The auxiliary divisor is used only for semistability. The two horizontal parts are separated on smooth parameter charts, where the relative log canonical classes can be compared by principal vertical divisors. This avoids assuming that a split marking extends canonically on a singular slice. The finite list supplies computing divisors without classifying all minimizers. No assertion is made for original irrational boundaries or thresholds above one.

**References**

- [Liu–Xu–Zhuang, Definition 2.5 and Theorems 2.9, 5.1 and 5.4, pp. 7–8, 34–35](https://arxiv.org/abs/2102.09405v3) — Discrepancies by retraction, the valuative criterion, divisorial attainment and stabilization by general members for rational log Fano pairs.
- [C. Xu, K-stability of Fano varieties, Chapters 7–8, Lemma 7.16, Definitions 7.19 and 7.22–7.23, Theorems 7.36, 8.5–8.6 and 8.14, pp. 265–266, 273–276, 290–291, 295](https://web.math.princeton.edu/~chenyang/Kstabilitybook.pdf) — The single marking is the total rational boundary with one fixed denominator. The global quotient presentation gives affine diagonal, and the Cartesian stabilizer chart restricts to its whole geometric good-moduli fibre.
- [Blum–Liu–Zhou, Theorem 1.1 including its last assertion, Proposition 2.5, pp. 2, 8–9](https://arxiv.org/abs/1907.05399v3) — Special degenerations for divisorial equality at threshold one, semistability of their limits and the integral central fibre valuation formula.
- [Kawakita, main theorem](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along a reduced divisor with effective boundary.
- [Blum–Jonsson, Lemma 2.6 and Corollary 2.10](https://arxiv.org/abs/1706.04548v2) — The maximal vanishing bound and the uniform upper approximation of finite means for linearly bounded filtrations of a fixed ample Cartier system.
- [Jonsson–Mustaţă, Lemma 4.7 and Corollary 4.8](https://arxiv.org/abs/1011.3699v3) — Retractions decrease orders with equality on ideals resolved on the model.
