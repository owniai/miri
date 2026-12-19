# Proof `R-RCRJEBTC.J0`

<!-- navigation -->
[Statement](../README.md) `R-RCRJEBTC.J0` · [T-HH6IWLFU](../../../../../theory/stable-graph-volumes.md) · [Q-YRJTCJTU](../../../../../public-questions/sauvaget-class-limit.md) · [Q-DOZ4B1S9](../../../../../public-questions/general-angle-volumes.md) · [Q-WV3A65T4](../../../../../public-questions/cone-wall-crossing.md) · [Q-9G9I6NJK](../../../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-RCRJEBTC.1Y](../../I-1Y/proofs/main.md) — Compare the integral flow ideal to the graph potential and use the uniform curvature bounds (4.5)–(4.6).
<!-- /inputs -->

**Argument** Use $G,\delta,K_\Gamma$ as defined in (2.1)–(2.2), without assuming any identification with a limiting current. First consider a unit increase of a marking order. Its boundary multiplicity is a vertex potential up to a bounded error per unit of node thickness. Along each coordinate this makes the *second* differences bounded, which will remove all higher Chern characters by summation by parts.

### A flag and its evaluation divisors

Starting at zero, raise the orders one at a time to $\boldsymbol m$, finishing each coordinate before starting the next. There are $M=\sum m_i\le kK$ steps. Write $\boldsymbol m_j$ for the vector after $j$ steps, $L_j=\omega_{\log}^k(-\sum_i m_{j,i}x_i)$, and $N_j=\deg L_j$. On one smooth proper modification $f:Y\to X$, all the spaces of sections extend as a flag of subbundles

$$
E_0=f^*\mathcal H_k\supset E_1\supset\cdots\supset E_M.
$$

Indeed take the closure of the flag section over the level-$k$ mesh model at $t=\boldsymbol m/k$ and resolve it by the frame construction of (4.5). All maps are isomorphisms over smooth curves. The projective bundle of each $E_j$ maps birationally onto its incidence closure. Write

$$
S_{j,b}=k^{-2b}s_b(E_j),\qquad C_j=S_{j,1},\qquad q_j=C_{j+1}-C_j=k^{-2}c_1(E_j/E_{j+1}) .
$$

Here $s(E)=c(E)^{-1}$: on lines the coefficient recursion for $p_*\xi^{r-1+b}$ follows by multiplying $\sum_{i=0}^r c_i(E)\xi^{r-i}=0$ by $\xi^{b-1}$ and using $p_*\xi^{r-1}=1$. Here $r$ is the rank of $E$. The relation is the vanishing of the $r$th Chern class of the tautological quotient of rank $r-1$. Thus $f_*S_{M,d}=k^{-2d}\mathsf S_d$. Pullbacks of base classes are implicit. At a step raising $i$, write $u=m_{j,i}$. The first $u$ jets vanish on $E_j$ by closure. The next coefficient maps $E_j/E_{j+1}$ to $(x_i^*\omega_\pi)^u$ by log residue, and is an isomorphism over smooth curves by $N_{j+1}\ge N_0$. With $J_j$ its effective zero divisor and $\partial$ the reduced total boundary on $X$,

$$
k^2q_j=u\psi_i-[J_j],\qquad \operatorname{Supp}J_j\subset f^{-1}\partial .
$$

### The estimate over a discrete valuation ring

Take any prime over the boundary on $Y$, in an étale chart. Work over its completed discrete valuation ring with uniformizer $s$, splitting the special fiber after an unramified extension if needed. Resolve $xy=s^{\ell_e}$ by inserting a chain, so the dual graph has unit edges, $L_*:=\sum_e\ell_e=\operatorname{ord}(f^*\partial)$ in all. The model is regular and semistable; the relative dualizing frame $dx/x=-dy/y$ pulls back to the corresponding frame at each new node. Thus the inserted components have dualizing degree zero. Write $l_v$ for the degree of the current line bundle $L_j$ on a component. On original vertices it is $k(2g_v-2+n_v)-\sum_{i\mapsto v}m_{j,i}$ and on the chains it is zero. The lattice for $E_j$ is exactly $H^0(L_j)$ on this model. Indeed sections of the ambient bundle are unchanged under resolution by normality. Vanishing of the jets generically implies their vanishing over the ring, so this submodule is saturated and is determined by its generic fiber.

Use the positive graph Laplacian $\Delta z_v=\sum_{w\sim v}(z_v-z_w)$, counting branches. For a vertical twist $-\sum a_v C_v$ the degree change is $\Delta a_v$: each crossing contributes $a_v-a_w$ since the total fiber is principal. Let $z$ be the least nonnegative vector with $l+\Delta z\ge0$. Equivalently it is the maximizer in (4.2) for degrees $l$ on the unit graph, with $\min z=0$. The conditions are

$$
z\ge0,\qquad l+\Delta z\ge0,\qquad z_v(l_v+\Delta z_v)=0 .
$$

Indeed the dual is coercive after normalizing the minimum; subtracting the minimum cannot lower its value. For any other nonnegative feasible $a$, a positive maximum of $z-a$ would propagate to every neighbor by $\Delta(z-a)\le0$ there, contradicting $\min z=0$. This also handles total degree zero. On inserted chains $z$ interpolates linearly (a zero interior value forces both neighbors to vanish).

For the vertex $v_i$ of the marking we claim

$$
z_{v_i}\le\operatorname{ord}J_j\le z_{v_i}+C L_* . \tag{A}
$$

For the lower bound, remove the vertical divisor $\sum a_v C_v$ of any nonzero integral section, where $C_v$ denotes a fiber component. The residual section is nonzero on every component, so $l+\Delta a\ge0$ and $a\ge z$. Its original evaluation has order at least $a_{v_i}$.

For the upper bound twist down by $Z=\sum\lfloor z_v\rfloor C_v$ and set $F=L_j(-Z-x_i)$. Since the generic degree is at least $N_0$, $H^1(F)$ is torsion. Let $s^c$ be its least annihilating power (take $c=0$ for zero). The cokernel of evaluation of $L_j(-Z)$ at $x_i$ injects into $H^1(F)$. Hence the image contains $s^c$ times the target. Including back into $L_j$ costs exactly $\lfloor z_{v_i}\rfloor$ at the mark. We show $c\le C L_*$.

Suppose $c>0$. On the thick fiber $s^c=0$ there is a section of $W=\omega_\pi F^{-1}$ nonzero on the reduced fiber. Indeed $H^1(F|_{s^c=0})=H^1(F)/s^c$ by the restriction sequence ($H^2=0$ over the affine trait), and multiplication by $s^{c-1}$ is nonzero on it. View the thick fiber as a projective Gorenstein curve over a coefficient field $\kappa$ of the complete ring. Its dualizing sheaf is the restriction of the relative one: the intervening ring $\kappa[s]/(s^c)$ is self-dual by the coefficient pairing in degree $c-1$. Equivalently, in a projective-space embedding over this ring use local complete intersection adjunction, with $s^c=0$ contributing a trivial normal line. Curve duality (Stacks Project, Tag 0BS3) therefore makes multiplication by $s^{c-1}$ nonzero on $H^0(W|_{s^c=0})$. A section vanishing on the reduced fiber would be killed by $s^{c-1}$.

Let $a_v\le c$ be its component orders, truncated at $c$, and set $b_v=c-a_v$, so $\max b=c$. Where $b_v>0$, removing these orders gives a nonzero section on the normalization of $C_v$ of degree $\deg_v W+\Delta a_v$. Indeed let $A=\sum a_v C_v$ and let $C$ be the reduced fiber. Every local lift to $W$ vanishes along $A$ by the codimension-one criterion on the regular surface. The lifts thus define a section of $W(-A)/W(-cC)$, which restricts to $W(-A)|_{C_v}$ whenever $a_v<c$, nonzero generically there. Pulling back to the normalization also handles self-nodes. Hence

$$
\Delta b_v\le\deg_v W\le\deg_v\omega_\pi+\mathbf1_{v=v_i}+\Delta\{z\}_v\qquad (b_v>0),
$$

where $\{z\}=z-\lfloor z\rfloor$. Since $\deg W<0$, summing shows some $b_v=0$. Across any positive superlevel cut of $b-\{z\}$ the sum of outgoing drops is at most $1+\sum_v(\deg_v\omega_\pi)_+$, independent of the inserted chains. Each drop is nonnegative. Following a simple path from a maximum to a nonpositive vertex bounds $c-1$ by this constant times $L_*$. This proves (A).

### First and second differences

For any function $h$ with a nonpositive vertex, if $\Delta h_v\le B_v$ on $h_v>0$, then an oriented drop $h_v-h_w>0$ with $h_v>0$ is bounded by $\sum (B_v)_+$. Sum over $\{h\ge h_v\}$ to see this. The same cut argument gives $0\le z_v\le C k L_*$ using $\Delta z_v=-l_v$ where $z_v>0$. After the step, $l'=l-\epsilon_{v_i}$ and the new least solution $z'$ satisfies $z'\ge z$. On $z'>z$ we have $\Delta(z'-z)\le\epsilon_{v_i}$, so $0\le z'-z\le L_*$ by cuts, since $\min z'=0$. Thus coefficientwise on $Y$,

$$
0\le J_j\le C k f^*\partial,\qquad
-C f^*\partial\le J_{j+1}-J_j\le C f^*\partial
\quad\text{within a single coordinate block}. \tag{B}
$$

If $P(l)$ is the *value* of the dual maximum, testing the two optimizers against one another gives $z_{v_i}\le P(l')-P(l)\le z'_{v_i}$. Initially $P=0$. Finally $P=k^2\mathcal F_\Gamma(\ell)$ by chain interpolation and homogeneity. Consequently (A) and (4.4) give

$$
-C k^{-1} f^*\partial\le k^{-2}\sum_j J_j-Z_k\le C k^{-1} f^*\partial . \tag{C}
$$

Here $Z_k$ is the scaled monomial divisor; its coefficient at this prime is $F_k(\ell)$. The estimates include $V=0$ because (4.4) uses bounded flows, not a positive lower bound on the total mass.

### Uniform intersection bounds

All estimates below are for a fixed number of factors, at most $D$, on the common model. Let $H$ be a fixed Kähler form on $X$. Relative Riemann–Roch applied to $\omega_{\log}^k$ gives, with smooth representatives on $X$,

$$
C_0=-\kappa_1/2+O(k^{-1}),\qquad
k^{-2b}\operatorname{ch}_b(\mathcal H_k)=O(k^{1-b})\quad(b\ge1).
$$

Indeed the Todd factor is fixed, the log line enters by its exponential, and $H^1$ vanishes on every fiber by stability and duality. For the relative Riemann–Roch calculation one can pull back to the bundle of generating tuples of the sections of a sufficiently high fixed log power. This open in a vector bundle is a scheme: a tuple embeds the pointed curve in a fixed projective space by the complete system, with the isomorphism of the hyperplane and log power recorded, so use the pointed Hilbert scheme and the isomorphism torsor. The complement has arbitrarily high codimension as the tuple grows. Homotopy invariance and localization give injective pullback in the required degrees. The pulled-back curve is projective and local complete intersection, so apply Edidin–Graham, Theorem 3.1(b)–(d), for the trivial group. The base is smooth and the total space embeds in the relative projective space over it: the morphism is a flat base change of the nodal universal family. The relative Todd factor accounts for the nodes and is independent of $k$. All errors here and below from base polynomials have smooth representatives in a fixed finite span. Summing $u\psi_i$ over the steps gives $\sum_i\binom{m_i}{2}\psi_i$. Thus by (C)

$$
C_M=-\delta(\boldsymbol m/k)-[Z_k]+O(k^{-1}) \tag{D}
$$

where the error is a base error plus a signed divisor bounded on both sides by $C f^*\partial/k$.

To take powers in (D) we need a bound for products containing a single signed error. On $\mathbb P\mathcal H_k$, $\xi+A k H$ has a smooth semipositive representative with $A$ fixed. To see this, near a stable curve take finitely many holomorphic relative coordinate disks away from the nodes and marks whose smaller disks cover the complement of collars and marked disks, including their rims. Shrink the base so they still do so. In local log frames take the sum of the squared $L^2$ norms of section coefficients on the larger disks. This is a positive Hermitian norm squared, and its logarithm is plurisubharmonic by holomorphic evaluation into a fixed Hilbert space. Its $k$th root is comparable, with uniform constants, to the $k$th root of the squared supremum in a fixed smooth log metric. Use the submean inequality on the smaller disks and the maximum principle on the omitted annuli and disks in the frames $dx/x=-dy/y$ and $dz/z$; on a nodal fiber apply it on the two branches. Fixed changes of frame cost at most a constant after taking roots. Apply (4.6) to the logarithms divided by $k$ with parameter $k$. The glued expression is again the log of a Hermitian norm squared divided by $k$, with complex Hessian at least $-AH$. Here the cutoffs depend only on the base; changing a local lift of a projective line adds the same pluriharmonic term to every weight. The resulting form descends and restricts to every $\mathbb P E_j$.

Write $r_j=\operatorname{rank}E_j$ and $p_j:\mathbb P E_j\to Y$. The classes

$$
T_{j,b}=k^{-2b}p_{j*}(\xi+A k H)^{r_j-1+b}
$$

have smooth positive representatives (fiber integrals of semipositive powers). Each is a bounded linear combination of $H^{b-a}S_{j,a}$ for $0\le a\le b$, and conversely: the coefficients are $\binom{r_j-1+b}{b-a}(\pm A/k)^{b-a}$, with $r_j=O(k)$. In particular $C_j+A' H$ is semipositive for fixed $A'$ large enough. Also $-[Z_k]+A'H$ is semipositive by (4.5). Both classes are bounded above by $A''H$ in the following sense: the difference is the sum of a semipositive class and an effective divisor. For $C_j$ use $C_0$ and the partial sum of $(u\psi_i-[J_j])/k^2$, and for $-[Z_k]$ use effectivity.

We claim $\int_Y T_{j,b}H^{D-b}=O(1)$ uniformly. It holds for $b=0$. By induction it suffices to bound $\int_Y S_{j,b}H^{D-b}$. At $j=0$ this follows from Riemann–Roch. At each step

$$
S_{j+1,b}-S_{j,b}=q_j S_{j,b-1}
$$

by $c(E_{j+1})^{-1}=c(E_j)^{-1}(1+k^2q_j)$. Expand $S_{j,b-1}$ in the lower $T$'s. The smooth part of $q_j$ costs $O(1/k)H$ in either direction. For $J_j/k^2$ use (B) against the positive factors and replace $f^*\partial$ in the resulting integral by a fixed smooth representative bounded by a multiple of $H$. Thus the cost is $O(1/k)$ per step and there are $O(k)$ steps.

It follows that a product of any of the $C_j$, $-[Z_k]$, fixed bounded smooth base classes, and at most one $S_{j,b}$ has bounded pairing with every fixed smooth closed base test of complementary degree. Expand into the positive representatives just described and replace their divisor factors successively by the upper bounds $A''H$. For a general smooth test first bound its relevant bidegree in both directions by a multiple of the corresponding power of $H$ against positive products, using compactness on the base. All positive forms used here are sums or fiber integrals of products of semipositive $(1,1)$ forms, so these comparisons also hold after restriction to a divisor. The same bounds hold with one additional signed divisor of size at most $\epsilon f^*\partial$, at cost $O(\epsilon)$, by effectivity before replacing the boundary by a smooth class. In particular **one** factor $q_j$ costs $O(1/k)$, and **one** factor $q_{j+1}-q_j$ within a block costs $O(1/k^2)$. Further $q$'s may always be expanded as differences of $C$'s at bounded cost. No product inequality between two signed errors is needed.

### Cancellation of the higher characters

Let $B_a=(-1)^a a!\,k^{-2a}\operatorname{ch}_a(E_M)$, so $B_1=C_M$. For $a\ge2$,

$$
B_a=(-1)^a a!\,k^{-2a}\operatorname{ch}_a(\mathcal H_k)+(-1)^{a-1}\sum_{j=0}^{M-1}q_j^a .
$$

Pair with $S_{M,b}C_M^h$ and a fixed smooth closed base test. The first term costs $O(1/k)$. In each nonempty coordinate block $u\le j<v$, sum by parts:

$$
\sum_{j=u}^{v-1}q_j^a
=C_v q_{v-1}^{a-1}-C_u q_u^{a-1}
+\sum_{j=u+1}^{v-1}C_j(q_{j-1}^{a-1}-q_j^{a-1}).
$$

Each endpoint has at least one $q$ and each interior difference contains $q_{j-1}-q_j$. By the preceding bounds the total is $O(1/k)$, since there are at most $n$ blocks. Newton's identity for the inverse Chern series is

$$
d S_{M,d}=\sum_{a=1}^d B_a S_{M,d-a} .
$$

Discarding $a\ge2$ in these pairings and iterating with one more factor $C_M$ at each step gives

$$
f_* S_{M,d}=f_*(C_M^d/d!)+O(1/k)
=\frac{(-1)^d}{d!} f_*\big(\delta(\boldsymbol m/k)+[Z_k]\big)^d+O(1/k) .
$$

For the second equality factor the difference of powers and use (D) only once. Finitely many closed tests suffice by duality. Push forward first to the mesh model by the projection formula. It remains to evaluate the pushforward of the exponential there.

### From the mesh to stable graphs
Write $\overline B=X$. On any smooth projective principalization $f_a:Y_a\to\overline B$ let $Z_a$ be the divisor of (4.3) divided by $2a^2$. We show directly, uniformly for $V\ge0$, that

$$
f_{a*}\exp(f_a^*\delta+[Z_a])=G(t)+O(1/a)
$$

in cohomology.

**One cone.** Write $c=2a^2$. In $q>0$ node coordinates let $I=(s^u:u\in U)$ be (4.3) with the finite generators of the flow bound and set $P=\operatorname{conv}(U/c)+\mathbb R_+^q$. Use the ordinary blowup of $I$: every principalization factors through it, and the divisor of the ideal pulls back, so the projection formula gives the same pushforward. On the coordinate chart of the Artin fan let $X_i$ be the first Chern classes of the coordinate normal lines. We claim that the series for the pushforward of $\exp(-[Z_a])$ is the Taylor expansion of

$$
 A(X)=\left(\prod_i X_i\right)\int_P e^{-x\cdot X}\,\mathrm dx,\qquad X_i>0 . \tag{5.1}
$$

Take an integer $h$ larger than the degree to be computed. Test on $Y=(\mathbb P^h)^q$, each coordinate section now cutting out a hyperplane of class $H_i$ in its own factor. This is a smooth pullback from $[\mathbb A^q/\mathbb G_m^q]$: on the frame torsor the distinguished coordinates are projections from products of punctured affine spaces. Blowup commutes with flat base change, and substitution $X_i=H_i$ detects all coefficients in the required degrees.

Let $B_I$ denote the divisor of the ideal on this blowup, and choose integers $d_i>\max_{u\in U}u_i$. Put $L_i=d_i/c$, $r=qh$. The degree computation is

$$
 \int_{\operatorname{Bl}_IY}\frac{(\sum L_iH_i-B_I/c)^r}{r!}
 =\int_{P\cap[0,L]}\prod_i\frac{(L_i-x_i)^{h-1}}{(h-1)!}\,\mathrm dx .
$$

Indeed, monomials of multidegree $d$ divisible by a generator give a projective embedding of the blowup. Write the chosen monomial as $s^uR$ and use one variable dividing $R$ in each block as affine denominator. The inverse image of this target chart is the $s^u$-chart of the ordinary blowup localized at $R$. Varying a free factor recovers also the inverses of the factors of $R$, so the ratios generate the entire chart ring. The degree divided by $r!$ is the leading coefficient of the homogeneous coordinate Hilbert polynomial (successive general hyperplane sections take finite differences).

In degree $l$ count distinct products of $l$ such monomials. For exponents $j_i$ of the distinguished coordinates the condition is $j\le ld$ and $j\ge u_1+\cdots+u_l$ for generators $u_b\in U$. This suffices since the remaining factors in each block can be distributed arbitrarily to fill the $l$ prescribed degrees. Each such $j$ has multiplicity $\prod_i\binom{ld_i-j_i+h-1}{h-1}$. After scaling by $cl$, these indices lie in $P\cap[0,L]$ and include all grid points there except possibly within $O(1/l)$ of the boundary: round the generator multiplicities of a convex combination to integers summing to $l$, changing each exponent by a bounded amount. For the lattice count, fix $I,c,d$ first and round a convex representation below $(j-C\mathbf1)/(cl)$ whenever this point belongs to $P$, with $C$ dominating the unscaled rounding errors. No uniformity in $a$ is used in this Hilbert limit. Thus division by $(cl)^r$ and Riemann summation give the displayed integral.

This is also the coefficient of $\prod X_i^h$ in $e^{L\cdot X}A(X)$. Cut the integral at $L_i$ in every coordinate. Beyond that bound membership no longer depends on $x_i$; the whole tail factor $X_i\int_{L_i}^\infty e^{(L_i-x_i)X_i}\,\mathrm dx_i$ equals one. This proves analyticity at zero and shows that only the bounded box contributes to this coefficient. Varying all $d_i$ independently compares polynomials in $L$: the coefficient of $\prod L_i^{h-\beta_i}/(h-\beta_i)!$ recovers the coefficient of $X^\beta$ on both sides. This proves (5.1), including its face restrictions, since setting $X_i=0$ keeps precisely the tail, i.e. the projection forgetting $i$.

**From cones to strata.** Let $H_{a,S}$ indicate membership in the projection of $P$ onto coordinates $S\subseteq E$. These projections are precisely the contracted models by (4.3). Extract the terms containing every variable by subtracting the proper faces in (5.1), using $\int_0^\infty X_e e^{-x_e X_e}\,\mathrm dx_e=1$ for each missing coordinate. To switch to $\exp(+[Z_a])$ replace $X$ by $-X$ in the resulting Taylor series. The full-support part becomes

$$
\left(\prod_{e\in E}X_e\right)\int_{\mathbb R_+^E}e^{x\cdot X}
\sum_{S\subseteq E}(-1)^{|S|}H_{a,S}(x)\,\mathrm dx . \tag{5.2}
$$

The alternating sum vanishes off a fixed box since all minimal generators are uniformly bounded after scaling. Thus the sign change needs no divergent integral.

These are computations on the Artin fan, not an assertion of étale descent for Chow classes on $\overline B$. The monomial ideals and their ordinary blowups agree on faces and under graph automorphisms. Proper pushforward on the fan pulls back by the smooth map from the normal-crossing pair. On the fan the chart calculation suffices by Holmes et al., Lemma 55. Each monomial has a unique support, hence comes from exactly one face before identifying isomorphic faces. By their Lemma 54 and Proposition 57 the factor $\prod_e X_e$ supplies the stratum and the remaining polynomial is evaluated on $-\psi_{e'}-\psi_{e''}$. More explicitly, for $A=\operatorname{Aut}\Gamma$ and $A_0$ its kernel on edges, the monodromy torsor uses the gluing source modulo $A_0$. An invariant polynomial counted once needs division by $|A/A_0|$ on that torsor and by $|A_0|$ on passing to the labelled source. This gives $\zeta_{\Gamma*}/|A|$, including at self-intersections.

**Error.** The feasible set defining $H_E$ is closed, convex and upward closed: bound the flows by cycle cancellation and interpolate them using convexity of the square. Its minimum against $\ell\ge0$ is $\mathcal F_\Gamma(\ell)$; that of $P$ is $F_a(\ell)$. By (4.4) adding $C\mathbf1/a$ to either set puts it inside the other, since separating normals for upward sets can be taken nonnegative. The same holds after projection. On each line parallel to $\mathbf1$ the two indicators therefore differ on an interval of length $O(1/a)$ in the common box. Integration there gives an $O(1/a)$ error for every required moment in (5.2), including when $V=0$. Sum over graphs and use the projection formula for $e^\delta$. This proves the mesh estimate.

Take $a=k$ to finish the comparison. To compare two angle vectors on the closed simplex put $u=\|t-t'\|_1$. Cancel cycles in a feasible flow, change the nonnegative final masses to the new total at cost at most $u$ in $\ell^1$, and route the remaining discrepancy along a spanning tree. Each edge flow changes by at most $2u$ before a final cycle cancellation, which only decreases absolute values. Both reduced flows are bounded by $K$, the maximum total positive degree. Thus translating by $2Ku\mathbf 1$ takes each feasible capacity set into the corresponding set for $t'$, and conversely. The common-box argument of (5.2) gives Lipschitz continuity of the moments, including at total zero.

For example start at $m_i=\max(1,\lceil kt_i\rceil)$. If necessary subtract units, never going below one, until $N\ge2g+1$. For $kK\ge n+2g+1$ this is possible and costs at most $n+2g+1$ subtractions. This gives a finite-area repair on the entire domain. It changes the prescribed orders near zero area and at cusps; the unmodified ceiling is covered wherever it already meets the hypotheses.

### A marking approaching one turn

Write $X^+=\overline{\mathcal M}_{g,n+1}$, let $y$ be the last section and $c$ the stabilization of the universal family after forgetting $y$. Before any base modification one has $\omega_{\log}^+(-y)=c^*\omega_{\log}$, with base change understood. In codimension one the exceptional term of the relative canonical divisor cancels the correction to the old marking at a collision. Contracted bridges lie over a two-node locus and supply no divisor. The identity extends by normality. Multiplication by the canonical section of $\mathcal O(ky)$ thus embeds the old ambient bundle pulled back by $F$ as a subbundle of the new one: each old component is retained birationally.

At last log order $k+1$ this inclusion gives a proper map from the new incidence closure to the old one, preserving the tautological line. Indeed the ordinary lines lie in the projective subbundle and map to the old incidence space, both closed conditions. Over a generic old line the extra marking selects one of the $N$ zeros of a section of $L$ away from the old marks. These zeros are simple: $N\ge N_0+1$ gives a base-point-free system of positive degree on a smooth curve, and a general hyperplane cuts it transversely away from the finitely many critical points of the associated map. The complement of the smooth-curve locus in the new closure has smaller dimension and cannot dominate the old closure of the same dimension. The map has stack degree $N$, counted after an étale base change. The hyperplane exponents agree since the new residual degree is $N-1$, proving the Chow identity by projection.

Now use $m_i=\lfloor kt_i\rfloor$, $V>0$ and $k$ large, so $N\ge N_0+1$. Do the new marking last in the flag on $X^+$ and write $C(u)$ for $C_j$ at last order $u$, $0\le u\le k+1$, and $q(u)=C(u+1)-C(u)$. Work on a common smooth modification dominating the new flag, the pullback of the old model $Y$ and the endpoint mesh models. Flag maps agreeing on the dense open agree on a common resolution, and the pairing estimates persist by projection. Denote the map to $Y$ by $p$. By the ambient inclusion, at order $k$ the subbundle is precisely the pullback of the old final subbundle by closure. Thus $C(k)=p^*C_{\rm old}$. In particular $p_*C(k)^d=0$ and $p_*q(k)=N/k^2$ by the degree-one Chow identity: this last pushforward is a scalar, unchanged by pushing $Y$ down to $X$.

To justify differentiation in the limit, put $j=\lfloor kh\rfloor\ge1$, $x=j/k$ and $W_j=C(k)-C(k-j)$. In pairings with boundedly many $C(u)$ factors and the fixed test, $W_j$ costs $O(x)$ and $W_j-jq(k)$ costs $O(x^2)$ by the adjacent differences. Squaring the latter estimate as a divisor inequality would not be justified. Instead put $l=\lceil\sqrt{jk}\rceil$. Then $W_j-(j/l)W_l$ costs $O(jl/k^2)$ by the same differences. Multiply this error by $W_j$ expanded as the difference of two $C$'s. In the remaining $(j/l)W_lW_j$ expand $W_l$ instead. Thus two factors $W_j$ together cost $O(x^{3/2})$; any further factors are differences of $C$'s. All constants are independent of the flag length. It follows that

$$
 \frac{C(k-j)^d}{d!}=\frac{C(k)^d}{d!}-j q(k)\frac{C(k)^{d-1}}{(d-1)!}+O(x^{3/2})
$$

in pairings with fixed smooth closed tests pulled back from $X$. Push down first by $p$, using $jN/k^2=x(V+O(1/k))$. The two powers divided by their factorials on the new and old models give $(-1)^d G^+_d$ and $(-1)^{d-1}G_{d-1}$ respectively after pushforward to their stable bases, up to $O(1/k)$ by the power comparison and mesh evaluation above. Let $k\to\infty$ at fixed $h$ and use continuity. This proves (5.3), with the sign coming from the decrease of the last order.

**References**

- [Question] [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — Claim 1.3, p. 3; rational pairs in §3.1, p. 10, and the floor extension in Lemma 4.1, p. 15: the uniformity question, distinguished here from unrestricted rounding.
- [Result] [The Stacks Project, Tag 0BS3](https://stacks.math.columbia.edu/tag/0BS3) — duality (3) for a proper, equidimensional Cohen–Macaulay curve over a field, applied on the nonreduced fiber to a line bundle and its multiplication endomorphisms.
- [Result] [The Stacks Project, Tag 0BR0](https://stacks.math.columbia.edu/tag/0BR0) — the determinant of the normal bundle in adjunction for a regular immersion; use the projective-space embedding of the thick fiber.
- [Result] [Bierstone and Milman, Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant](https://arxiv.org/abs/alg-geom/9508005v2) — Theorem 1.6 and the universality statement on p. 11: the common resolution of the flag graph and mesh model.
- [Result] [Edidin and Graham, Riemann–Roch for equivariant Chow groups](https://arxiv.org/abs/math/9905081v2) — Theorem 3.1(b)–(d), p. 13, Riemann–Roch with the trivial group, applied to the log powers on the universal curve after pullback to the space of generating tuples.
- [Result] [Holmes, Molcho, Pandharipande, Pixton and Schmitt, Logarithmic double ramification cycles](https://arxiv.org/abs/2207.06778v3) — Lemmas 54–55 and Proposition 57, pp. 66, 69, 72: pass from the local piecewise polynomials on the Artin fan to normal classes and stratum pushforwards.
