# Proof `R-R75KOBX6`

<!-- navigation -->
[Statement](../README.md) `R-R75KOBX6` · [Q-GLT3NNCV](../../../public-questions/du-bois-unions-of-centres.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-MY18RSDC](../../analytic-discrepancy-and-realization/proofs/main.md) — Corrected klt approximations and local lc realization for finite unions of exact sequence centers.
<!-- /inputs -->

**Argument** **Finite unions.** Work on a small Stein representative. Exact-center sequences restrict to each irreducible local branch. Indeed, on a model displaying a chosen prime the map to its center is proper. Some local prime above each branch dominates that branch, and the generic Lelong number and discrepancy are unchanged there. Dominance follows from properness and the irreducibility of the branch. To see why the generic Lelong number is unchanged, note that the exceptional sets for the generic Lelong value form a countable union of proper analytic subsets of the original prime and cannot contain an open patch of it. Apply the finite-union realization under Inputs to obtain an lc rational boundary $\Delta$ with non-klt set precisely the reduced union $W$.

**A splitting over the analytic local ring.** Let $S$ be the spectrum of that ring. The scheme is excellent, separated, of finite dimension and characteristic zero, with a dualizing complex by its presentation in a smooth local ambient ring. The divisors, their rational Cartier relations and a projective log resolution are interpreted over $S$ by the projective comparison in Lyu–Murayama, Theorems 24.3–24.4, as in the proof under Inputs. In particular the discrepancy coefficients agree. Resolve also the ideal of $W$, and write $f:Y\to S$, $T=(f^{-1}W)_{\mathrm{red}}$. Use compatible canonical divisors and put

$$
H=f^*(K_S+\Delta),\qquad N=K_Y-\lfloor H\rfloor .
$$

The only possible negative coefficients of $N$ are $-1$ along zero-discrepancy divisors, all contained in $T$. Thus $N\ge-T$. The fractional part $\{H\}$ is supported on the normal crossing divisor of the resolution since $K_Y$ is integral. Apply Murayama's Theorem A(a)(i) to $N=K_Y-H+\{H\}$. The pullback $-H$ is relatively nef and big, the latter since the generic fiber is a point. Hence $Rf_*\mathcal O_Y(N)=\mathcal I_W$ in degree zero. Indeed a section is regular on $S$ by normality and the codimension-one test on strict transforms, and must vanish on precisely the images prescribed by the zero-discrepancy components.

Write $\underline\Omega^0_{S,W}$ for the fiber of the map of degree-zero Du Bois complexes of $S$ and $W$ in the $h$ topology. By functoriality there is a composite

$$
\mathcal I_W\longrightarrow\underline\Omega^0_{S,W}
 \longrightarrow Rf_*\mathcal O_Y(-T)
 \longrightarrow Rf_*\mathcal O_Y(N)=\mathcal I_W .
$$

Here the resolved pair upstairs has degree-zero complex $\mathcal O_Y(-T)$. Indeed $Y$ is regular and the reduced crossing divisor $T$ has its structure sheaf as degree-zero complex. Use the resolution by its regular components and their intersections, whose alternating complex is exact above degree zero by the coordinate description of a crossing. This computes the complex by Godfrey–Murayama, Proposition 2.5, or by successive descent for the squares separating one component from the rest. The last arrow uses $N\ge -T$. The composite is the identity on a dense open, hence the identity as an endomorphism of the torsion-free sheaf $\mathcal I_W$. By Godfrey–Murayama, Theorem 3.8, the first arrow is a quasi-isomorphism.

The same argument for $(S,0)$ and $W=\varnothing$ works because $S$ is klt. Comparing the ideal sequence with the pair triangle now shows that $W$ is Du Bois. This use of the pair criterion is entirely in the $h$ topology. For the resulting **absolute** assertion Godfrey–Murayama, Proposition 2.5(ii), identifies it with the degree-zero hyperresolution criterion for the quasi-excellent local scheme. This is exactly Murayama's local criterion in Definition 7.3.1 for the analytic germ. Equivalently use his Theorem 7.2.1(ii) and descent for resolution squares on both sides. Resolve the reduced closed set, its non-isomorphism locus and the reduced inverse image of that locus recursively in decreasing dimensions. All nodes are projective over the original germ and regular terminal nodes contribute their structure sheaves. Theorem 24.3 of Lyu–Murayama compares the finite derived diagrams and their natural maps.

**Analytic unions.** There are at most countably many possible center branches on a sufficiently small representative. For any one of them a selected prime has absolute defect below $1/2$. On some level $j$ of the klt approximations in the input its defect is therefore below one. On a resolution of that ideal with all discrepancy divisors marked, its center upstairs must be a crossing stratum closure. In fact if its codimension is $c$ and $s$ components pass through its generic point, mark $c-s$ more parameters cutting out the center there. The reduced crossing inequality gives a contribution at least $c-s$ to the defect in addition to the nonnegative weighted component defects. Thus $c=s$. The strata on the countably many resolutions have at most countably many irreducible components, and their images are closed analytic by properness.

Now suppose that the union is itself closed analytic. Apply Baire's theorem on a smooth patch of each local irreducible component away from the others. One of the center branches contained in the union contains a relatively open set there and hence equals that component. Locally only finitely many components need be taken. The finite-union conclusion applies.

**Closedness alone.** In the bidisc set $a_0=0,a_j=2^{-j}$ for $j>0$ and take $\varphi=\log|x|+\sum_{j\ge0}\max\{2^{-j-1}\log|x|,\log(|y-a_j|/2)\}$. The decreasing limit is bounded below by $2\log|x|$. For each multiplier less than one, estimate a finite head by the distinct horizontal logarithms and the tail by its small total vertical coefficient. Choose the cutoff so the multiplier times one plus the tail coefficient is below one. At each point at most one horizontal factor in the head vanishes, and its exponent is subcritical. This proves lc. Weights $(2^{j+1},1)$ at $(0,a_j)$ attain discrepancy already from the first term and the indexed summand. The closed countable union has an interior accumulation point and cannot be analytic, since its restriction to the vertical axis would then contain a neighborhood of that point.

**Notes** The finite realization depends only on approximation and the gap step in the input. The splitting avoids any finite-type hypothesis on the pair by staying in the h topology until the absolute conclusion. The example rules out automatic analyticity even for a closed union.

**References**

- [Question + Comparison] [Kim–Kollár, Definition 1.4 and Remarks 1.6–1.7, pp. 5–6](https://arxiv.org/abs/2312.16140v3) — Remark 1.7 gives the question. The surrounding discussion specifies the smooth centre convention and the scope of both expectations.
- [Godfrey–Murayama, Proposition 2.5 and Theorem 3.8, pp. 6, 12](https://arxiv.org/abs/2208.14429v5) — Splitting on quasi-excellent local schemes. Theorem 3.8 applies to h pairs; Proposition 2.5(ii) is needed only for the absolute conclusion.
- [Murayama, Theorem A(a)(i), p. 2](https://arxiv.org/abs/2101.10397v5) — Local vanishing. The resolution is regular over a local base with a dualizing complex.
- [Lyu–Murayama, Theorems 24.3–24.4, pp. 98–99](https://arxiv.org/abs/2209.08732v4) — Comparison over an analytic germ.
- [Murayama, Theorems 6.4.1 and 7.2.1(ii), Definition 7.3.1, arXiv:2406.10800v1, pp. 34, 39–43](https://arxiv.org/abs/2406.10800v1) — Descent for resolution squares and the local Du Bois criterion on analytic germs.
