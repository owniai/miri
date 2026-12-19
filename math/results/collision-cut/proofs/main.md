# Proof `R-0SCJZX8G`

<!-- navigation -->
[Statement](../README.md) `R-0SCJZX8G` · [Q-WV3A65T4](../../../public-questions/cone-wall-crossing.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

**Scope** Real disk gluing is local to a simple wall; the Hamiltonian models extend throughout the collision chamber. For complex lengths we distinguish a positive projective extension with unrestricted real parts in the sub-turn strip from a holomorphic complex cone branch on small sectors. Neither identifies off-axis data with a real hyperbolic metric.

<!-- inputs -->
**Inputs**

- [R-VE5JGQZ4](../../orientation-and-resonance/proofs/main.md) — For real sub-turn data use the convergent inverse pairing with first-slot linearity in the complex continuation.
- [R-VHGAOMWN](../../flat-area-comparison/proofs/main.md) — Apply the real relative holonomy and half-square identification in (15) before varying the peripheral classes.
<!-- /inputs -->

**Argument** Write $Y$ for the compactification on the collision side and $Z$ for the locus where the points of $S$ coincide. All stacks are over $\mathbb C$, with orbifold integration. We use the chamber decomposition by all subsets of size at least two. Every proper subset of $S$ has weight less than one and every strict superset has weight greater than one along the open wall. For subsets of size at least two these inequalities persist in both adjacent chambers since their signs can change only at another wall. In $C_-$ even the singleton subsums of $S$ stay strictly below one. Replacing $S$ by the single section $*$ of weight $\sum_S a_j$ identifies $Z$ with the quotient chamber space. Its normal bundle is

$$
 N=L_*^\vee\otimes(\mathbb C^S/\mathbb C\mathbf 1),
$$

where $L_*$ is the cotangent line at the merged point: the normal coordinates are relative displacements at a smooth point of the curve. Taking comparable rational weights sufficiently close on opposite sides (only the chamber matters), Hassett, Proposition 4.5, Remark 4.6 and Corollary 4.7 give the reduction $f:X\to Y$ from the other side as the blow-up along $Z$. In local coordinates the differences from one section give the normal coordinates. Their projective ratios parametrize the affine tail up to translation and dilation, and the common scale is the node smoothing parameter. For $p=1$ the blow-up is the identity and $E=f^{-1}Z$ is a divisor on the same space.

For a chamber $C$ put $w_C=2\pi^2\pi_*c_1(\omega_\pi(\sum a_i D_i))^2$, using the sections $D_i$ of the universal curve and extending the expression polynomially in the weights. We use the Weil–Petersson class and volume identification of Anagnostou–Mullane–Norbury, §2.7 (in particular the equality after (18) **in** the chamber), and the reduction in their Lemma 2.14:

$$
 V_C=\int e^{w_C},\qquad w_{C_+}=f^*w_{C_-}-T[E].
$$

On $Z$, the sections in $S$ simply add. Since no other mark meets $*$, adjunction gives

$$
 w_{C_-}|_Z=w_{C/S}(\theta_{S^c},\phi)=w_{C/S}(\theta_{S^c},0)-T\psi_*.
$$

### The compact cut

**A smooth symplectic representative.** At equality the stack is still $Y$: a total weight of one allows coincidence but excludes the tail supported just on $S$. We first establish ampleness for rational stable weights on any such weighted space, with coincidence allowed at equality. Hassett's stack is smooth and proper with projective coarse space. It is a quotient stack: the frame bundle of the direct image of a sufficiently divisible, relatively very ample power of the weighted log canonical bundle has trivial inertia, since the frames determine a projective embedding. The frame space is thus an algebraic space, sufficient for the quotient hypothesis of Kresch–Vistoli, Theorem 2.1. This gives a finite flat cover by a smooth scheme, projective since finite over the projective coarse space (the composite is proper and quasi-finite). On this cover the nodal family with the weighted divisor is a stable pair family: the divisor avoids nodes, coincident coefficients sum to at most one, and the relative log canonical divisor is rational Cartier and relatively ample. A fixed pair admits just finitely many assignments of its labelled points. Patakfalvi–Xu, Theorem 1.2, gives ampleness of the log self-intersection on each connected component of the cover.

Here rationality and ampleness refer to the class divided by $2\pi^2$. After clearing denominators it comes from a line bundle: the log square pushes forward to a rational divisor class on a smooth stack, and this computation commutes with flat pullback to the cover. A further power descends to the coarse space by Kresch–Vistoli, Lemma 3.2. The map from the cover to the coarse space is finite and surjective, so ampleness descends.

For real weights the normalized class is a positive combination of rational ample classes. Work on a fixed smooth stack of weighted stable curves, first passing to the finite flat projective cover above. Put $L(a)=\omega_\pi+\sum_i a_iD_i$ in additive notation. The divisor $D_i^*L(a)$ is nef for rational $a$ in the region. To see this, test on a smooth projective curve mapping to the cover. After finite base change label the persistent nodes and normalize along them, marking their branches with weight one. This operation extends across special fibres: a persistent node has local equation $xy=0$ along the whole test, and the two new sections in the normalization are disjoint from all other markings and nodes. They cannot disappear or meet a new node, by the local deformation chart for a stable curve, in which the nearby nodes are a subset of the central ones. Take the connected family containing the given section; after the finite labelling it is generically smooth, and adjunction gives precisely its weighted log dualizing class with the new marks. This class is relatively nef by stability, and the coincidence bounds hold. Apply Fedorchuk, Proposition 2.1, and restrict to the section. This argument only requires positive total log degree, even when it is at most two.

Choose a rational system $a'$ strictly smaller in every coordinate and so close that all heavy inequalities and total stability persist. The region keeps all light inequalities weak. Along this segment the stack and sections do not change, and
$$
 \pi_*L(a)^2=\pi_*L(a')^2+2\sum_i(a_i-a'_i)D_i^*L((a+a')/2).
$$
The section classes on the right are convex combinations of the nef classes for rational weights in the region, since the inequalities are rational linear and the midpoint has all comparison inequalities strict. Rational section classes descend as rational classes and are nef on the projective coarse space by finite surjectivity. The first term is rational ample by the cover argument. Adding a nonnegative linear combination of finitely many nef rational classes gives a positive combination of rational ample classes: write the sum as a convex combination of the ample term and that term plus sufficiently large integral multiples of the respective nef classes.

Pull back a projective Fubini–Study representative for each ample summand and take the indicated positive combination, including the factor $2\pi^2$. In an orbifold ball its kernel at the center is precisely the complement of the stabilizer-fixed directions: invariant linear forms separate the fixed directions. One can make this semipositive form positive by exact perturbations. Build one potential whose $dd^c$ is positive on unit vectors in the kernel. Over points of stabilizer order at least $k$ the set of these vectors is compact, since this order is upper semicontinuous. Descend in $k$. The remaining bad vectors at this step form a compact set over points of order exactly $k$. In centered linear charts covering their projections take invariant nonnegative cutoffs times the squared distance to the fixed subspace. At all points of order $k$ in such a chart (necessarily on this subspace) their Hessians are semipositive and positive on kernel vectors where the cutoff is one. No larger orders occur there. A finite sum covers the bad set without spoiling earlier steps. Now add a sufficiently small common multiple of $dd^c$ of the resulting potential to the original form; compactness of the entire unit tangent bundle gives positivity. Nearby classes have smoothly varying Kähler representatives $\Omega$ by adding small linear combinations of fixed real closed $(1,1)$ forms.

**The cut.** Give $N$ the product metric, and write $u=\pi\|z\|^2$ on its fibers. On its unit sphere bundle use the scalar circle with period one and connection $\eta$ of fiber integral one. With $H=c_1(\mathcal O(1))$ on $\mathbb P^{p-1}$, the basic curvature class on $\mathbb P N=Z\times\mathbb P^{p-1}$ is

$$
 [d\eta]=-c_1(\mathcal O_{\mathbb P N}(-1))=\psi_*+H.
$$

Use a unitary connection on $L_*^\vee$ and the Hopf connection on the sphere of directions. The normal model is $\Omega|_Z+d(u\eta)$, with pullbacks understood. Its vertical part is the standard symplectic form. Choose a complex normal identification matching the Hermitian normal metric by a positive bundle automorphism. For the tubular map with this derivative take the exponential into the $\Omega$-orthogonal complement of $TZ$. The model and pulled-back $\Omega$ then agree as bilinear forms along the zero section. On a smaller tube the linear interpolation is nondegenerate. Fiber contraction gives a primitive of the difference of order at least two in the normal variable; the resulting Moser field has the same order. Its flow up to time one on a still smaller tube identifies the two forms without changing the derivative at zero. All data can be chosen smoothly and invariantly, and by compactness of $Z$ the radii can be chosen uniformly as the parameters vary near the wall. Shrink the parameter neighborhood so that $T$ lies inside that tube.

Keep $u\ge T$ and collapse the scalar circles at $T$. In the new radial variable $s=u-T$ the form is

$$
 \Omega|_Z+T d\eta+d(s\eta).
$$

It extends symplectically over the zero section of the tautological line on $\mathbb P N$: the base part there is nondegenerate by the normal model at $u=T$ and the transverse part is the standard line form.

Here is the smooth identification with $X$. A reference tube that lifts to the complex blow-up is obtained by retaining one of the $S$ sections as $*$ and varying the others independently nearby. This describes a neighborhood since the underlying curve with that single combined mark remains stable there by openness. Take a smoothly varying local holomorphic coordinate along the curve with values in $T_*=L_*^\vee$ and derivative the identity at $*$ (average such normalized coordinates with a base partition of unity). The resulting tube lifts smoothly: dependence in the differences of sections is holomorphic with invertible linear part, so substitution of a common factor times projective coordinates allows cancellation of the common factor. An arbitrary smooth tubular map need not itself lift. Instead isotope the reference tube to the symplectic one on a smaller neighborhood: in reference coordinates conjugate the change of tube by normal dilation tending to zero to reach its normal derivative, and connect that positive automorphism to the identity. This isotopy extends to $Y$ by cutting off its time-dependent vector field; it fixes $Z$ pointwise. Thus the blow-ups constructed with the two tubes are identified using identical normal coordinates inside and the ambient isotopy outside. The corresponding blow-downs agree up to this ambient isotopy.

Compare the cut with the smooth blow-up in the symplectic tube by the radial reparametrization sending old normal capacity $r$ to $u=r+\chi(r)$, where $\chi=T$ near zero and $0$ near the outer boundary, with $1+\chi'>0$. The change from the pullback form is $d(\chi\eta)$ on the punctured tube, extending by $T d\eta$ near the divisor. Its integral on a transverse disk is $-T$, so the Thom isomorphism gives $-T[E]$, also in complex codimension one. The cut form therefore represents $w_{C_+}$.

**The two factors.** The reduced form at $u$ has class

$$
 w_{C/S}(\theta_{S^c},0)-(T-u)\psi_*+uH.
$$

The circle has period one, so integration of the top power in the tube is integration of the reduced volumes against $du$: only the term containing $du\wedge\eta$ contributes. This proves the stated density, including the factor $u^{p-1}/(p-1)!$ from projective directions. Finite stabilizers are counted on both sides by taking the same orbifold charts.

To identify this factor without the wall-crossing formula, put $v=\sqrt{2(T-u)}$. The minimal tail is the projective space of configurations of the $S$ points in an affine line up to translations and dilations, excluding the total collision. To describe this chamber first take the distinguished point at infinity of weight one and take the other weights with sum above one but every proper subsum below one. These inequalities allow all proper collisions among the finite points and no stable split. We then evaluate the resulting polynomial, not the hyperbolic volume outside its chamber. Its universal family is the completion of $\mathcal O(1)$ by an infinity section $D$; subtract one point to make it the origin, and the remaining positions are homogeneous linear coordinates. We have $D^2=-HD$, the finite sections have class $D+H$ and $K_{\rm rel}=-2D-H$. Writing $b=1-v/(2\pi)$ and $q=\sum_S a_i$, the relative log class is $(b+q-2)D+(q-1)H$. Thus the tail volume class is

$$
 2\pi^2\bigl((q-1)^2-(b-1)^2\bigr)H=uH.
$$

Finally $du=-v\,dv$ reverses the limits. This proves the identity on a nonempty open set and hence as a polynomial. The mixed integral argument in the complex cone calculation below also verifies the real volume input directly; the common integrable majorant there permits passage to exterior cusps. The exceptional divisor has zero volume, so the volume removed is exactly the difference in the claim.

### The model throughout the collision chamber

**Compact model.** Take any $a\in C_-$, allowing exterior cusps. On $Z$ let $W_0,W_T$ be Kähler representatives for the quotient with merged angle $\phi$ and zero, respectively. Increasing the merged weight to one preserves the quotient chamber because the merged section cannot meet another mark there. The affine interpolation $W_u=(1-u/T)W_0+(u/T)W_T$ is Kähler, in class $w_{C/S}(0)-(T-u)\psi_*$. Put $\omega_H$ in the Fubini–Study class $H$. On the unit sphere bundle of $N$ use a connection $\eta$ with curvature $(W_T-W_0)/T+\omega_H$; the adjustment from the product connection is the pullback of a primitive on $Z$, by the class identity. Then
$$
 W_u+u\omega_H+du\wedge\eta,\qquad 0<u<T,
$$
is closed and symplectic. It extends over $Z$ at zero as in the disk model. At $T$ collapse each circle and use $s=T-u$, reversing the connection. The form becomes $W_T+T\omega_H+d(s(-\eta))$, giving a smooth symplectic extension on the dual of the tautological line over $\mathbb P N$. The result is the bundle of lines in $\mathcal O\oplus N$: for a unit direction $e$ and $0<u<T$ use $[\sqrt{T-u}:\sqrt u\,e]$ in a local frame; the positive radial factors relating the charts to the disk coordinates extend smoothly and do not vanish at their respective zero sections. Thus throughout the chamber the jump is the volume of a compact Hamiltonian orbifold with fixed sets $Z$ and $\mathbb P N$, and the same reduced-volume formula. This compact model uses representatives on the base, not necessarily the actual Weil–Petersson form on the open stratum.

**Reduction over the open stratum.** Write $B\subset Z$ for the smooth distinct-point locus. Keep the same weights. For $0\le u<T$ let $\Omega_u$ on $B$ be the actual Weil–Petersson form at merged angle $v=\sqrt{2(T-u)}$. As its weight increases from $\sum_S a_i$ towards one it stays disjoint from every other section and stability persists. Thus the quotient chamber stays fixed, and by the log-square formula

$$
 [\Omega_u]=[\Omega_0]+u\psi_*.
$$

These forms vary smoothly for $u<T$, including when there are exterior cusps. Trivialize the family with holomorphic disks about its sections and take smooth background metrics fixed there. Relative to one solution, factor off the changing log powers with fixed cutoffs. The fixed-cusp argument in the inverse-pairing proof uses the bounded inverse of $-\Delta_0+2f$ on sources $F+fG$, $F\in L^p$, $G\in L^\infty$, $p>1$, with $f$ the initial area density. For a varying complex structure keep the marked disks fixed. The changes of background curvature and the changed Laplacian acting on the initial solution are smooth on the complement of smaller disks, with no new singular source. For the unknown bounded correction use also its $W^{2,p}$ norm on a fixed compact complement containing the support of the coefficient changes in its interior. The inverse maps into this norm too, by interior estimates with $f$ bounded off the points. Hence the changed Laplacian is a small bounded perturbation into $L^p$ and the same implicit equation gives joint smooth dependence, shrinking the positive angle interval locally for the exponent margin. This works for every $v>0$; no differentiability at $v=0$ is required. Smoothness of the form follows by the relative holonomy formula on the complement of the disks. The solution is the metric correction by the same finite-energy uniqueness argument. In particular all real metric statements on this face use the parabolic comparison, not a positive-power estimate at a cusp. Parabolic boundary values are nonidentity; the rank of the peripheral coboundary operator is constant there.

Use the same sphere bundle over $B$. There are period-one connections $\eta_u$ on it with

$$
 d_{\rm space}\eta_u=\partial_u\Omega_u+\omega_{\rm FS},\qquad [\omega_{\rm FS}]=H.
$$

Indeed adjust the connection of $L_*^\vee$ by a family of base one-forms, since the required change of curvature is exact. To choose primitives smoothly, take local Poincaré primitives on a good cover, then primitives of their differences on double overlaps. The resulting constant Čech two-cocycles are coboundaries (differentiate the class identity on each finite cycle). Split the boundary maps on the vector spaces of finite simplicial chains of the nerve and dualize: the value of the resulting cochain primitive on each simplex involves only finitely many evaluations, so depends smoothly on $u$. After subtracting those constants, glue by a partition of unity. One can use orbifold charts throughout by first passing to a manifold cover and averaging over the finite deck group: for $g=0$ there is no inertia, and otherwise use symplectic bases of homology modulo three. Indeed a finite-order integral matrix congruent to the identity modulo three is the identity (reduce to prime order and expand the power at the first nonzero $3$-adic digit). An automorphism acting trivially on homology fixes all holomorphic differentials, hence is trivial by the genus formula for the quotient if $g\ge2$; in genus one it is a translation fixing the merged mark.

On the punctured disk bundle use the form

$$
 \Omega_u+u\omega_{\rm FS}+du\wedge\eta_u.
$$

It is closed by the curvature equation. In a local unit frame the last two terms are the Euclidean symplectic form plus $du$ wedged with a smooth base one-form. In particular the form extends across zero. Its top power divided by the factorial is the product of the base and fiber densities, since the mixed term squares to zero and has odd vertical degree. The scalar generator contracts the form to $-du$, and restriction at fixed positive $u$ gives precisely the claimed product on reduction. Integrating the same density in $u$ proves the volume assertion, without differentiating at the cusp endpoint. The inner factor represents projective collision directions: for $0<v<\phi$ the putative sphere with angles $(v,\theta_S)$ violates Gauss–Bonnet.

There cannot in general be an actual region of this volume throughout the chamber. In genus zero with four angles in turns $(.95,.65,.01,.01)$ only the first pair can collide. The main polynomial is $2\pi^2(1-\sum_j(\theta_j/2\pi)^2)<0$ (each $\psi_j$ and $\kappa_1$ has degree one on $\overline{\mathcal M}_{0,4}$), so the jump exceeds the entire available volume in $C_-$.

### Inserting hyperbolic disks near the wall

We now work **in the actual moduli space**, not with the form just constructed. Only exterior marks can be cusps: the weights in $S$ are positive and sum to at most one. All estimates used to choose the wall neighborhood are local about a fixed point of the simple wall; no rationality is needed. Write $s=|S|$, $m=s-2$. For each $0<v<\phi$ we construct disks, called caps below, with $s$ labelled cone points, whose boundary has the same length and geodesic curvature as a circle about a cone of angle $v$. There are two uniformity issues. A round disk must be available even on degenerating exterior surfaces. Inside, two or more of the $s$ points can come arbitrarily close. We treat these separately.

#### 1. A uniform exterior collar

On the merged surface the total area is bounded below and the deficits at all other points are bounded below by a positive constant. For sufficiently small fixed $c>0$ and all small $v$, the round disk about the merged point embeds up to radius $R$ given by $v\cosh R=c$.

The other positive angles may exceed $\pi$. Finite-radius closed balls are compact and avoid cusp infinity. A distance ball of radius $r$ about this point has area $A(r)\le v(\cosh r-1)$ and front length $L(r)\le v\sinh r$, by polar coordinates until the cut time in each direction. Minimizers cannot pass through another cone since its angle is below $2\pi$. At regular radii Gauss–Bonnet and first variation give

$$
 L'(r)\le 2\pi\chi(B_r)+A(r)-\sum_{x_j\in B_r}(2\pi-\theta_j),
$$

including the central deficit $2\pi-v$. Indeed the front consists of circular arcs with concave corners of interior angle $\pi+b$; each contributes $-2\tan(b/2)\le-b$ to the derivative besides the arc curvature integral (intersect the two unit-speed fronts). To justify using this inequality, off the marks distance is locally the minimum of finitely many hyperbolic distance functions: the minimizing segments to a fixed endpoint are compact, avoid intermediate cones, and are isolated by the nonsingular polar map. The same inverse branches suffice nearby by compactness. Thus on compact bands avoiding the distances to marks one needs only finitely many charts, with exceptional radii from pair tangencies and triple equidistances. There is no positive singular variation of length, since $L(r)/\sinh r$ at regular radii is the measure of directions still minimizing, nonincreasing.

Through $R+1$ the ball is proper by the area bound for $c$ small. If the round disk stopped embedding by $R$, either it reached another mark, or the first regular contact gave a simple loop through the center geodesic except at the center (the two expanding fronts first touch with opposite normals). Thereafter a ball cannot be a disk containing just the center: that loop would bound a subdisk without interior cones, impossible by Gauss–Bonnet with one corner. Thus either $\chi\le0$ or there is an additional deficit. The displayed derivative is then bounded above by a fixed negative number through $R+1$, since $A(R+1)\le e c$. This contradicts $L(R)\le c$ and nonnegativity for $c$ small. This proves the collar assertion.

#### 2. Caps with a round seam

Fix the conformal normalization $\delta$ before shrinking the wall neighborhood. The disks are those on the small branch of (1)–(2); their seam length is allowed to vary. We reduce by the parametrizing circle of turns and retain finite stabilizers in the quotient. A coarse orbit need not have least period one (consider the involution of a once-marked elliptic exterior).

In the unit disk put $z_1=0$ (renumber $S$) and $\sum_{j>1}|z_j|^2=\delta^2$, with $0<\delta<1/8$ fixed. Modulo rotation these configurations give $\mathbb P^{m}$; use its distinct-point locus $P^\circ$ for gluing. Include all partial coincidences for uniform estimates. Put

$$
 w(z)=\prod_{j\in S}|z-z_j|^{-a_j}.
$$

For some $b>1$, $w^2$ is uniformly bounded in $L^b$ on the disk and $w$ in $L^b$ on every straight chord, also in a neighborhood of the wall. Indeed the normalization excludes total collision. Near each limiting cluster the sum of its weights stays below $1/b$; bound the cluster product by the nearest distance to the power minus that sum and integrate. A finite cover and a slightly smaller exponent also give continuous dependence of $w^2$ in $L^b$ on configurations and weights. Boundary data vary smoothly.

For small $x=\ell^2>0$ seek a length element $\ell e^h w|dz|$ of curvature $-1$, boundary length $\ell$ and constant boundary geodesic curvature $K/\ell$. With $\nu$ the outward normal and Euclidean measures understood this requires

$$
 \Delta h=xF,\quad F=e^{2h}w^2,\qquad
 1+\partial_\nu\log w+\partial_\nu h=K\rho,\quad
 \rho=e^h w|_{\partial},\qquad \int_{\partial}\rho=1.
 \tag{1}
$$

In particular $K=\phi+x A$, $A=\int F$, by integration since $\int_{\partial}\partial_\nu\log w=-2\pi\sum_S a_j$. At $x=0$ on the wall, $K=0$ and the harmonic Neumann problem is compatible with its constant fixed by normalization. The linearization in $(h,K)$ is invertible from $W^{2,b}\times\mathbb R$ to $L^b\times W^{1-1/b,b}(\partial)\times\mathbb R$: the variation of $K$ supplies the compatibility condition via $\rho$, then the normalization fixes the constant. The implicit function theorem, taking $w^2$ and the smooth boundary data as inputs, gives a uniform small branch by compactness and local uniqueness. It is rotation equivariant, uniformly bounded in $W^{2,b}$ together with its $x$ derivative, and smooth up to the seam off the marks by elliptic regularity. At distinct marks parameter smoothness follows by moving coordinates, using translations near the marks and the identity near the seam. The diameter is $O(\ell)$ by the chord bound.

Choose $x$ by

$$
 2u=\phi^2-v^2=x(1-2\phi A-x A^2),\qquad 0<v<\phi.
 \tag{2}
$$

The right side has derivative uniformly close to one for $\phi,x$ small, so this specifies $x\asymp u$ throughout the interval. Now $K>0$, $K^2-\ell^2=v^2$. The circle of radius $r=\operatorname{arsinh}(\ell/v)$ about the merged point has length $\ell$ and curvature $\coth r=K/\ell$. Moreover $v\cosh(r+2)=O(\phi)$, so even two additional units of exterior round collar are available by step 1. Replace the round disk by the cap, matching arclength in the same angular orientation. This gives a smooth hyperbolic seam: on both sides the normal Jacobi equation with initial data length and curvature gives the same metric in collar coordinates.

#### 3. The gluing parameters give an open region

The parameters are $u$, a merged surface in $B$, a shape in $P^\circ$, and a phase of gluing. In turns on the disk boundary write the arclength map as $\xi\mapsto t+d_z(\xi)$ in an exterior angular frame, where $d'_z=2\pi\rho$ and $d_z(\xi)-\xi$ is periodic of mean zero. A rotation of the configuration by $a$ turns replaces $t$ by $t-a$ for the same gluing. The exterior angular frame is a direction in $T_*$ (use a centered round cone coordinate). Hence the phase bundle is the circle of $T_*\boxtimes\mathcal O(-1)$, with curvature class $\psi_*+H$ for increasing $t$.

**Uniqueness.** Two such caps on the same surface have small diameter and a common labelled point. Each cap's union with its outward round collar of width two contains the metric ball of radius two about that point. In particular a circle one unit out from the first seam is inside the second extended disk and outside the second cap, winding once around it: the circle is at distance at least one and at most $1+O(\phi)$ from the point, and its filled disk lies inside the second extended disk. Here the lower bound follows by crossing the collar from its inner boundary. On a neighborhood of this circle the two polar descriptions agree up to rotation. Indeed its holonomy is the same nonidentity elliptic in both descriptions; its rotation gives $v$ and the distance of the developing map to its unique fixed point gives the round radial coordinate. Continue along inward normals until the first seam is reached. The caps are therefore nested, with strict inclusion if the radii differ. A strict inclusion of the two conformal disks fixing the first point strictly contracts the modulus of each other normalized coordinate by Schwarz's lemma. This contradicts the common sum $\delta^2$. Thus the seams agree. Filling back the round disk and reading off the normalized cap recovers the parameters, including the gluing up to isometries. This argument identifies the stabilizers as well.

**Smoothness.** In local marked charts the gluing varies smoothly by (1), smooth conical uniformization off the points and the collar coordinates; at the marks use the original conformal disks. The round frame at a cone varies smoothly: in a centered developing disk the map is $z^{v/(2\pi)}$ times a holomorphic unit, smooth in the parameters by Cauchy's formula on a fixed circle. For a local smooth left inverse, on the collar of a given gluing use the distance to the elliptic fixed point, still a submersion near the seam for nearby surfaces. Nearby levels are round circles (the angular increment stays on the same branch). On the disk inside a level, the squared moduli in the normalized conformal disk are $\exp(-2G(z_j))$ for $j>1$, with $G$ the positive Dirichlet Green function with pole $-\log|z|$ at the first point. They vary smoothly: subtract the fixed local pole and solve the ordinary smooth Dirichlet problem in a trivialization; harmonic conjugation gives the disk coordinate up to rotation. Their sum has strictly negative derivative as the level moves outward. Indeed the variation of $G$ in the fixed interior is harmonic with strictly positive boundary values by the normal derivative lemma and positive boundary speed. Thus the normalization picks a smooth level. This recovers the cap coordinates, the exterior by filling, and the phase smoothly on the image. More precisely, the recovery operations are smooth on an ambient neighborhood; on the image their composite with gluing is the identity on the parameters. The dimensions agree ($2\dim_{\mathbb C} B+2m+2=2(3g-3+n)$), so the gluing gives an open embedding, with the preceding isometry convention for orbifolds.

#### 4. Symplectic reduction on the region

**Relative pairing.** By the interior comparison the Weil–Petersson form is the relative holonomy cup pairing for $2\operatorname{tr}(XY)$, including at fixed parabolic ends. On the surface with small disks deleted one lifts one of the two cocycles to relative cohomology before pairing. This is the same normalization for the merged and the full surfaces.

**Collar calculation.** At fixed $v$ the variation on the seam circle is a coboundary. Subtract an exact term supported in a collar to make a closed representative zero on a smaller collar. Cup products then add on the two pieces, each with the seam treated as a relative boundary. On the outer piece this is the pairing for the merged surface (the punctured filling retracts to the seam); on the inner piece it depends only on the cap. In particular, at fixed $u$ the form is the pullback of

$$
 \Omega_u+\sigma_u
$$

on $B\times P^\circ$, where $\sigma_u$ is a closed shape form independent of the exterior. A change of phase alone is conjugation on one side. More explicitly, write $J$ for the parallel generator of rotation by radians about the elliptic center, $2\operatorname{tr}(J^2)=-1$. A unit phase variation rotates the developed gluing by $v$ radians. Its class is represented, up to the side convention, by $vJ\,d\chi$ for a step cutoff across the collar: its primitive changes by $vJ$ between the sides, giving precisely the conjugation cocycle. Pairing with any variation integrates its $J$ component around the seam times $\pm v$; parallel transport identifies this period with the $J$ component of the differentiated peripheral holonomy, namely $dv$ since variations of center are conjugations. Consequently

$$
 \iota_{\partial_t}\omega_{\rm WP}=-c_0\,du,\qquad du=-v\,dv
$$

with $c_0\ne0$ universal. In particular the action preserves the form, and nondegeneracy on the open region implies that $\sigma_u$ is symplectic.

For clarity, take a fixed phase bundle over the product for all $u$ using the frames in step 3. The form is $\Omega_u+\sigma_u+c_0\,du\wedge\eta_u$ with a connection of period one. Closedness gives $\partial_u(\Omega_u+\sigma_u)=c_0 d_{\rm space}\eta_u$. To determine $c_0$, apply this very construction to a two-point wall in genus two without outside marks. The shape is a point and the curvature represents $\psi_*$. Since $\partial_u[\Omega_u]=\psi_*$ and this class has degree two on a fixed smooth genus-two curve with the marked point moving, $c_0=1$. This calibration uses only the merged class, not any wall volume.

#### 5. No flux at partial coincidences

It remains to compute the volume of $(P^\circ,\sigma_u)$. One cannot integrate a cohomology polynomial on this open space without checking the ends. Fix a point of $B$, using its phase bundle over the shapes. Write $\eta_H$ for the Hopf connection in step 3 and $\beta_u=\eta_u-\eta_H$ on shapes. Then

$$
 \partial_u\sigma_u=\omega_{\rm FS}+d\beta_u.
 \tag{3}
$$

We give estimates for applying Stokes to (3). For $m=0$ the shape has volume one and this step can be skipped.

**Coordinates for the estimates.** At each distinct configuration choose a Euclidean minimum spanning tree on the $s$ points, with oriented complex edge differences $e_1,\ldots,e_p$ in order of increasing length. The edges are linear coordinates before projectivizing. In the chart where $e_p$ is positive real after normalization, use $y_i=e_i/e_p$, $i<p$. Thus $0<r_i=|y_i|\le1$ and $|e_p|$ is bounded above and below. The assertion we need for $D_i=\partial_{\log r_i}$ or $\partial_{\arg y_i}$ is, for some $\epsilon>0$,

$$
 |\sigma_u(D_i,D_j)|\le C\ell^2 r_i^\epsilon r_j^\epsilon,\qquad
 |\beta_u(D_i)|\le C r_i^\epsilon .
 \tag{4}
$$

Constants here may depend on the fixed angle data and on a compact subinterval of $0<u<T$; the first bound holds also down to zero. The derivatives are chart derivatives at the given point, not derivatives of a choice of tree.

For either choice of $D_i$ put $d=r_i$. The velocities of the marks extend to a smooth field $X$ supported in $|z|<1/2$ with

$$
 |X|\le Cd,\qquad |DX|\le C,\qquad |DX|\le Cd\quad\text{outside disks of radius }Cd\text{ about the marks}.
$$

Indeed the normalization adds a common dilation of rate $O(d)$ and, deleting edge $i$, one subtree translates by a vector of size $O(d)$ relative to the other. Opposite subtrees are separated by at least $|e_i|$ or the tree was not minimal. Use the common dilation with a fixed cutoff and a translation cut off by a union of bumps of radius $|e_i|/3$ at its subtree (one minus a product of complementary cutoffs). Thus $X$ is affine conformal near every mark, even though those neighborhoods may shrink.

**Material derivatives of (1).** Dots here follow the field $X$ in the disk, first at fixed $x$. Then $\dot{\log w}$ is bounded and is $O(\sqrt d)$ outside disks of radius $\sqrt d$ around the marks, by the formula for the derivative of each log distance. The same bounds hold for $\operatorname{div}X$ (enlarging constants). On a fixed boundary annulus variations of the prescribed data are $O(d)$ in smooth norms. We claim, decreasing $\epsilon$ as necessary,

$$
 \|\dot h\|_\infty+|\dot A|\le C d^\epsilon.
 \tag{5}
$$

Use the disk Neumann kernel

$$
 G(z,y)=\frac1{2\pi}\log\big(|z-y|\,|1-\bar y z|\big),\quad
 h=h_{\partial}+x\int G F-\int_{\partial} G (K\rho-1-\partial_\nu\log w),
$$

where $h_{\partial}$ is the boundary mean. This is Green's identity since the normal derivative of the kernel is $1/(2\pi)$. Transport the integration variables too. The material derivative of the kernel is bounded by Lipschitz control, and $O(\sqrt d)$ for $|z-y|>\sqrt d$ (the reflected factor only varies away from its singularity). The density variation is $F(2\dot h+2\dot{\log w}+\operatorname{div} X)$. Each term, except that involving $\dot h$, contributes $O(d^\epsilon)$ to the potential and mass variations: the exceptional disks have area $O(d)$, $F$ has a uniform $L^b$ bound, and the logarithmic kernel has bounded norms of every finite order uniformly in $z$. These formulas can be differentiated at distinct configurations by transporting with the flow of $X$; the marks may follow that flow for computing the first variation. In particular $|\dot K|\le C x(\|\dot h\|_\infty+d^\epsilon)$. The boundary logarithm has uniformly bounded absolute integral. We obtain

$$
 \|\dot h-\dot h_{\partial}\|_\infty\le C\big(d^\epsilon+(x+|K|)\|\dot h\|_\infty\big).
$$

Normalization gives $|\int_{\partial}\rho\dot h|\le Cd$, proving (5) by absorption for small $\phi,x$. Ordinary boundary elliptic estimates applied to the differentiated equation give the same variation bound in fixed smooth norms on a smaller boundary annulus. By (2), at fixed $u$ the additional variation of $x$ is $O(xd^\epsilon)$, so (5) persists by the uniform $x$ derivative bound.

**From (5) to holonomy.** Develop from an exterior frame, with $t$ fixed. At the seam the radius varies by $O(\tanh(r)d^\epsilon)$ and the angular assignment by $O(d^\epsilon)$, by (5) and the arclength normalization. Use a radial path in the outer annulus to a common point on $|z|=3/4$, then straight segments to the marks, choosing the common point generically so no segment hits another mark. For comparing generators, join a reference exterior ray to the radial path by at most one turn along the seam, taking a local lift throughout each differentiation. Transport the paths by $X$ for differentiation. In a parallel frame the tangent increments along a path in the cap are

$$
 \ell e^h w\,dz
$$

rotated by the integrated spin connection, up to a choice of initial frame. This follows from the conformal coframe equation; the connection up to sign is $*dh-\sum_j a_j\,d\arg(z-z_j)$, where $*$ is Euclidean rotation of one-forms. The length integrals of the increments are $O(\ell)$ and those of their material derivatives before rotation are $O(\ell d^\epsilon)$: use (5), the bounds for $DX,\dot{\log w}$, and the chord $L^b$ bound on the exceptional intervals of length $O(\sqrt d)$.

For the rotation, the derivative of each integrated $d\arg(z-z_j)$ is a difference of endpoint angular velocities. It is bounded and $O(\sqrt d)$ outside the exceptional disks, so its cost in the rotated increments obeys the same integral estimate. For $*dh$ on the straight segment, integrate the Green formula along the segment up to each current point. The kernel integral of $*d_zG$ is a sum of changes of argument divided by $2\pi$, uniformly bounded on straight segments for almost every $y$. The integral formula follows by Fubini (the integral of $|z-y|^{-1}$ along the segment has at most a logarithmic singularity in the transverse distance).

For a segment from $P$ to $Q$ and $y$ off it, transport all three by the same flow, transporting the entire segment as well. The derivative of the change of argument about the moving $y$ is

$$
\operatorname{Im}\left(\frac{X(Q)-X(y)}{Q-y}-\frac{X(P)-X(y)}{P-y}\right).
$$

It is bounded by $2\operatorname{Lip}(X)$, independently of the transverse distance to the segment. The flow is uniformly bi-Lipschitz for small times, so after pullback the absolute kernel integral is still bounded by a constant times one plus the absolute logarithm of the distance to the original line. This is in every finite $L^r$ on the disk. No derivative of a principal branch across a moving cut is taken. The reflected term is smooth here. For $y$ farther than $\sqrt d$ from both endpoints the variation is $O(\sqrt d)$ since $\|X\|_\infty=O(d)$. The mass and boundary estimates in (5) now give $O(d^\epsilon)$ for the variation of the integrated $*dh$. The initial outer annulus uses just the smooth estimates there. One may equivalently start the development at the radial path's initial point in the frame given by the exterior ray and the known angular assignment.

Consequently each developed cone center varies by $O(\ell d^\epsilon)$ on $0<u\le u_0<T$. To see the scale, the seam lies at distance $O(\ell)$ from the exterior center for $v$ bounded below, and the initial direction varies by $O(d^\epsilon)$. In the parallel frame the developing equation is the group equation with the two translation generators multiplied by the rotated increments; its solution at fixed initial frame varies by at most a constant times their $L^1$ variation by the linear ODE estimate. The initial point varies by $O(\ell d^\epsilon)$, and the initial frame rotation affects the endpoint by the same order since the path length is $O(\ell)$. The limiting endpoint exists by finite length; the path estimates apply to that endpoint by $L^1$ differentiation, using transported paths also on the last segment. The same argument gives bounded $u$ derivatives on compact interior intervals: here the marks do not move, $x,\ell$ have bounded derivatives, and (1) has uniformly bounded $x$ derivative.

The peripheral matrices are rotations of fixed angles about these centers. The exterior matrices can be taken independent of shape. Thus the shape derivatives of a generating system are $O(\ell d^\epsilon)$ and its $u$ derivatives are bounded on compact interior intervals. The spokes above furnish the usual generators, with only finitely many orderings; at each configuration use that marking locally. Cup pairing is bounded by a constant times the product of these derivative bounds: on a fixed finite cell subdivision the cocycles on edges use finite words and transports, and a relative lift on each peripheral circle solves $(1-\operatorname{Ad}P)Y=\dot P P^{-1}$ on the image. Here the exterior surface can be fixed for the shape calculation, varying it smoothly in $u$ on compact intervals, also at $u=0$ where $v=\phi>0$. The exterior peripheral matrices, including nonidentity parabolics, then stay in compact subsets of their fixed conjugacy classes. The inner ones do also by the center bounds. The peripheral ranks are constant, giving bounded right inverses there. This argument includes $u\downarrow0$ for shape derivatives: only the original fixed peripheral angles enter, not a varying seam inverse. Hence the first estimate in (4) follows by evaluating the pulled-back form on shape vectors. For the second, evaluate on $\partial_u,D_i$ in the fixed phase chart and subtract the Hopf connection, whose chart coefficients on $D_i$ are $O(r_i)$. This proves (4).

**Integration.** Put $I_j(u)=\int_{P^\circ}\sigma_u^j\wedge\omega_{\rm FS}^{m-j}$ with the complex orientation. In each of the finitely many tree charts on its indicated range, (4) and smoothness of Fubini–Study on the bounded coordinates give integrable bounds in the measures $\prod_i d\log r_i\,d\arg y_i$, with a positive power of every $r_i$. In particular $I_0=1$ and $I_j(0+)=0$ for $j>0$. Cut off where any normalized pair distance is below $\lambda$, using a product of smooth functions of distance divided by $\lambda$, equal to one above $2\lambda$. Derivatives on the logarithmic vectors are uniformly bounded by the Lipschitz motion of the marks. Apply (3) and Stokes with the cutoff. When a derivative hits the cutoff it loses at most **one** vector's decay, leaving at least one factor $r_i^\epsilon$ for every $i$ since each has two real directions. Dominated convergence therefore kills this term, uniformly on compact $u$ intervals. Equivalently integrate the cutoff identity between two such levels before taking the limit. This gives

$$
 I'_j=j I_{j-1},\qquad I_m=u^m.
$$

The shape locus is connected and $\sigma_u$ symplectic, so the positive integral fixes the orientation and its volume is $u^m/m!$. This is a volume computation, not an identification with the Fubini–Study form.

Finally the phase has period one on orbifold charts, so the open region has volume

$$
 \int_0^T V_{C/S}(\theta_{S^c},\sqrt{2(T-u)})\,\frac{u^m}{m!}\,du.
$$

All reductions used $0<u<T$; neither differentiability at the cusp nor a smooth extension through any collision was used. The compact cut and the minimal-tail calculation identify this integral with the chamber difference. Thus even the polynomial factor evaluated outside the sphere's hyperbolic range is realized by genuine hyperbolic **disks**, with the radial measure coming from the angle of an elliptic twist.

### Complex cone metrics in chamber sectors

The notation and equation numbers in this part are local. The data include the oriented conformal structure and the continuation branch, rather than a real hyperbolic surface with non-real traces.

#### 1. Statement and conventions

Take $n\ge1$, $K=2g-2+n>0$, $D=3g-3+n$, $B=\mathcal M_{g,n}$, $\bar B=\overline{\mathcal M}_{g,n}$, with labelled points and stack integrals. Set

$$
 a_j=1-t_j,\qquad d_S(t)=1-a(S),\qquad x(S)=\sum_{j\in S}x_j,
 \qquad \theta=2\pi\tau,\quad L=i\theta .
$$

Fix $t^0\in(0,1)^n$, $t^0([n])<K$. Use only $|S|\ge2$ for walls; let $\mathcal W$ consist of the $S$ with $d_S(t^0)=0$. Put

$$
 N_t(\eta)=|\eta|+\max_{S\in\mathcal W}\frac{|\eta(S)|}{|d_S(t)|},
 \tag{1}
$$

with $0/0=0$, nonzero over zero infinite, empty maximum zero. We shrink a real neighborhood $U$ of $t^0$ to preserve all strict inequalities at its center. Write $\tau=t+i b$, $t\in U$, $b$ real.

**Theorem.** For some $U$ and $\epsilon>0$, the following hold for $N_t(b)<\epsilon$.

1. On each pointed Riemann surface $C$ there is a distinguished complex conformal metric $h=h_\tau$, obtained by continuation from $t$ along $t+i s b$, $0\le s\le1$. In a conformal chart we use the same symbol for its coefficient in $h|dz|^2$. It solves
   $$
   \Delta\log h=2h,\qquad \log h=(\tau_j-1)\log|z|^2+u_j\quad\text{at }p_j,
   \tag{2}
   $$
   off the marks and in centered coordinates, respectively; $\Delta=4\partial_z\partial_{\bar z}$, $u_j$ continuous, locally $W^{2,p}$ for some $p>1$. It has the geometry described in §4 below. Its isomorphism classes, by orientation- and label-preserving pullback, form an orbifold canonically identified with $B$. It varies smoothly on marked families and holomorphically in the parameters in the open sectors, also on the complex slices fixing the sums on walls through $t$. Here and below, at a wall we do not assert a common full complex neighborhood over all curves.
2. Use Serre pairing $\int Q\mu\,dx\,dy$ for quadratic differentials in $\mathcal Q=H^0(K_C^2(\sum p_j))$ and Beltrami coefficients. In dual frames put
   $$
   P_\tau(Q,R)=\int_C Q\overline R\,h_\tau^{-1} dx\,dy,\qquad
   A_\tau=(P_\tau^T)^{-1},\qquad
   \Omega_\tau=i\sum (A_\tau)_{k\bar l}\,ds_k\wedge d\bar s_l .
   \tag{3}
   $$
   Matrices are linear in the first argument. This is well-defined; $\Omega_\tau$ is closed, nondegenerate on the complexified tangent, and is the relative holonomy cup form for $2\operatorname{tr}(XY)$. Thus $\Omega_\tau(\cdot,J\cdot)$ is a symmetric nondegenerate complex metric, not in general real. At $b=0$ these are the cone WP tensors in length–twist normalization. In $A_t$-orthonormal frames the singular values of $A_\tau$ lie between $(1+C N_t(b))^{-1}$ and $1+C N_t(b)$.
3. For a chamber $\mathcal C$ of $t$ (any incident one at equality) use the class
   $$
   X_\tau=2\pi^2\left(\kappa_1-\sum_j\tau_j^2\psi_j+
          \sum_{S:\ d_S(t)>0,\ |S|\ge2} d_S(\tau)^2\,\delta_{0:S}\right)\quad\text{on }\bar B .
   \tag{4}
   $$
   Here $d_S$ is extended affinely, $\kappa_1$ is logarithmic, and $\delta_{0:S}$ denotes the rational tail. Strictly positive $d_S$ forces the other side to be stable by the area inequality. All wedge integrals below converge absolutely. For any finite list of allowed parameters (even in different sectors) and scalars $c_l$,
   $$
   \int_B\exp\left(\sum_l c_l\Omega_{\tau^l}\right)
   =\int_{\bar B}\exp\left(\sum_l c_l X_{\tau^l}\right).
   \tag{5}
   $$
   In particular the complex volume is $V_{g,\mathcal C}(L)$. Chamber choice uses $t$, not $|\tau|$; vanishing $d_S(t)$ forces $d_S(\tau)=0$. The change of polynomials is (14) of Chen–Mullane with complex arguments.
4. $\operatorname{Re}\Omega_\tau$ is a positive Kähler form on **all** of $B$ precisely if
   $$
   b_i+b_j=0\quad\text{whenever}\quad i\ne j,\quad t_i+t_j>1 . \tag{6}
   $$
   In that case its metric is uniformly bi-Lipschitz equivalent to the real cone WP metric at $t$, and its volume is $\int_{\bar B}\exp(\operatorname{Re} X_\tau)$. Without (6) the real part even becomes singular somewhere. These are assertions about this real part, not all possible metrics on the same orbifold. Example (22) exhibits one positive crossing with both crossing labels loxodromic. Other light pairs may preclude this even at a simple wall; at several walls the common space of imaginary increments may be zero.

#### 2. Uniform real estimates, including a nearly critical cluster

For real $t$ write $f=h_t$. We recall the basic local PDE facts to specify the continuation. The real solution exists uniquely by conical uniformization. Equivalently, choose a smooth weight on $K_C+\sum a_j p_j$ of curvature $V\sigma$, $V=K-t([n])$, $\sigma$ a smooth probability area (solve Poisson); its physical density divided by $2\pi$ is $R$, a smooth positive factor times the prescribed powers. Use $dd^c=i\partial\bar\partial/(2\pi)$. The regular correction satisfies $dd^c w=e^w R-V\sigma$. A solution of $dd^c u=cR-V\sigma$ with $c=V/\int R$ lies in $W^{2,p}$, $1<p<\min 1/a_j$. Translate it below and above $\log c$ for barriers; iteration with $dd^c-MR$ for $M$ larger than the upper exponential is order preserving and converges by domination of the right sides in $L^p$. Invertibility follows by compact perturbation of the Laplacian and the energy identity. The positive-part test gives uniqueness. Thus $\int f\,dx\,dy=2\pi V$. With fixed local coordinates at the sections the weights are analytic in nearby exponents into $L^p$ with slack; the same invertibility and the implicit function theorem give smooth family dependence and real analyticity in $t$, including base jets. The issue is a radius independent of the curve.

**Choice of charts.** Choose rational $a^-<1-t^0$ coordinatewise, close enough to preserve stability of the total degree and every strict heavy inequality $a^0(S)>1$, where $a^0=1-t^0$. Take $a>a^-$ throughout $U$. Use finitely many shrunken charts of Hassett's compactification at $a^-$, with the universal family. In the central fibers every group $I$ at one smooth point satisfies $a^0(I)\le1$ and $a^-(I)<1$. Take disjoint product disks around these groups, including singletons, and plumbing regions $xy=q$ at nodes. Such local charts follow also by retaining one label at each distinct point (the resulting curve is ordinary stable), plumbing that curve and allowing the omitted sections to move independently in the smooth disks. The stability inequalities are open there. Use disks large enough in rescaled coordinates for $|z|\le6$, with the first point at zero and the others arbitrarily close to it. Estimates are on nearby smooth fibers with distinct labels. All constants below can be taken uniform after a finite cover.

On the thick part away from the groups and nodes, $c\le f\le C$. The upper bound follows by hyperbolic disk comparison (compare to the complete disk metric blowing up at the rim). The lower bound will also be useful at the nodes. Here are details so that no convergence theorem at a collision is needed.

Use a smooth metric on $\omega_\pi+\sum a_j^-D_j$ of strictly positive vertical curvature, from a relative embedding by a sufficiently divisible power, locally on the chart. Its weight is minus log squared norm. The physical density is its exponential times $\prod|z-p_j|^{-2a_j^-}$ on a group disk, and its exponential in the frame $dx/x=-dy/y$ on a neck, i.e. relative to cylindrical area there. Modify the log density as follows.

* On a group disk add a small positive multiple of a cutoff Poisson solution with Laplacian $\prod|z-p_j|^{-2a_j^-}$. These right sides are uniformly $L^p$ for some $p>1$ by Hölder and $a^-(I)<1$. The solutions with zero boundary are uniformly bounded and have bounded first derivatives on the cutoff rims away from the points. Cut off to zero there; the small multiple preserves strict curvature on the transition.
* On a neck of log length $T'$, at distance $s$ from one end, add
  $$
  p(s)=-2\log\frac{(1+s/H)(1+(T'-s)/H)}{1+T'/H} .
  $$
  Cut to zero on fixed end strips with transition in the thick part. There the function and its first two derivatives are $O(H^{-1})$. Fix $H$ large. Elsewhere $p''\ge c_H e^p$ by differentiation, and the original weight is bounded and subharmonic in cylindrical coordinates.

Thus after constant downscaling the resulting density $f_*$ satisfies $\Delta\log f_*\ge 2 f_*$ off the marks. Comparing logs gives $f\ge f_*$ since $a>a^-$ (the ratio $f_*/f$ tends to zero at the marks). On a neck, comparison from above with the complete annulus density $(\pi/T')^2\csc^2(\pi s/T')$ and the thick bound at the ends now give

$$
 f_{\rm cyl}\asymp(1+\min(s,T'-s))^{-2}. \tag{7}
$$

**Group disks.** Write $W(z)=\prod_{j\in I}|z-p_j|^{-2a_j}$, $u=\log(f/W)$, so $\Delta u=2f$ on the full disk. The rim bounds and subharmonicity give $f\le C W$. For $a^0(I)<1$, $W$ is uniformly $L^p$ for some $p>1$, also with small increases of all exponents. The disk Green formula gives $|u|\le C$, so $f\asymp W$.

Suppose $a^0(I)=1$. Every nonempty proper subcluster has sum bounded away from both 0 and 1. Put $R=\operatorname{diam}\{p_j:j\in I\}$, $T=\log(1/(2R))$ (large), $w=z/R$, $w_j=p_j/R$, and $f^\#(w)=R^2 f(Rw)$. For $r=e^{-l}$, $0\le l\le T$, write

$$
 m(l)=\operatorname{avg}_{|z|=r}\log(r^2 f),\quad F(l)=e^{m(l)},\quad
 A(l)=\int_{|z|<r} f\,dx\,dy,\quad d=d_I(t).
$$

Then

$$
 \begin{split}
 r^2 f&\asymp F(l)\le C,\qquad F(0)\ge c,\\
 f^\#(w)&\asymp F(T)\prod|w-w_j|^{-2a_j}\quad(|w|\le5),\\
 m'&=-2d-A/\pi,\qquad -A'\asymp F,\qquad A(T)\le C F(T).
 \end{split} \tag{8}
$$

Indeed the scaled product on $|w|<8$ is uniformly $L^p$ even with exponent slack: the configurations have diameter one, and in a finite cover of their closure only proper subsets can coalesce. On $|w|=8$ disk comparison bounds $f^\#$; subharmonicity after removing powers gives the scaled product upper bound without $F(T)$. To see bounded oscillation of $u$ on $|z|\le5R$, use its Green formula on a fixed disk of radius 3. The harmonic term and the regular kernel terms are bounded by the rim and total area bounds. In the log potential, for $|y|\le8R$ the term $\log R$ cancels in differences and the scaled $L^p$ bound applies; for $|y|>8R$ the difference of kernels is bounded. Likewise on a circle $2R\le r\le1$ the oscillation is bounded: the only unbounded log ratios can be within $r/4$ of the evaluation points, where $f\le C/r^2$ by disk comparison, and the rescaled logarithm is integrable. This proves the comparisons, matching at $r=2R$. The derivative identities follow by circle flux, including the masses $-4\pi a_j$ of $\Delta\log f$.

We need two different consequences of (8):

* For $d>0$, $F(l)\le C/(1+l)^2$, $A(l)\le C/(1+l)$. Indeed use the complete annulus upper bound on $0<l\le T/2$ away from 0, then monotonicity, and integrate (8). If $T>2/d$, then
  $$
  F(l)\le C d^2 e^{-2d(l-1/d)}\qquad(1/d\le l\le T). \tag{9}
  $$
* For $d=-k<0$,
  $$
  F(T-x)\ge c k^2 e^{-2kx}\qquad(0\le x\le T). \tag{10}
  $$
  Otherwise start with $F(T)<c k^2$. As long as $A(T-x)\le\pi k$, $F(T-x)\le F(T)e^{-kx}$. Hence $A(T-x)\le C F(T)(1+1/k)<\pi k$ for $c$ small. This persists to the outer rim, contradicting $F(0)\ge c_0$. Now $d m(T-x)/dx\ge-2k$ proves (10).

#### 3. The solution over the entire moduli space

For a complex increment $\eta$ with $\rho=N_t(\eta)$ small we solve for $h_{t+\eta}=f\exp(S_\eta+v)$ with $\|v\|_\infty\le C\rho$. Use a smooth radial cutoff $\chi=1$ for $r\le1$, zero for $r\ge2$. On a strictly subcritical disk use $S_\eta=\chi\sum\eta_j\log|z-p_j|^2$. On a critical disk use

$$
 S_\eta=\chi\sum_{j\in I}\eta_j\log\frac{|z-p_j|^2}{|z|^2}+\eta(I)M,
 \qquad
 M=\begin{cases}
 \chi\log r^2,&d\ge0,\\
 2\chi\lambda(k\log(r/(2R)))\log(r/(2R)),&d=-k<0,
 \end{cases} \tag{11}
$$

where $\lambda=1$ on $(-\infty,1]$, zero on $[2,\infty)$, smooth. Sum over the disks. At $d=0$ the second term vanishes. At $d<0$ the constant shift and moving cutoff are essential: they keep the change small on a long neck leading to a heavy tail. In every case the prescribed log coefficients are exact.

Treat Laplacians and densities as measures, or divide both by the same smooth background area on a fixed curve. Put $\mathcal L=-\Delta+2f$. By comparison $\mathcal L^{-1}$ maps $f L^\infty$ boundedly to $L^\infty$ with an absolute bound, using real and imaginary parts. We claim uniformly

$$
 \|\mathcal L^{-1}\Delta_{\rm off} S_\eta\|_\infty+
 \sup_{\|q\|_\infty\le1}\|\mathcal L^{-1}[f(e^{S_\eta}-1)q]\|_\infty\le C\rho. \tag{12}
$$

The first Laplacian omits atoms. On fixed cutoff rims its density is $O(\rho)$ with $f\ge c$; the moving cutoff costs $C|\eta(I)| k/r^2\le C\rho k^2/r^2\le C'\rho f$ by (10).

For the second estimate we give the localization details. In disk coordinates, including rescaled ones, data supported in radius 2 of $L^p$ norm at most $C\rho m_*$ can be treated by solving $-\Delta$ on radius 5 and cutting the solution to zero between radii 3 and 4, provided $m_*\le C$ and the density there is at least $c m_*$. The potential is $O(\rho m_*)$ with the same first derivative bound on the cutoff annulus. The residual for $\mathcal L$ is bounded by $C\rho f$ there and in the interior (from the zeroth order term). This proves the estimate for that part. It applies with $m_*=1$ on the strict disks, using a slightly smaller cutoff annulus if needed to fit the chart. The $L^p$ assertion follows from the exponent slack and $|e^z-1|\le |z|e^{|z|}$.

On critical disks the first sum in (11) is $O(\rho R/r)$ for $r\ge2R$. For $d\le0$, or for $d>0$ with $T\le2/d$, the whole shift there is $O(\rho)$. Inside $2R$ use the scaled disk with $m_*=F(T)$: in $w$ the shift is $\sum\eta_j\log|w-w_j|^2$ plus a constant $O(\rho)$, so (8) and exponent slack apply.

It remains to treat $d>0$, $T>2/d$. For $l\le 1/d$ the change is still small. Deeper in, up to $T$, the absolute data relative to cylindrical area are bounded by

$$
 C\rho d^2(1+d l)e^{-d l}
$$

by (9), shrinking the allowable $\rho$. On the inner disk the scaled $L^p$ norm is at most $C\rho F(T)(1+d T)e^{C\rho d T}$. Solve $-\Delta$ for both deep pieces together on the unscaled disk. The angular mean of the absolute Dirichlet Green kernel at source radius $e^{-l}$ is $\le C(1+l)$ uniformly in the evaluation point (circle mean of $\log|z-y|$). Thus the annular potential costs at most

$$
 C\rho\int_{1/d}^\infty d^2(1+d l)(1+l)e^{-d l}\,dl\le C'\rho .
$$

The inner disk costs at most its scaled norm times $C(1+T)$, again $O(\rho)$ by (9) and Hölder on the rescaled logarithm. The data also have $L^1$ norm $O(\rho)$, so the cutoff derivative on a fixed outer rim is $O(\rho)$. The same residual argument finishes (12).

The equation for the bounded correction is

$$
 v=\mathcal L^{-1}\left[\Delta_{\rm off}S_\eta-2f\{(e^{S_\eta}-1)e^v+e^v-1-v\}\right]. \tag{13}
$$

By (12) this is a contraction on a small fixed sup ball, with solution of norm $O(\rho)$. On each fixed curve the data are analytic into $L^p$ for some $p>1$; the solution is analytic on the indicated increment ball in its complex linear span, first in sup norm, then in $W^{2,p}$ by (13). Its linearized equation is invertible also in $W^{2,p}\to L^p$: the kernel is zero by contraction and the index is zero by compact embedding. This gives smooth dependence on family charts, with interior elliptic regularity off the marks: for this local implicit argument with distinct sections subtract the individual log powers in smooth section disks instead, absorbing the smooth-in-space difference into the unknown at the given fiber. Thus one never differentiates the diameter of a configuration. For real increments this is the real uniformization. Choices agree by uniqueness of continuation of that germ; the path to $i b$ is inside the ball. In particular even where the rule for a cutoff changes, a local implicit solution continues the same branch along nearby paths (cover the compact path by finitely many implicit neighborhoods). This also proves the stated parameter regularity. For $\eta=i b$ the shift is purely imaginary and

$$
 |h_\tau|/f=1+O(N_t(b)). \tag{14}
$$

#### 4. Geometry and the real normalization

Write $\phi=\log h$, $e_1=e^{\phi/2}dx$, $e_2=e^{\phi/2}dy$, $i\gamma=(\phi_z dz-\phi_{\bar z}d\bar z)/2$. In matrix units put

$$
 P=(E_{12}+E_{21})/2,\qquad Q=\operatorname{diag}(1,-1)/2,\qquad J_0=[Q,P].
$$

Equation (2) is precisely flatness of $\mathcal A=P e_1+Q e_2+J_0\gamma$: the first two equations say $(d+i\gamma\wedge)(e_1+i e_2)=0$ and its opposite-sign counterpart, the third $d\gamma=e_1\wedge e_2$. Coframe rotations give the corresponding gauge changes in the stabilizer of $i,-i$. Integrate $F^{-1}dF=\mathcal A$ on lifted charts. The maps $f_+=F(i)$, $f_-=F(-i)$ have common left monodromy, never coincide and are locally univalent, respectively holomorphic and antiholomorphic: in a frame at the point their differentials are $e_1\pm i e_2$. In particular

$$
 h|dz|^2=\frac{-4\,df_+\,df_-}{(f_+-f_-)^2}
$$

as symmetric tensors. This is an intrinsic complex metric on a real surface, with a development into the space of ordered distinct points of the projective line. It determines the original conformal structure by its null lines and the orientation (also by division by its phase). In fact, with $h_t$ as reference, $\log(h_\tau/h_t)$ is single-valued by (13), so the coframes only require the ordinary rotation changes on overlaps. Integrating the difference equation, including the log residues, gives complex area $2\pi(K-\tau([n]))$. The continuation convention is invariant under pullback. Hence the moduli assertion, including stabilizers; no claim of uniqueness among unrelated solutions of (2) is needed. The development into pairs of distinct points is the curvature $-1$ representation of Bonsante and El Emam (Proposition 4.9 and Theorem 6.7); here the singularities are prescribed and the peripheral holonomy varies, rather than the two conformal structures of a closed Bers surface.

For clarity, the Schwarzian of $f_+$ is $\phi_{zz}-\phi_z^2/2$ by the last display. At a real cone of turn $t_j$, after centering, the disk developing map is $z^{t_j}H(z)$, $H(0)\ne0$. Indeed finite radial length and shrinking circles give a fixed limiting center, and after division by the rotational power the bounded disk map has a removable singularity in that factor (growth $O(|z|^{-\beta})$, $0\le\beta<1$); comparison of powers gives the exponent. Thus the Schwarzian has leading term $(1-t_j^2)/(2z^2)$ with at most a simple pole left. Continue its Laurent coefficients on a fixed circle using §3. For complex turns the identical statement holds with $\tau_j$; the regular singular equation $y''+\tfrac12\{f_+,z\}y=0$ has exponents $(1\pm\tau_j)/2$ with nonintegral difference. The ratio of the two Frobenius solutions gives $f_+$ up to Möbius transformation, locally $z^{\tau_j}$ times a holomorphic unit in suitable target coordinates. The eigenvalue ratio is $e^{L_j}$ up to inversion; a peripheral lift has trace $-2\cosh(L_j/2)$ (no global choice of signs is asserted). For $b_j\ne0$ it is loxodromic.

There is no common fixed point. Otherwise put it at infinity. The monodromy is affine, so for a nonzero meromorphic vector field $Y$ on $C$, $d\log(df_+(Y))$ is single-valued. Besides the divisor of $Y$, the residues are $\pm\tau_j-1$ at the marks (in affine coordinates the local expression is a constant plus a nonzero multiple of one of the two powers times a unit), and $-2$ at ordinary poles of the locally univalent map. The latter poles are finite in number by the same local description. The sum has real part at most $2-2g-\sum a_j<0$, impossible. In particular we are not assigning formal trace variables to a real representation.

**Interior WP identities.** For real turns in this domain the inverse-pairing formula has no poles and uses the ordinary convergent integral. The interior comparison gives the following normalization for $\vartheta=dd^c\phi$ in the regular marked frame (add $a_j\log|z|^2$ to $\phi$ there). On real vectors $\Omega_t=-2\operatorname{Im}A_t$ and $\Omega_t(\cdot,J\cdot)=2\operatorname{Re}A_t$, with first-slot linearity:

$$
 \Omega_t=2\pi^2\pi_*\vartheta^2=\operatorname{hol}^*\omega_{2\operatorname{tr}} . \tag{15}
$$

The square on the interior is taken with regular marked weights, not with point masses. If $\vartheta_0$ is any smooth reference curvature on $\omega_\pi+\sum a_jD_j$ and $w$ the difference of weights, then

$$
 \pi_*\vartheta^2=\pi_*\vartheta_0^2+dd^c\int_{C/B} w(\vartheta+\vartheta_0). \tag{16}
$$

Here $\pi$ is the family projection and the last integral is fiberwise. This follows by smoothing the regular weights in fixed holomorphic section coordinates and factoring the difference of squares. Vertical second derivatives converge in $L^p$, mixed derivatives in $L^2$, base derivatives up to order two uniformly, by the fixed-family estimates in §2. The right side is real analytic in turns.

The real identities (15) continue locally in the parameters. For holonomy this follows by integrating frames on fixed paths; for relative cup products choose peripheral primitives solving $u=(1-\operatorname{Ad}G)X$ for a peripheral variation $u=\dot G G^{-1}$, possible analytically on a nonsingular minor since the rank is two and the conjugacy class is fixed. The relative-absolute cup evaluation is a finite cochain calculation independent of the primitives. The same construction is holomorphic along our complex increments. For (3) the only potential issue in continuing the inverse is invertibility: the integrals themselves are analytic by integrable powers with slack. The next section proves a uniform inverse bound. Thus the cup equality and closedness continue to (3) in the sectors. This uses the tensor identities on each marked family, not a continuation of an integral over $B$.

#### 5. Uniform control of the complex Petersson inverse

The pointwise modulus estimate (14) alone does **not** justify inversion. Put $S=S_b$ real as in (11), $\rho=N_t(b)$. For any smooth vector field $X=X(z)\partial_z$ compactly supported away from the marks we claim

$$
 \int f |X|^2 |\bar\partial S|^2\,dx\,dy
 \le C\rho^2\int f|\bar\partial X|^2\,dx\,dy. \tag{17}
$$

Write $E$ for the integral on the right before the factor $C\rho^2$, $\phi=\log f$ here. Integration by parts with the tangent Chern connection gives

$$
 \int f |(\partial_z+\phi_z)X|^2+\tfrac12\int f^2|X|^2=E
$$

by $\phi_{z\bar z}=f/2$. Consequently $Y=\sqrt f X$ has covariant Dirichlet energy $\le4E$ in the unitary connection $d+(\phi_z dz-\phi_{\bar z}d\bar z)/2$; the ordinary energy of $|Y|$ has the same bound. On a circle avoiding marks the mean angular connection coefficient divided by $i$ is

$$
 -\sum_{p_j\text{ inside}}a_j+\frac{\operatorname{area}_f(\text{inside})}{2\pi}. \tag{18}
$$

This is the flux of $\Delta\phi$. If its distance from the integers is $\ge\sigma$, the angular energy bounds $\sigma^2\int|Y|^2 d\arg z$ on the circle: gauge the coefficient to its mean by a periodic phase and use Fourier series. Integrating with $dr/r$ controls $\int |Y|^2/r^2$ on those annuli by $4E/\sigma^2$.

On a strict disk take circles about each point up to a fixed small radius. All enclosed sums stay away from 0 and 1, and the areas are uniformly small by the $L^p$ bound. This proves (17) for the logarithmic derivatives there; outside those small balls $f\ge c$ where needed and the zeroth order term suffices.

On a critical disk do the same up to radius $c_1 R$ about each point. For small $c_1$ only proper subsets are enclosed and (8) gives uniform smallness of the areas. In particular

$$
 R^{-2}\int_{|z|<3R}|Y|^2\le C E .
$$

Indeed apply scaled Poincaré to $|Y|$ using its bound on the subball of radius $c_1 R$ about zero to control the constant. This handles all remaining derivatives of size $C\rho/R$ on the inner disk. For $r\ge2R$ the derivative of the first sum in (11) is $O(\rho R/r^2)$ apart from harmless fixed rims. Here

$$
 \int_{2R<r<1}|Y|^2 R^2 r^{-4}\,dx\,dy\le C E:
$$

choose a radius in $[R,2R]$ with angular $L^2$ mass $O(E)$ and integrate the radial derivative of $|Y|$ by Cauchy–Schwarz; the angular mass grows at most as $C E(1+\log(r/R))$.

For the $M$ term on this annulus, if $d=-k<0$ the derivative including $b(I)$ is $O(\rho k/r)$ and supported where $r^2 f\ge c k^2$ by (10), so use the zeroth order term. If $d>0$ the bound is $C\rho d/r$. For $l$ larger than a fixed constant the flux (18) is $-1+d+A(l)/(2\pi)$, at distance at least $d$ from the integers by §2 and smallness of $d$. On the remaining fixed range $r^2 f\ge c$ by (8) and bounded total area. At $d=0$ this term is absent. This proves (17).

Let $\mathcal H$ be $L^2(f\,dx\,dy)$ of Beltrami coefficients and $\mathcal B$ the closure of the $\bar\partial X$ just used. Its orthogonal complement consists of $\bar Q/f$, $Q\in\mathcal Q$: use the distributional equation off the marks, and the Laurent expansion with weight $1/f\asymp |z|^{2a_j}$ at each fixed mark. Thus the quotient represents the tangent via the stated Serre pairing, and its minimal lifts $\mu_v$ have squared norm $A_t(v,v)$. On $\mathcal B$ the operator

$$
 U:\bar\partial X\longmapsto \bar\partial(e^{iS}X)
$$

is invertible, differing from multiplication by $e^{iS}$ as a map into $\mathcal H$ by $O(\rho)$ in operator norm. This follows from (17) on the dense domain, using $-S$ for the inverse; a holomorphic compactly supported vector field on the punctured curve is zero. Write $M_h=h_\tau/f=e^{iS+v_0}$, $\|v_0\|_\infty\le C\rho$ by §3, and let $\Pi$ project onto $\mathcal B$. On $\mathcal B$,

$$
 U^*\Pi M_h=1+O(\rho),\qquad
 \|U^*\Pi M_h\mu_v\|\le C\rho\|\mu_v\| .
$$

Indeed test against $U$ and cancel the two phases. There is a unique lift $\nu_v=\mu_v+O_{\mathcal B}(\rho\|\mu_v\|)$ with $\Pi M_h\nu_v=0$. Thus $h_\tau\nu_v=\sum_j\lambda_j\bar Q_j$ in a dual basis, and $v=P_\tau\lambda$. This proves surjectivity and

$$
 A_\tau(v,w)=\int h_\tau\nu_v\overline{\mu_w}\,dx\,dy .
$$

It gives the asserted upper bound. The opposite singular-value bound follows from $\|P_\tau\|\le1+C\rho$ in the real dual norm by (14) and Cauchy–Schwarz. This completes the proof of the interior assertions, including continuation of the cup identity: on a small complex line $\eta=\zeta b$ re-anchor at the real part, with $N_{t+\operatorname{Re}\zeta b}(\operatorname{Im}\zeta b)\le 2|\zeta|N_t(b)$ for $|\zeta|\le2$ and sufficiently small $N_t(b)$. Real walls through $t$ stay fixed. We take the final $U,\epsilon$ smaller than those used for the estimates, so these lines stay in their range. The entire vertical segment from $t'=t+(\operatorname{Re}\zeta)b$ to $t+\zeta b$ lies in both auxiliary increment balls before the final shrinkage. The branches agree at $t'$ by real uniqueness and along the segment by local implicit uniqueness. This identifies the analytic family used for continuation with the one to which the phase estimate applies.

#### 6. No hidden boundary integral

We prove the mixed formula; knowing the unmixed real volumes alone would not justify the real-part volume.

**Common dominator.** In ordinary stable plumbing charts on $\bar B$, let $q_e$ be the smoothing coordinates and $H_0$ a smooth positive background form. Use the local majorant

$$
 \Lambda=H_0+\sum_e \frac{i\,dq_e\wedge d\bar q_e}{|q_e|^2\log^2|q_e|} . \tag{19}
$$

Charts are shrunk so the logarithms stay away from zero. These bounds are equivalent on overlaps since defining functions differ by units up to permutation. The top density is integrable. Every tangent has a Beltrami representative with sup norm $\le C\|v\|_\Lambda$: use smooth trivializations on the thick pieces fixing section disks and using the end coordinates near the plumbing circles. In $xy=q_e$ interpolate the change in $\log x$ between zero at the $x$ end and $\dot q_e/q_e$ at the $y$ end by a cutoff of log radius divided by the log length. Its $\bar\partial$ cost is $O(|\dot q_e/q_e|/|\log|q_e||)$; the fixed pieces cost $O(\|v\|_{H_0})$. The real minimal norm in §5 is bounded by this sup norm times the square root of the total area. By §5 all the complex forms have uniformly bounded coefficients in $\Lambda$-unitary frames. This proves absolute integrability, including for products against smooth complementary forms, and justifies dominated holomorphic integration on the lines above.

**Real classes and products.** First take a real parameter in a strict chamber. On its weighted compactification $Y$ use the universal curve $\pi$ and a smooth reference metric on $\mathcal L=\omega_\pi+\sum a_jD_j$ with curvature $\vartheta_0$ (real combinations of smooth weights suffice). One may take rational weights in the same chamber to specify $Y$, keeping the actual $a$ in $\mathcal L$. The correction integral in (16) is bounded on the open locus, even as we approach the boundary. Indeed use the charts of §2 at this parameter, with all permitted groups strictly subcritical. Their regular log ratios are bounded, the densities have bounded mass, and the smooth reference curvature has bounded vertical absolute mass there. On a neck the weight difference is $O(1+\log(1+\min(s,T'-s)))$ by (7). Against $\vartheta$ the density is $f_{\rm cyl}/(2\pi)$, and against $\vartheta_0$ it is bounded in absolute value by $C(e^{-2s}+e^{-2(T'-s)})$ by smoothness in $x,y$. Both costs are bounded independently of the neck length.

The closed current $\beta=\pi_*\vartheta_0^2$ on $Y$ has continuous local potentials and class $\pi_*c_1(\mathcal L)^2$. Here is one justification of the regularity. The total family is smooth in the local universal charts $xy=q$ and the critical fibers have measure zero for smooth forms in the total space. Coefficients from a node chart are $O(1+|\log|q||)$: at fixed $x$ substitute $dy=dq/x-y\,dx/x$ into a smooth form and keep the vertical $dx\wedge d\bar x$. In a holomorphic two-factor wedge the $dq\wedge dx$ coefficient costs at most $C/|x|$ (two $dy$'s wedge to zero), and likewise for the conjugate factors. Integrate $C/|x|^2$ on the annulus. Thus coefficients are locally in every finite $L^p$. A local distributional $dd^c$ potential is continuous by taking its Euclidean Laplacian and applying elliptic regularity. To see existence, solve the trace Poisson equation first and subtract the $dd^c$ of its solution; the remaining closed trace-free $(1,1)$ current has harmonic coefficients by differentiating closedness, hence has a smooth local potential. Patching continuous potentials by partition of unity leaves a smooth closed representative since their differences are pluriharmonic. These operations can be averaged on orbifold charts.

After pullback to $\bar B$ under the reduction, (15)–(16) therefore express $\Omega_t$ on $B$ as a smooth closed representative plus $dd^c$ of a bounded function smooth on $B$. The representative has class $X_t$: the unreduced log square is $\kappa_1-\sum t_j^2\psi_j$ by adjunction; reduction adds $(1-a(S))^2\delta_{0:S}$ for each allowed tail, by Anagnostou–Mullane–Norbury, Lemma 2.14. Equivalently in codimension one the weighted log line on the unreduced family has degree $a(S)-1$ on that tail; add $(a(S)-1)$ times the tail of self-intersection $-1$ to pull back the contracted line. Squaring and pushing adds exactly $(a(S)-1)^2$ there. This computation includes pairs even though the base change is then an isomorphism at the generic divisor. The scale $2\pi^2$ is from (15).

To replace one factor by its representative in a product, take cutoffs tending to one with compact support in $B$, with $\partial,\bar\partial,\partial\bar\partial$ uniformly bounded in the metric (19) and supported, for the derivatives, in a shrinking boundary neighborhood. For example patch the sums of $\log(-\log|q_e|^2)$ by a finite smooth partition of unity (add a constant to make an exhaustion bounded below), and cut off this exhaustion at levels $M,2M$. On overlaps the divergent terms agree up to bounded differences with bounded first and mixed second derivatives in (19); this follows by inserting the smooth log of a unit, and also handles local branches of a self-intersection. In the partition derivatives subtract one common local sum. Moving $dd^c$ to the cutoff costs at most a constant times the $\Lambda^D$ mass of the shrinking region, hence zero in the limit. All other factors are closed and bounded in (19). Successive replacement proves (5) for arbitrary lists of strict real data. For real equalities use pointwise continuity, (19) and the vanishing coefficient at the changing divisors in (4).

Finally vary each parameter separately along $t+\zeta b$. On the real interval around zero the same chamber data apply, including unchanged equalities. Both sides are holomorphic for $|\zeta|<2$ after the shrinkage of §5, on the right using the indicated chamber polynomial. Equality at $\zeta=i$ follows, iterating for mixed products. This proof uses holomorphic uniqueness **after** constructing the tensors and controlling the integrals. It also proves the corresponding cohomological test identities against closed smooth complementary forms.

#### 7. Exactly when the real part is a positive WP extension

Complex conjugation gives $\overline{\Omega_\tau}=\Omega_{\bar\tau}$ by uniqueness of the branch and the transpose in (3). The real form corresponds to the Hermitian part of $A_\tau$. Invertible matrices and their inverses have congruent Hermitian parts, since

$$
 \operatorname{Herm}(M^{-1})=(M^{-1})^*\operatorname{Herm}(M)M^{-1} .
$$

Transposition preserves inertia as well. We can therefore test positivity on $P_\tau$.

Suppose (6) holds. In every group of size at least three in our charts each pair is strictly light, even for nearby $t$, so all $b_j$ in the group vanish. In a pair group with $d\ge0$, $b_i+b_j=0$ by (6) or by (1) at equality. A group critical at $t^0$ may now be **heavy**, $d=-k<0$. There the sum need only be $O(\rho k)$, but its term in (11) is uniformly $O(\rho)$ outside $2R$, and in the scaled disk it contributes just the specified log powers and an $O(\rho)$ constant. In all pair cases the difference-of-logs term is bounded by $C\rho$ outside $2R$; for a strict pair the cutoff formula agrees with (11) when the sum vanishes. Here for a strict pair we also use $R=|p_i-p_j|$, $w=z/R$ and $w_j=p_j/R$. On $|w|<3$ in the scaled variable the density is comparable to a common scalar times $\prod|w-w_j|^{-2a_j}$, by (8) or the strict group bounds. For a singleton use the original disk and the same assertion.

In each of these disks the relative $L^2$ cost of the logarithms in the inverse pairing is bounded uniformly. Explicitly, in scaled coordinates write a quadratic coefficient as $G(w)/\prod(w-w_j)$. After removing the common scalar the real norm is comparable to the integral of $|G|^2\prod |w-w_j|^{2a_j-2}$. On radius 2 the supremum squared of $G$ is bounded by a constant times this integral on radius 3 by submean, since the weight is bounded below. The integral of the weight times $1+\sum |\log|w-w_j||$ on radius 2 is bounded: the two scaled marks are unit distance apart, or there is only one. Since $|e^{-iS}-1|\le |S|$ and the bounded correction in (13) is $O(\rho)$, Cauchy–Schwarz with this weighted estimate gives

$$
 |(P_\tau-P_t)(Q,R)|\le C\rho\,\|Q\|_{P_t}\|R\|_{P_t}.
$$

Consequently the real metric is positive and uniformly equivalent to that at $t$. In particular their length completions are bi-Lipschitz via the identity. By (5) the positive metric volume is the exponential integral of $\operatorname{Re} X_\tau$. More explicitly, in this case replace $\tau_j^2$ by $t_j^2-b_j^2$ in (4) and use $d_S(t)^2$ for the allowed tails: each such sum of the $b_j$ vanishes. The choice of chamber is still made **before** these replacements.

Conversely fix an unbalanced strict light pair, say $1,2$, $d=1-a_1-a_2>0$, $B'=b_1+b_2\ne0$. We can and do shrink the parameter constants so that $|B'|\le C\rho d$: either the pair was critical at the center or $d$ is bounded below. On a fixed smooth curve let $p_1=0,p_2=s>0$ in a disk, $s\downarrow0$, with all other marks fixed outside. This is a permissible disk chart at $a^-$, and one may include one such chart per possible pair in the finite estimates. In this chart $S=b_1\log|z|^2+b_2\log|z-s|^2$ near the pair. For these fixed real data the regular factors

$$
 e^{u_s}=f_t |z|^{2a_1}|z-s|^{2a_2}
$$

are bounded above and below and equicontinuous on a smaller disk by the strict sum $a_1+a_2<1$, the rim bounds and the $L^p$ Poisson estimate. We need no uniform lower bound here as $d\downarrow0$. Use $u_s(0)$ as the varying normalization (the value of the regular part).

There exist quadratic differentials $Q_s$ with local expression $G_s(z)dz^2/(z(z-s))$, $G_s$ converging to a holomorphic function with $G_0(0)=1$, varying smoothly away from this collision with at most the other prescribed simple poles. Indeed the limiting line $K_C^2(2p_1+\sum_{j>2}p_j)$ still has vanishing $H^1$ after subtracting $p_1$, by duality and degree $1-K<0$ of the dual obstruction line. Here a light pair implies $K>1$. Evaluation is onto and the spaces form a bundle by constant dimension (or solve $\bar\partial$ with a smoothly varying right inverse). Extend the chosen section in this bundle.

Scale $z=sw$. With $c_1=0,c_2=1$ put

$$
 I_b=\int_{\mathbb C}\prod_{j=1,2}|w-c_j|^{2a_j-2-2i b_j}\,d^2w .
$$

This converges, $I_0>0$, and $|I_b-I_0|\le C\rho I_0$ uniformly. On $|w|\le2$ use the integrable logarithms as above. At infinity the phase difference from one is bounded by $C(|B'|\log|w|+|b|/|w|)$, the absolute weight is comparable to $|w|^{-2-2d}$ and $I_0\ge c/d$. By this scaling,

$$
 P_\tau(Q_s,Q_s)=s^{-2d}e^{-2iB'\log s}e^{-u_s(0)}
       \big[I_b+O(\rho)I_0+o_{s\to0}(1)\big]. \tag{20}
$$

Indeed with the bounded correction $v_0$ omitted use dominated convergence at fixed $t,b$ on the expanding disk, dividing out $e^{-u_s(0)}$. The rest of the curve contributes $O(1)$ before rescaling by (14) and the fixed other disks. Restoring $e^{-v_0}$ costs at most $C\rho$ times the real norm there and on the disk, giving the displayed relative bound. No limit of the complex regular part was assumed. Along infinitely many $s\to0$ the phase is $-1$. The Hermitian part has a negative direction there. At one fixed distinct configuration it is positive by ordinary smooth dependence for small parameters, uniformly after shrinking at the center. Along a path between them it must be singular. This proves necessity, and shows why small parameter size alone cannot establish real positivity in a collision chamber.

#### 8. What the walls mean in this extension

The quotient chamber is determined on the real wall by the weights $(a^{S^c},1)$, with the new mark last. Let $S$ give a simple wall, $m=|S|-2$, $\phi=2\pi d_S(\tau)$. From (4) the change in complex class, from the heavy to the light polynomial, is $\phi^2\delta_{0:S}/2$. By the real wall identity (Anagnostou–Mullane–Norbury, Theorem 2 and Proposition 4.1) and polynomial equality, the corresponding change in complex volume polynomials is

$$
 \int_0^\phi V_{g,\mathcal C/S}(i\theta^{S^c},i x)
          \frac{(\phi^2-x^2)^m}{2^m m!}\,x\,dx . \tag{21}
$$

This is an integral of a polynomial on any path. Neither an order on complex weights nor two moduli spaces at the same off-wall data are implied. Formula (5) identifies the values on the actual sectors on either side. For the real-part volumes one takes the power of the real class instead; the class change is $\operatorname{Re}(\phi^2)\delta_{0:S}/2$ when comparing those polynomials. The word volume for an indefinite or singular real part would mean only its oriented integral.

**A positive example with the complex points in the wall.** On $(g,n)=(0,5)$ take $t=(0.6,0.4+s,0.1,0.1,0.1)$ and $b=(u,-u,v,0,0)$ with $s,u,v$ small. Both members of the crossing pair have loxodromic holonomy for $u\ne0$ even at $s=0$. The only wall here is $s=0$. If $X_{\rm main}=2\pi^2(\kappa_1-\sum\tau_j^2\psi_j)$, the positive volume is

$$
 \frac12\int_{\bar B}(\operatorname{Re}X_{\rm main})^2
 +4\pi^4\left(1-\sum_{j=3}^5(t_j^2-b_j^2)\right)s_+^2-2\pi^4s_+^4 . \tag{22}
$$

Indeed on the pair divisor the two pair $\psi$ classes vanish, the logarithmic $\kappa_1$ and each other $\psi$ have integral one, and the normal degree is $-1$ (the node cotangent classes with minus signs on a three- and a four-pointed sphere). Equivalently use the four-point quotient polynomial in (21) and take the real part of the **difference**, here valid because the added class is real and $D=2$. This is a genuine wall of a finite positive Kähler volume, not just a computation on a character variety of twice the real dimension.

**A boundary obstruction, not a no-go result for Problem 2.1.** At a real simple wall the first term of (21) in the normal variable is

$$
 \frac{V_{g,\mathcal C/S}(i\theta^{S^c},0)}{2^{m+1}(m+1)!}\,\phi^{2m+2} .
$$

Its coefficient is nonzero. For instance, for the quotient take small positive last turn decreasing to zero, staying in the indicated chamber. The hyperbolic area density on each curve increases by log comparison, so the cotangent Petersson norm decreases and the WP volume is bounded below by one positive interior value. Polynomial continuity gives the assertion (dimension zero gives one). Thus, on a transverse real line, a holomorphic disk of **$L^1$ densities agreeing with the real geometric densities** cannot extend past the wall to a real interval on the other side. Integrating would make the two distinct polynomial germs equal. In fact agreement on one side already suffices: test against smooth functions compactly supported in $B$. Those real integrals are real analytic across the wall by the fixed-family implicit theorem on the support. Uniqueness forces agreement with the actual density on the other side as distributions on $B$, hence in $L^1$. In particular the $L^1$ holomorphic radius on a fixed transverse line is bounded above by the distance along the line to the wall and, near an isolated crossing, bounded below by a constant times that distance by (1), (19) and holomorphic integration (Cauchy's formula with the common integrable dominator). On compact subsets of $B$ there is no such obstruction, by ordinary implicit continuation at the real wall. A proposed full-disk continuation must lose uniform control at degenerating curves or fail to be that geometric branch. This does not rule out other geometries or prescriptions for nonzero normal imaginary part right over the wall.

### A positive projective extension to complex lengths

Here a single projective development replaces the pair defining a complex metric on the surface. The metric on moduli is obtained from this development itself.

#### 1. Data and inputs

Let $n\ge1$, $K=2g-2+n>0$, $D=3g-3+n$, $B=\mathcal M_{g,n}$, $\bar B=\overline{\mathcal M}_{g,n}$, with labels and stack integrals. Put

$$
 U=\{t\in(0,1)^n:t([n])<K\},\qquad x(S)=\sum_{j\in S}x_j,\qquad
 a=1-t,\quad d_S=1-a(S),\quad c=2\pi^2.
$$

Only sets $|S|\ge2$ are used for walls. Light means $d_S>0$, heavy $d_S<0$; equality is treated separately. Write $\delta_S=\delta_{0:S}$ and use logarithmic $\kappa_1$ on **ordinary** $\bar B$. For a real turn vector $t$ let $P(t)$ be the Schwarzian projective connection of its hyperbolic cone development and $\Omega_t$ its WP form. Denote the class for integration by

$$
 X_t=c\left(\kappa_1-\sum_j t_j^2\psi_j+\sum_{d_S>0}d_S^2\delta_S\right).
$$

We use the real case of the mixed formula proved in §6 of the preceding part, including the common integrable majorant:

$$
 \int_B\exp\Big(\sum_l h_l\Omega_{t^l}\Big)
 =\int_{\bar B}\exp\Big(\sum_l h_l X_{t^l}\Big). \tag{P1}
$$

This holds for arbitrary real data in $U$, including data from different chambers, and $[\Omega_t]=X_t|_B$. We use the real estimates from §2 of that part for collision limits, but not the existence of a complex Liouville branch.

#### 2. Affineness of the relative cup form on sections

The comparison of projective and holonomy symplectic forms has fixed-leaf versions in Kawai's theorem and its extensions (Takhtajan, Theorem 1; Bertola and Korotkin, Theorem 3.1 and Corollary 3.1; Klimov, Theorem 3.8). Here we need an identity between sections with different principal coefficients, with each section paired on its own leaf.

A projective connection here is given by local Schwarzians $p=\{f,z\}$ with the Schwarzian change rule. Its differences are quadratic differentials. We allow a double pole at each mark with coefficient $(1-\sigma_j^2)/2$, $0<\operatorname{Re}\sigma_j<1$. The ratios of independent solutions of $y''+py/2=0$ give the projective charts off the marks. On a punctured mark disk the chart is, up to a constant Möbius map, $z^{\sigma_j}$ times a holomorphic unit, by the two nonresonant Frobenius series. Thus a positive peripheral loop has eigenvalue ratio $e^{2\pi i\sigma_j}$ up to inversion. A local lift has trace $-2\cos(\pi\sigma_j)$; a signed trace is not intrinsic to the projective group. Compare Allegretti and Bridgeland, Lemma 5.1. Write $G(P)$ for the pullback by this development of the relative holonomy cup form for $2\operatorname{tr}(XY)$, without taking real parts. It is a complex-valued two-form on the real base of a smooth family in which the double coefficients are fixed.

**Lemma (affine rule).** On the same family of labelled curves take finitely many such smooth sections $P_l$, possibly with different fixed double coefficients. If $\sum_l h_l=1$ with constant complex $h_l$ and the resulting double coefficients again have the stated nonresonance and real-part range, then

$$
 G\Big(\sum_l h_lP_l\Big)=\sum_l h_l G(P_l). \tag{P2}
$$

All variations are along the base at fixed principal coefficients. The scalar integrals on the different adjoint bundles are compared only after taking each relative pairing on its own leaf. The equality is of forms, not only classes; it does not require linearity of holonomy.

**Proof.** Work on a local marked base, identifying the smooth fibers so that the complex charts on small section disks are fixed (extend the disk trivializations by smooth isotopy). In reference holomorphic coordinates $z$ on the central fiber put

$$
 \mu=f_{\bar z}/f_z,\qquad p=\{f,z\},\qquad
 Y=(f,1)^T/\sqrt{f_z},\quad F=(Y,Y_z).
$$

Use a constant scalar to normalize the determinant and work projectively. The $z$-derivatives here are Wirtinger derivatives also on deformed fibers. The Beltrami coefficient $\mu$ is common to all the sections, is zero at the central fiber and vanishes identically near the marks. In any deformed holomorphic coordinate $w$, $p=\{f,w\}w_z^2+\{w,z\}$, so $p$ and its base variations obey the affine rule. Changes of the reference coordinate change $F$ on the right by a matrix independent of $f$ and the parameters, by differentiating the half-density rule for $Y$. Continuation changes it on the left by the developing holonomy. Since $Y_{zz}=-pY/2$ and $Y_{\bar z}=\mu Y_z-\mu_z Y/2$,

$$
 A=F^{-1}dF=
 \begin{pmatrix}0&-p/2\\1&0\end{pmatrix}dz+
 \begin{pmatrix}-\mu_z/2&-(\mu_{zz}+\mu p)/2\\ \mu&\mu_z/2\end{pmatrix}d\bar z .
$$

Thus $\dot A$ is a covariantly closed variation representing the holonomy derivative: in a developing frame it is $d(\dot F F^{-1})$ with the corresponding additive equivariance cocycle. For two base vectors $v,w$ the trace wedge at the central fiber is

$$
 2\operatorname{tr}(A_v\wedge A_w)=
 -(p_v\mu_w-p_w\mu_v)\,dz\wedge d\bar z, \tag{P3}
$$

where subscripts $v,w$ denote variations. In particular the occurrence of $p$ in the upper right $d\bar z$ entry gives no quadratic term.

Here the ordinary integral of (P3) computes the **relative** pairing. Indeed near a mark change frame on the right by $\mathrm{diag}(z^{-1/2},z^{1/2})$, single-valued projectively. The connection is $R(z)dz/z$ with

$$
 R(z)=\begin{pmatrix}-1/2&-z^2p/2\\1&1/2\end{pmatrix},
 \qquad \operatorname{spec}R(0)=\{\sigma_j/2,-\sigma_j/2\}.
$$

The residue is fixed, so the variations are holomorphic $O(1)dz$. Each has a covariant primitive $Z=O(z)$: solve $zZ'+[R,Z]=z\dot A_z$ by series with zero constant. The degree $k\ge1$ operators $k+\operatorname{ad}R(0)$ are invertible with inverses $O(1/k)$; convergence follows, for instance, by taking an absolute coefficient norm at a small radius so multiplication by $\operatorname{ad}(R-R(0))$ composed with the coefficient inverses has norm below one. Subtract the covariant derivative of a cutoff of $Z$ from one variation to lift it to compact support. Stokes against the other variation costs a boundary integral $O(r^2)$ on $|z|=r$. There is no missing boundary two-form. Integrating (P3) proves (P2).

**No elementary collapse.** For $\operatorname{Re}\sigma=t\in U$ these projective holonomies have no finite orbit on the sphere. Otherwise pass to a finite cover of degree $N$ on which a point is fixed, and complete the cover at the marks. In a target coordinate putting that point at infinity the monodromy is affine. For a nonzero meromorphic vector field $V$ on the completed cover, $d\log(df(V))$ is single-valued. Besides the divisor of $V$, its residues are $-2$ at ordinary poles of $f$ and $\pm e\sigma_j-1$ at a preimage of ramification index $e$ over mark $j$. Indeed the lifted power is $z^{e\sigma_j}$ times a unit; for nonidentity local monodromy infinity must be one of its two fixed points, and for identity local monodromy the meromorphic power or its inverse gives the same orders. These expansions also exclude poles accumulating at the marks. Riemann–Hurwitz bounds the real part of the residue sum by $N(2-2g+\sum_j(t_j-1))<0$, impossible. In particular there is no nontrivial projective centralizer, since its element's fixed set would be invariant.

#### 3. A single-holonomy positive extension over the full tube

Choose once and for all $r=(1/8,\ldots,1/8)$, $r^j$ obtained by changing just entry $j$ to $1/4$, and $\Delta_j=(r^j_j)^2-r_j^2$. These are in the main chamber for every stable type here: $n/8+1/8<K$ and every pair sum is below one. Define the quadratic differentials and real forms

$$
 D_j=\frac{P(r^j)-P(r)}{\Delta_j},\qquad
 H_j=\frac{\Omega_r-\Omega_{r^j}}{\Delta_j}.
$$

For $\tau=t+i b$, **all** $(t,b)\in U\times\mathbb R^n$, use the section

$$
 \boxed{\quad P^{\rm sec}(t,b)=P(t)+\sum_j(\tau_j^2-t_j^2)D_j .\quad} \tag{P4}
$$

The extended space consists of these projective surfaces up to orientation- and label-preserving projective isomorphism, with the family structure of the graph. In particular the anchors are not extra moduli.

**Theorem.** This space is canonically $B$ including stabilizers, with the prescribed logarithms $L_j=2\pi i\tau_j$ of the peripheral eigenvalue ratios in the indicated convention. Its relative cup form and real Goldman WP form are

$$
 G(P^{\rm sec})=\Omega_t+\sum_j(b_j^2-2i t_j b_j)H_j,
 \qquad \boxed{\ \omega(t,b)=\Omega_t+\sum_j b_j^2 H_j.\ } \tag{P5}
$$

The latter is Kähler everywhere. Its metric is $\omega(\cdot,J\cdot)$, in the length–twist normalization. Its finite positive volume is

$$
 \boxed{\quad \mathcal V(t,b)=\int_{\bar B}\exp Y(t,b),\qquad
 Y(t,b)=X_t+c\sum_j b_j^2\psi_j .\quad} \tag{P6}
$$

Thus the degree is at most $2D$ in real length coordinates in each chamber. The class and volume do not depend on the particular increasing one-entry secants within the main chamber. No such independence is assumed for the metric.

**Proof.** $D_j$ has double coefficient $-1/2$ at $j$, zero at the other marks. Thus (P4) prescribes exactly $(1-\tau_j^2)/2$. Section 2 gives the development and the peripheral statement, loxodromic for $b_j\ne0$. Projective charts give back the complex structure; isomorphisms extend across the labelled ends by removability in centered coordinates. The double coefficient in this structure recovers $\tau_j$ by the root of positive real part, not merely $e^{L_j}$ modulo the logarithm ambiguity. Real uniformization then recovers the real cone surface and the anchors. Conversely they determine (P4) functorially. For the relation between accessory parameters and the real conical pairing in genus zero see Takhtajan and Zograf, Theorem 2. Smoothness follows from real cone uniformization on marked families and the local Schwarzian formula $P=\phi_{zz}-\phi_z^2/2$, $\phi$ the log density. At $b=0$ the graph is exactly the real one with its cone development.

Use (P2) and $G(P(t))=\Omega_t$ from (15) of the cone calculation. This proves (P5) for the **one** representation defined by (P4). In particular the holonomy differential has no kernel on the graph. For positivity, increasing one turn strictly decreases the hyperbolic density on the complement of the marks. In fact the log of the new/old ratio tends to $-\infty$ at the changed mark, is bounded at the others, and has Laplacian twice the difference of the densities, with no atoms at unchanged marks. Testing by its positive part gives nonpositivity, and the strong maximum principle gives strictness off the marks. The cotangent Petersson integral therefore strictly increases on every nonzero quadratic differential. Inverting reverses this order on tangents. This proves $H_j>0$ in positive dimension, with closedness and type $(1,1)$ immediate. On the main chamber $(X_r-X_{r^j})/\Delta_j=c\psi_j$. Formula (P1), not formal polarization of individual volumes, now gives (P6) and absolute convergence. Dimension zero uses volume one.

**Dependence on parameters and normalization.**

* For $D>0$ the volume is strictly increasing in each $b_j^2$ at fixed $t$ by (P5) and (P1). It cannot be a polynomial holomorphic in $L$ alone on an open set: such a real-valued polynomial would be constant. The construction is real analytic in parameters on each fixed smooth curve, not a holomorphic continuation in the turns. One can even match the **first jet** of the cone continuation: replace (P4) by $P(t)+i\sum b_j\partial_{t_j}P(t)-\sum b_j^2D_j$. Its double coefficients are unchanged. By (P3), or by limits of affine differences at fixed fibers, the imaginary term contributes $i\sum b_j\partial_{t_j}\Omega_t$ to the cup form; (P5) for the real part and (P6) persist. The geometric limit in §4 is asserted for (P4).
* Among **fixed** invariant symmetric real forms on $\mathfrak{sl}_2(\mathbb C)$ as a real Lie algebra, normalized to give the real WP form, $\operatorname{Re}(2\operatorname{tr})$ is the only one giving positivity over this whole tube for (P4) if $D>0$. Indeed all have the form $\operatorname{Re}((1+i h)2\operatorname{tr})$, $h\in\mathbb R$: complexify the real algebra into the two conjugate simple summands; invariance kills cross terms and leaves conjugate multiples of the traces. The new coefficients in (P5) are $b_j^2+2h t_j b_j$. Set just $b_j=-h t_j$, the rest zero. For $h\ne0$ positivity would imply $\Omega_t\ge h^2 t_j^2 H_j$. On a fixed pointed curve let $t_j\uparrow1$ with the other turns fixed sufficiently small. For $K>1$ there exists a quadratic differential with a genuine simple pole there: the dual obstruction after removing the allowed pole has degree $1-K<0$. On a small disk the density is $\le C|z|^{-2(1-t_j)}$ by subharmonicity after removing the power and the monotone rim bound. Hence the fixed differential's cotangent norm squared diverges at least as a constant times $(1-t_j)^{-1}$, contradicting the inverse bound. For $K=1,D>0$ the type is $(1,1)$; Cauchy–Schwarz gives divergence for a fixed nonzero quadratic differential since area $2\pi(1-t_1)$ tends to zero. This uniqueness fixes the section and the trace prescription, not the choice of geometry.
* **Reduction of the metric itself.** On $B$, $[H_j/c]=\psi_j$. Use the product of unit circles of the dual cotangent lines, period one, with connections $\eta_j$ of curvature $H_j/c$ (adjust by base primitives). On the associated complex line sum use fiber capacities $u_j=\pi|z_j|^2$ and form $\Omega_t+\sum_j d(u_j\eta_j)$. It extends across the zero sections by the Euclidean vertical forms and is symplectic since its connection-horizontal form is positive. Reduction at $u_j=c b_j^2$ gives exactly (P5); omit zero coordinates or take their zero sections. This is separate from reduction of a **jump** below.

#### 4. Seeing the walls in the projective geometry

The wall can be detected from the projective holonomy without first recovering the real cone metric. Fix a point of $d_S=0$ in $U$, possibly on other walls. Near it take a fixed smooth curve, a coordinate disk and marks $z_j=R c_j$ for $j\in S$ with distinct fixed $c_j$, one zero, diameter one; keep the others fixed off the disk. Let $M_S(R)$ be the holonomy of a circle enclosing the cluster in (P4). For each fixed nearby $t$ and arbitrary fixed $b$,

$$
 \lim_{R\downarrow0}\operatorname{tr}^2 M_S(R)
 =4\cos^2\!\left(\pi\max(d_S,0)\right). \tag{P7}
$$

Here the square removes the lift choice. In this neighborhood the wall is the boundary of the set where the limiting squared trace is less than four. The value four alone distinguishes neither the wall from the heavy side nor a parabolic element from the identity. In a middle-scale coordinate the limiting projective equation has a logarithmic (parabolic) end for $d_S\le0$ and an elliptic end of turn $d_S$ for $d_S>0$.

**Proof.** Use the estimates of the cone calculation, §2, afresh at each fixed real parameter, including each anchor separately. In the heavy case choose the auxiliary lower weights to keep both components stable; the chart centered at the wall need not contain this neck. First use a real cone development. On $z=\sqrt R\,w$ we claim convergence of its Schwarzian on compact subannuli of $\mathbb C^*$ to $(1-d_+^2)dw^2/(2w^2)$ in this coordinate, $d_+=\max(d_S,0)$ (linear rescaling has zero Schwarzian). Here are details using the real estimates only. Denote the rescaled density by $f_R$.

For $d_S>0$ the strict disk bound of the cone calculation, §2 says $f_R/R^{d_S}$ is comparable to $\prod_{j\in S}|w-\sqrt R c_j|^{-2a_j}$. For $d_S<0$ both components of the one-tail degeneration are weighted stable: for genus zero the exterior has $a(S^c)>1$ by strict total area at the wall, and this persists locally. In the plumbing $z\,(R/z)=R$, the neck estimate (7) in that calculation gives $f_R(\log R)^2$ comparable in the limit to $|w|^{-2}$ on each fixed subannulus, with the same limiting comparison constants for all fixed $w$. This also applies to each anchor (all its pairs are heavy, and the exterior is ordinary stable).

For $d_S=0$ use the critical estimate (8) there, with $l=-\log|z|$, $T=\log(1/(2R))$, $F(l)$ the geometric circle mean of $|z|^2 f$ in the original coordinate and $A(l)$ the enclosed area. Then $(\log F)'=-A/\pi$, $-A'\asymp F$, $A(T)\le CF(T)$. Complete annulus comparison up to $T/2$ and monotonicity thereafter give $F(l)\le C/(1+l)^2$, hence $A(l)\le C/(1+l)$. Thus $F(l_0+s)/F(l_0)\to1$ for every bounded $s$, $l_0=-\frac12\log R$. By the circle comparison in the critical estimate (8) there, $f_R/F(l_0)$ has the same limiting comparisons to $|w|^{-2}$.

In every case the dividing scalar tends to zero. The log of the divided density is locally bounded and has Laplacian $2 f_R$. Interior elliptic estimates and bootstrapping yield smooth subsequential limits, harmonic on $\mathbb C^*$. Each differs from $-2(1-d_+)\log|w|$ by a globally bounded harmonic function, hence a constant. Taking $\phi_{ww}-\phi_w^2/2$ removes that constant and proves the claim without a subsequence. In (P4) all anchor **differences** therefore tend to zero at this scale, for any fixed coefficients. In a fundamental frame normalized on the rescaled annulus, continuous dependence of the linear equation along $|w|=1$ now gives (P7): the model developing ratio is $w^{d_+}$ for $d_+>0$, $\log w$ otherwise.

The coefficients in (P4) are fixed in this limit. For a heavy cluster far from the wall the exterior might itself be unstable. For example, on the sphere with marks $0,R,1,\infty$ and real turns $(.1,.1,.5+e,.5+e)$, $0<e<.1$, the change $z\mapsto R/z$ exhibits the complementary light collision. The loop about the first pair has the same squared trace as the inverse loop about the last pair, with limit $4\cos^2(2\pi e)$ rather than four. For nonzero $b_j$, $\cosh(L_j/2)$ has nonzero imaginary part in this strip, so the original real hyperbolic representation cannot itself be the required holonomy.

#### 5. Positive wall polynomials: single and simultaneous changes

Let $S$ give a simple wall, $s=|S|$, $m=s-2$, $T_S=c d_S^2$, $\phi_S=2\pi d_S$. Use $Q$ for the exterior chamber obtained on the wall by replacing $S$ by a weight-one mark $*$, and $C_1$ for the minimal tail chamber with the node distinguished. All functions below are in **turn** coordinates. Set

$$
 W_S(u,b)=\int_{\overline{\mathcal M}_{0,S\cup\{\bullet\}}}
 \exp\left(u\psi_\bullet+c\sum_{j\in S} b_j^2\psi_j\right).
$$

**Simple change.** On the light side the new polynomial minus the heavy polynomial, evaluated at the same $(t,b)$, is

$$
 \begin{split}
 \mathcal V_{\rm light}-\mathcal V_{\rm heavy}
 &=\int_0^{T_S} \mathcal V_Q\big((t_{S^c},\sqrt{(T_S-u)/c}),(b_{S^c},0)\big)
             W_S(u,b)\,du \\[-1mm]
 &=\int_0^{\phi_S} \mathcal V_Q\big((t_{S^c},v/(2\pi)),(b_{S^c},0)\big)
 \mathcal V_{C_1}\big((v/(2\pi),t_S),(0,b_S)\big)\,v\,dv . \tag{P8}
 \end{split}
$$

Subscripts on vectors denote restrictions. The second line uses a **tail polynomial**, not an assertion of positive area for that tail at the displayed turns. The first line has actual positive realizations, §6. In particular this is the same two-polynomial operation as Chen–Mullane (14), but with a real upper limit from $t$ and the new real volume polynomials. It specializes to their (14) on the real cone locus.

**Multiple changes.** Fix any $t^0\in U$, let $\mathcal W=\{S:d_S(t^0)=0\}$, and preserve all other signs in a neighborhood. For $A\subseteq\mathcal W$ write $Y_A$ for the polynomial (P6) declaring just $A$ light among these walls; set $V_A=\int\exp Y_A$. These are identities of polynomials. Not every sign choice need occur: near $(.5,.5,.5,.5,.1)$ on a five-pointed sphere it is impossible to make both pairs $12,34$ heavy and both $13,24$ light, since the two sums of pair weights coincide. At an actual $t$ put $A=\{S\in\mathcal W:d_S(t)>0\}$. For $\varnothing\ne J\subseteq A$ form the backward difference

$$
 \mathcal D_J=\sum_{I\subseteq J}(-1)^{|I|}V_{A\setminus I}.
$$

It is zero if two sets in $J$ intersect. Otherwise put $E=[n]\setminus\bigcup_{S\in J} S$, use a new exterior mark $*_S$ for each $S$, and let $Q_J$ use the actual exterior signs on $E$ with all new marks disjoint from each other and from the old ones. Then

$$
 \mathcal D_J=\int_{\prod_{S\in J}[0,T_S]}
 \mathcal V_{Q_J}\left(\big(t_E,(\sqrt{(T_S-u_S)/c})_{S\in J}\big),(b_E,0)\right)
 \prod_{S\in J} W_S(u_S,b)\,\prod_{S\in J}du_S>0 . \tag{P9}
$$

Thus, for example, $V_A-V_\varnothing=\sum_{\varnothing\ne J\subseteq A}(-1)^{|J|+1}\mathcal D_J$. This is not a rule to add the changes at several disjoint clusters while ignoring their intersections.

**Proof of (P8)–(P9).** The sets in $\mathcal W$ are incomparable by strict positivity of the weights. Separating rational tails with incomparable overlapping label sets cannot coexist: the separating edges in a stable graph give disjoint or nested tails when oriented away from genus, and in genus zero the alternative of two sets covering all labels is excluded by $a^0([n])>2$. For pairwise disjoint $J$ the product of the divisors is the gluing of the ordinary stable exterior and the ordinary stable tails. The exterior with weight-one new labels is stable by the total inequality at $t^0$. These intersection assertions also follow by smoothing the indicated distinct nodes independently; each tail is uniquely specified by its labels and genus, so there is no permutation factor. The self-restriction of $\delta_S$ is $-\psi_{*_S}-\psi_{\bullet_S}$ since the smoothing line is the tensor of the two tangent lines.

The difference integrand on $\bar B$ is $e^{Y_A}\prod_{S\in J}(1-e^{-T_S\delta_S})$. Write each parenthesis as $\int_0^{T_S}\delta_S e^{-u_S\delta_S}du_S$. The restriction of $X_t$ to the joint gluing is the exterior class with merged turns $d_S$ and **zero on each tail**. Here is a verification. Logarithmic $\kappa_1$ splits at a node, and each $\psi_j$ goes to the factor carrying the mark. Every proper nonsingleton subset of $S$ is light and every strict superset heavy. Thus, before including $T_S\delta_S$, the part on that tail is the minimal-chamber class with node turn zero, namely $T_S\psi_{\bullet_S}$. Indeed on the minimal weighted tail the class is $c((a(S)-1)^2-y^2)H$ at node turn $y$ by the projective bundle computation in “The two factors”; its hyperplane class pulls back to $\psi_\bullet$ since the infinity section has normal $\mathcal O(-1)$ and no contraction meets it. This is a polynomial statement. Subtracting $T_S(\psi_{*_S}+\psi_{\bullet_S})$ cancels the tail and assigns the merged square on the exterior. Remaining light divisors are on the exterior, on a single tail, or incompatible with the gluing. In genus zero the complement of a light tail cannot also be light. The extra terms $c b_j^2\psi_j$ in (P6) simply stay with their labels; **they do not cancel** on a positive-dimensional tail. Restricting $-u_S\delta_S$ adds $u_S$ times both node classes. This proves (P9); the change $u=T_S-v^2/2$ and the same minimal class give (P8). For a single simple wall the calculation holds throughout its adjacent light chamber: no proper subset or strict superset can change sign there, and the exterior only becomes more stable as the merged turn decreases to zero.

The exterior turns at interior levels in (P9) are stable: at $u_S=0$ the merged weights are $a(S)$, and increasing them up to one creates no new light set containing a merged mark. The exterior volume is strictly positive also at the endpoint interpreted by polynomial limit. Indeed the forms $\Omega_t$ increase when these turns decrease, and the secant terms are fixed. Compare with one positive interior volume. For $u>0$, $W_S>0$ by (P1) applied to the positive forms $H_j/c$ on the tail. In particular

$$
 W_S(u,0)=u^m/m!,\qquad W_S(0,b)>0\quad\text{if }m=0\text{ or }b_S\ne0 .
$$

The first equality follows also from the degree-one reduction to $\mathbb P^m$ above. This proves strict positivity.

**Actual chambers and order of contact.** At the multiple point an incident open sign pattern is realizable exactly when there is a real vector $v$ with the specified strict signs of $v(S)$ for $S\in\mathcal W$: use $t^0+\varepsilon v$ in one direction and subtract $t^0$ in the other. Add zero equations to specify a face. A straight transverse through-crossing reverses all nonzero signs. The entire path can use any fixed $b$ in (P4), even with every entry nonzero of the same sign. To pass one at a time, use a generic polygonal perturbation in the real open domain: intersections of distinct hyperplanes have codimension at least two. No imaginary conditions are needed.

For fixed $b$ let $V^0_Q$ denote the quotient value at the wall with the merged turn zero and the exterior increments $b_{S^c}$ unchanged. The leading term of a simple difference in $d_S$ is

$$
 \begin{cases}
 V^0_Q\, W_S(0,b)\,T_S,&m=0\text{ or } b_S\ne0,\\
 V^0_Q\,T_S^{m+1}/(m+1)!,&m>0,\ b_S=0 .
 \end{cases} \tag{P10}
$$

This follows by expanding the polynomial integral. It also gives the first homogeneous term of a single toggle at a multiple point in **any** background of the other signs: the restriction argument still applies formally, and all other changing terms vanish at $t^0$. In particular two different incident open chambers have different polynomial germs even for fixed $b$. Telescope by toggling each differing set once. Let $k$ be the least degree in (P10) among the toggled sets. The degree-$k$ part of the first polynomial minus the second is a sum of $\epsilon_S C_S h(S)^k$, $C_S>0$, $h=t-t^0$, over those attaining $k$, where $\epsilon_S=1$ for light in the first chamber and $-1$ otherwise. Its derivative once along a vector into the first chamber and $k-1$ times along the all-ones vector is strictly positive. This prevents cancellation as germs; special one-dimensional paths can still hide a change.

There is also a global distinction as polynomials in **all** the variables. For two chambers take the part of $b$-degree $2(D-1)$ of the difference ($D\ge1$). It is

$$
 \sum_{S\text{ differing}}\epsilon_S c d_S(t)^2
 \int_{\delta_S}\frac{(c\sum b_j^2\psi_j)^{D-1}}{(D-1)!}.
$$

With all $b_j\ne0$ the integrals are positive for $S\ne[n]$ by (P1) and positivity of the secants on each factor, and nonnegative otherwise. Differentiate in $t$ along the all-ones vector and along the difference of an interior point of the first chamber and one of the second: every differing term with positive integral contributes positively. If only $[n]$ differs, the segment between the two points crosses just that wall and (P10) applies. There are no walls for $D=0$.

#### 6. Symplectic origin of the positive changes

To realize (P9), including (P8) as the one-circle case, use one moment coordinate per cluster. The base $M$ is the product of the **smooth distinct-point loci** of the exterior and tails of the joint gluing. Over it take the product of unit circle bundles of the node smoothing lines

$$
 N_S=L_{*_S}^{\vee}\otimes L_{\bullet_S}^{\vee}.
$$

Let $u$ vary in the open box in (P9). Use the actual form (P5) on the exterior at the indicated turns. One choice on a tail is $u_SH_{\bullet_S}/c+\sum_{j\in S} b_j^2H_j$ with its own main-chamber secants. It is positive and has the required volume by (P1).

In fact each tail can instead carry an **actual form (P5)** with parameters in its stable minimal chamber. For each $S$ put $s=|S|$, $h=\sqrt{u_S/c}<1$, $\ell=h/(2s)$, take finite weights $(1+\ell)/s$, node turn $y=\ell/2$, finite imaginary turns $b_S$ and node imaginary turn $\sqrt{h^2-\ell^2+y^2}$. All proper finite subsums are below one, the full finite sum exceeds one, $y$ is smaller than any finite weight, and the area inequality is $\ell>y$. The minimal class plus the extra node term gives exactly $u_S\psi_\bullet$, in addition to the prescribed finite $b$ terms. Sufficiently near the wall one can instead take $\ell=2h/\sqrt3$, $y=\ell/2$ and zero node imaginary turn. Only the **value and class** of the formal tail in (P8) are being realized; the original displayed tail angles would violate the real area inequality.

For either choice the resulting product symplectic form $\beta(u)$ (sum of factor forms) has

$$
 [\beta(u)]-[\beta(u^0)]=\sum_{S\in J}(u_S-u_S^0)(\psi_{*_S}+\psi_{\bullet_S})|_M .
$$

Choose period-one connections $\eta_S$ of curvatures $F_S$ in these classes, i.e. $[F_S]=-c_1(N_S)$. Choose smooth base primitives

$$
 d_M\alpha(u)=\beta(u)-\beta(u^0)-\sum_S(u_S-u_S^0)F_S.
$$

These smooth choices on the open orbifolds follow from the parametric primitive construction in the open real model; all factors have at least one labelled point.

On the product circle bundle times the box use

$$
 \beta(u^0)+\sum_S d\big((u_S-u_S^0)\eta_S\big)+d\alpha(u) .
$$

It is closed; the generators contract to $-du_S$, and the restrictions at fixed $u$ descend to $\beta(u)$. These facts imply nondegeneracy: a kernel vector is tangent to a level, then vertical for the torus and finally zero. In the top power every circle direction must occur with its $du_S$; integrating the period-one fibers gives exactly the product of the reduced volumes times $\prod du_S$. Stack stabilizers are counted on common charts. This proves (P9) as a **positive symplectic volume**, with no endpoint smoothness assumption.

The Hamiltonian model lies on a separate bundle. Even when both reduced factors are actual projective surfaces in their respective moduli, the node conjugacy classes need not match, and the replacement tail need not have the original peripheral data. This is not a gluing theorem for projective structures or a twist action on an open part of the graph. Such an embedding cannot work throughout all light chambers even with all lengths off-axis: take $(0,4)$, $t=(.95,.65,.01,.01)$. Only $12$ is light, and the continued heavy volume is $c(1-\sum t_i^2+\sum b_i^2)<0$ for all sufficiently small $b$, including vectors with no zero entries. Thus the jump exceeds the available positive volume.

#### 7. The largest volume among increasing secants

For each $j$ one can choose any two real data $x,x'$ in $U$ differing only at $j$, $x'_j>x_j$, in place of $r,r^j$. One can even take a finite convex combination of such secants separately for each label. The coefficients and endpoints may depend on the lengths, but must be fixed on each moduli fiber. The same proof gives the prescribed peripheral data and a positive metric. There is a sharp bound: **the volume in (P6) is the maximum over this entire family**. Moreover positivity, even with a real analytic prescription of endpoints on $U$, does not force polynomiality.

For one secant put $\Delta=(x'_j)^2-x_j^2$. Its integration class for $H_j$ is
$$
 \mathcal C_j=\frac{X_x-X_{x'}}{\Delta}
 =c\left(\psi_j-\sum_{S\ni j} e_{jS}\delta_S\right),\qquad
 e_{jS}=\frac{d_S(x')_+^2-d_S(x)_+^2}{\Delta}\ge0.
$$
Sum only over stable rational tails of at least two labels, retaining both orientations in genus zero and adding their coefficients when considering the support of the divisor. Average these classes for a convex combination. They are nef. Indeed, on a chamber $-\partial_{x_j}X_x$ is the pullback under reduction of $2cD_j^*L(1-x)$, by differentiating the log square on a fixed weighted space (here $D_j$ denotes the marked section). This is nef by the real-weight argument in the compact cut. At walls use continuity of the derivative of the truncated squares; then integrate along the segment. Main-chamber choices also show $\psi_j$ nef. The actual $X_t$ is nef as a pullback of an ample class. Write $Y'=X_t+\sum_j b_j^2\mathcal C_j$; its volume is $\int\exp Y'$ by the real mixed identity. As $Y-Y'=c\sum_{j,S}b_j^2 e_{jS}\delta_S$, differentiating $\int\exp(Y'+s(Y-Y'))$, $0\le s\le1$, gives a nonnegative weighted sum of top powers of nef restrictions. This proves the bound. Nonnegativity follows by approximating nef classes by ample classes on the projective coarse spaces.

Equality holds if and only if every $b_j^2 e_{jS}$ vanishes. Indeed, write $E=Y-Y'$ and interpolate by $Y-zE$ from $z=0$ to $1$. If $E$ has a positive coefficient at a boundary divisor, it suffices to find one of its components on which $Y-zE$ has positive top power for some $0\le z\le1$. We use the product gluing of the two sides of a separating node.

At a generic point of such a divisor $\delta_S$, weighted reduction either retains both sides or contracts one genus-zero side carrying weights of sum at most one. Both cannot contract by the total area inequality. If neither contracts, the map is generically finite there, so $X_t$ already has positive top power on the divisor. If a side contracts, the restriction of $X_t$ comes from the retained factor with positive top power there: reduce after replacing the attaching point by the coincident labels of that total weight. This describes the morphism on the dense smooth product, hence everywhere on coarse spaces, and the retained generic component remembers the attaching point. In dimension $h$ on the contracted factor a single $b_i\ne0$ there supplies a positive top power through $\psi_i^h$, of degree one. Indeed the degree-one reduction to the minimal chamber with $i$ distinguished retains that cotangent line as the pullback of $\mathcal O(1)$. In dimension zero no increment is needed. Thus by nefness and expansion the restriction of $Y$ has positive top power except possibly if a positive-dimensional factor is contracted with every increment on it zero.

Suppose every component of $E$ is of this last kind. Choose one with the smallest number of labels on its contracted side $F$. Upon restricting $E$ to this divisor, every **other** component contributes zero or a pullback from the retained factor. In fact a compatible split on the contracted factor would split off a proper subset of $F$ of weight at most one, hence would contract that smaller side at its own generic point, contrary to minimality. The self-restriction of the chosen component is minus the sum of the node cotangent classes. Consequently the restriction of $Y-zE$ is a class on the retained factor of positive top power for small $z$, plus $z$ times a strictly positive multiple of the node cotangent class on the contracted factor. The latter has top degree one there. This proves strictness also in this case. Equivalently, for each $j$ with $b_j\ne0$ and each secant of positive weight there, its upper endpoint must satisfy $x'_j+x'_k\le1$ for all $k\ne j$. Indeed every strictly light nonsingleton containing $j$ contains a strictly light pair involving $j$, and $e_{jS}$ before averaging is positive exactly for an upper endpoint strictly light on $S$.

**A nonpolynomial prescription.** Even taking one secant per label by the same rule in every genus, the volume need not be polynomial on any neighborhood of a given datum. Use $x'=t$ and halve just $t_j$ for $x$. The family is real analytic in the parameters on each smooth curve. Take genus zero, four marks, $t=(q,3/5,1/10,1/10)$ near $q=3/5$, $b=(w,0,0,0)$ with $w\ne0$. Only the first pair is strictly light, and it is heavy at the lower endpoint for the first secant. Since the pair divisor has degree one, the volume divided by $c$ is
$$
 1-\sum_i t_i^2+(q-2/5)^2+w^2\left(1-\frac{4(q-2/5)^2}{3q^2}\right).
$$
The pole of the rational expression precludes a polynomial germ: after clearing denominators a local equality would be a polynomial identity. For endpoints and coefficients independent of the parameters, by contrast, the correction classes are constant and the volume remains polynomial on each chamber. Thus the same peripheral prescription, positive relative Goldman metric and agreement on the real cone locus do not force polynomiality. This does not obstruct the existence of a different extension with all four properties.

#### 8. Retaining any set of cusps

In (P4) we can keep any collection of the old ends as cusps, $t_j=b_j=0$ there, with the other turns in the same strip and the same strict total inequality. The anchors are unchanged. This extends the positive metric, (P6), the collision test (P7) and the wall formulas (P8)–(P9) on each such face. A wall cannot contain a cusp label because all weights are positive. This is not a prescription for a positive real geodesic length.

Indeed the cusp Schwarzian has principal coefficient $1/2$: take the limit on fixed circles from positive turns, using the convergence of real developments and their derivatives off the marks from the interior comparison and the Laurent coefficient formula. All higher poles vanish as well. Formula (P4) preserves this coefficient. At a double coefficient $1/2$ the scalar equation has a solution $z^{1/2}H$ with $H$ a holomorphic unit. A second solution divided by this one is a primitive of $1/(zH^2)$ and hence a nonzero multiple of $\log z$ plus a holomorphic function. Thus the end is genuinely parabolic, also after taking finite covers. In the affine-monodromy argument the residue contribution is $-1$ there. In the relative calculation $R(0)$ is nilpotent, so $k+\operatorname{ad}R(0)$ is still invertible for $k\ge1$ with inverse $O(1/k)$. The same proof gives (P2). Smoothness on the fixed cusp face follows by the implicit argument in the open real model. For (P1) take positive turns tending to zero at the cusps: the real forms converge pointwise by the interior comparison, and the majorant (19) in the complex cone calculation uses only bounded total area for real turns. Thus it applies also to mixed products in this limit.

For (P7) the thick and neck comparison still works. Choose the auxiliary lower weights so that each cusp is a singleton group. On that disk the lower barrier uses the fixed smaller weight, and the ratio to the cusp density tends to zero at the center, so log comparison applies. Upper bounds on the rim are ordinary disk bounds. The estimates on the colliding group itself are unchanged and no upper power bound on the cusp disk is required. In (P8)–(P9) all quotients retain the same exterior cusps. No changes in the restriction, reduction or integrability arguments are needed.

For a strict enlargement adjoining the new data to the old length domain without making a claim of continuity at a positive real geodesic, one may for instance restrict the added points by $|b_j|\le A t_j$ for a fixed $A>0$. This still allows nonempty open sets through every cone chamber and across every wall. The only old parameters in the closure of the additions within the original domain are pure cone and cusp parameters. At those points (P4) and (P5) recover the original data continuously on smooth families, by real convergence off the marks and the vanishing of the secant corrections. The chamber volume limits agree by (P6). This leaves the old spaces with positive real boundary lengths unchanged. The unrestricted strip assertion itself is an extension of the cone locus; it makes no such identification along its real geodesic edge.

**References**

- [Question] [Chen and Mullane](https://arxiv.org/abs/2603.07318v1), pp. 2–4 and 9, Problems 2.1 and 2.3, for the geometric interpretation of (14) and the extension of boundary lengths.
- [Result + Comparison] [Anagnostou, Mullane and Norbury](https://arxiv.org/abs/2310.13281v1), (11), Theorem 2.11, §2.7, (17)–(18) and Lemma 2.14, for the quotient, volume class and change under reduction. Theorem 2 and Proposition 4.1 also give the real polynomial identity used in (21).
- [Result] [Hassett](https://arxiv.org/abs/math/0205009v1), Theorems 2.1 and 4.1, Proposition 4.5, Remark 4.6, Corollary 4.7 and §6.2, for smooth weighted moduli stacks, the elementary contraction and the projective tail.
- [Method] [Schumacher and Trapani](https://arxiv.org/abs/0809.0058v3), §§2–3, especially Remark 2.4, for the dependence of conical pairings on weights strictly between zero and one.
- [Result] [Fedorchuk](https://arxiv.org/abs/1004.4938v2), Proposition 2.1, for nefness after separating the persistent nodes in a test family.
- [Method + Comparison] [Mondello](https://arxiv.org/abs/0812.1602v2), §§4–5, especially Theorem 5.2 and its proof, for developing holonomy and the relative pairing. We use the merged class to fix the twist scale.
- [Result] [Kresch and Vistoli](https://arxiv.org/abs/math/0301249v1), Theorem 2.1 with proof and Lemma 3.2, for a finite flat cover of a smooth separated quotient stack with projective coarse space by a smooth scheme and for descent of a power.
- [Result] [Patakfalvi and Xu](https://arxiv.org/abs/1503.08668v2), Theorem 1.2 and Definitions 2.2 and 2.5, applied to the family of weighted stable curves on the cover.
- [Result] [Hubbard and Koch](https://arxiv.org/abs/1301.0062v1) — §8 and Theorems 9.11, 10.1 and 13.1 for the stable plumbing charts.
- [Comparison] [Anagnostou and Norbury](https://arxiv.org/abs/2212.13701v4) — (1)–(3) and Corollary 1.2 for real volume normalization.
- [Comparison] [Bonsante and El Emam](https://arxiv.org/abs/2002.00810v1) — Proposition 4.9 and Theorem 6.7 for the representation of complex curvature minus one metrics by a pair of developing maps.
- [Comparison] [El Emam](https://arxiv.org/abs/2307.07388v3) — Theorems 3.1 and 5.7 and Proposition 5.12 on the Bers metric, holomorphic Weil–Petersson extension and Goldman form for closed surfaces.
- [Comparison] [Takhtajan and Zograf](https://arxiv.org/abs/math/0112170v1), Theorem 2 and (21), relating accessory parameters to the metric on pointed spheres with cone angles.
- [Comparison] [Takhtajan](https://arxiv.org/abs/1708.09052v3), Theorem 1 and Corollary 3, on Kawai's symplectic comparison and the real Goldman pullback for orbifold surfaces.
- [Comparison] [Allegretti and Bridgeland](https://arxiv.org/abs/1802.02505v2), Lemma 5.1, on local monodromy at regular singularities.
- [Comparison] [Bertola and Korotkin](https://arxiv.org/abs/1910.07140v3), Theorem 3.1 and Corollary 3.1, for the symplectic comparison on fixed leaves with double poles.
- [Comparison] [Klimov](https://arxiv.org/abs/2206.10578v2), Theorem 3.8, on changing the reference projective connection and the symplectic comparison.
