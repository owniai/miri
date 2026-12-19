# Proof `R-IBQBQISX`

<!-- navigation -->
[Statement](../README.md) `R-IBQBQISX` · [Q-5P7KHGN6](../../../public-questions/henselian-local-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Write $\mathbf X=(x_1,x_2,y_1,y_2,z)$, $\mathfrak m=(\mathbf X)S$ and $\operatorname{ord}_0=\operatorname{ord}_{\mathfrak m}$. For a reference $p_0$ on $B=R$ or $S$ put

$$
L_{p_0}(u)=\frac{5S(p_0;u)}{A_B(p_0)}.
$$

We will construct $p'$ on the regular cover with $p=p'|_R$ so that $L_p(w)<A_R(w)$ for every competitor, but $\sup_w L_p(w)/A_R(w)=1$. Restrictions of valuations always retain their scale.

The two copies of the irreducible representation give a family of $G$-stable planes $ax+by=0$ in the four $x,y$ coordinates, with $z$ free on the cover. Their ordinary orders will approach the bound. To rule out equality even for valuations with nonclosed centre, we compare the same filtration at the closed point and at the generic point of a centre upstairs. A length estimate for Taylor expansions forces an equality centre to be regular and $G$-stable. Its linear equations must then include either $z$ or both equations of one of the planes. The reference will impose a strict loss for each such direction, including arbitrary higher-order changes of its equations.

**1. The quotient and domination on the cover.** The fibre of the finite quotient over the image of the origin has only the origin as a point. Base change to the henselization at the image therefore gives a single henselian local factor, namely $S$. Taking invariants commutes with this flat base change, so the henselized quotient ring is $R=S^G$. The fraction fields form a Galois extension of degree $D=|G|=8$. No nonidentity element has eigenvalue one on the two-dimensional representation. Thus the quotient map $\pi$ is étale in codimension one. The coordinate volume form is invariant, descends on the free locus and extends reflexively as a generator of the canonical sheaf. Hence $K_R$ is Cartier and $K_S=\pi^*K_R$.

Both rings are excellent normal local domains. On either base and its finite type birational models, the codimension of a point plus the transcendence degree of its residue field over $k$ is five. This follows on the base from the ind-étale description of henselization and on the models from the dimension formula. In particular, a nontrivial centred valuation with four algebraically independent residues is a positive multiple of a divisorial order. Indeed, take the normalized graph closure of the rational map to $(\mathbb P^1)^4$ given by four functions of value zero with these residues. The centre there has codimension at most one, and cannot be the generic point. The valuation dominates the resulting discrete valuation ring, so is a multiple of its order.

A divisorial valuation upstairs restricts to a divisorial valuation downstairs by this criterion, since residue field extensions of valuations in a finite field extension are finite. Conversely, normalize a model displaying a downstairs divisor $F$ in $\operatorname{Frac}S$ and take a divisor $E$ above it. For ramification index $e$ the different has order $e-1$ in characteristic zero. Comparing canonical divisors gives

$$
A_S(E)=eA_R(F)=A_R(\operatorname{ord}_E|_R).
$$

This applies also to an upstairs divisor by using the model of its restriction. It proves that the quotient is klt, by the same argument before henselization. The two directions of comparison give $\operatorname{lct}_S(IS)=\operatorname{lct}_R(I)$ for every nonzero proper ideal $I$ of $R$, by taking the infimum of discrepancy divided by order over divisors.

For real valuations we use the supremum of retraction discrepancies on projective log smooth models, as in Kim's §2.1. A retraction has discrepancy $\sum_E u(E)A_B(E)$, where $u(E)$ is the value of a local equation at the centre, zero for a component not through it. Principalizing finitely many ideals and marking their supports recovers each $u(I)$ exactly as $\sum_E u(E)\operatorname{ord}_E(I)$. In particular $u(I)\operatorname{lct}_B(I)\le A_B(u)$, and nontrivial valuations have positive discrepancy. The threshold of a single ideal is computed on a log resolution. All resolutions here concern finite data: one can descend the data to a common pointed étale neighbourhood, resolve in characteristic zero and pull back.

On a fixed model, $u(E)$ is continuous for pointwise convergence on functions. Choose a sufficiently ample divisor $H$ so that $\mathcal O(H-E)$ and $\mathcal O(H)$ are relatively generated. In a common rational trivialization, the difference of the values of their modules of sections is $u(E)$, and each value is a minimum over finitely many rational functions. The supremum defining $A_B$ is therefore lower semicontinuous.

**Derivative bounds.** Take $0\ne h\in S$ and $u=s\operatorname{ord}_E$ on the cover. At the model DVR the module of differentials over $k$ is finite of rank five, by the ind-étale description of the base and finite type of the model over it. For a uniformizer $t$, the cotangent sequence and Nakayama's lemma give generators $dt$ and the differentials of lifts of four elements of a residue transcendence basis. By rank these form a basis. Replacing $dt$ by $d\log t$ gives the logarithmic frame and adds one to the order of the ordinary Jacobian. Each coefficient of $dh$ in this frame has value at least $u(h)$, by writing $h$ as a power of $t$ times a unit. The determinant of the five coordinate differentials in this frame has value $A_S(u)$. Replacing row $i$ by $dh$ multiplies the determinant by $\partial_i h$, so

$$
u(\partial_i h)\ge u(h)+\sum_{j\ne i}u(\mathbf X_j)-A_S(u).
$$

The coordinate derivatives extend to $S$ by étaleness. Resolving the nonzero functions in the inequality together and summing with the retraction weights proves it for any finite-discrepancy $u$. Differentiate a lowest-degree term of $h$ down to a unit. In characteristic zero this gives

$$
u(h)\le \big(A_S(u)-4u(\mathfrak m)\big)\operatorname{ord}_0 h
\le A_S(u)\operatorname{ord}_0 h.\qquad (1)
$$

If $P$ is the centre prime, we also have $u(h)\le A_S(u)\operatorname{ord}_{PS_P} h$. Indeed, for $c=\operatorname{ht}P$ the conormal sequence at $P$ has middle and right terms of dimensions $5$ and $5-c$ over $\kappa(P)$, and $S_P$ is regular. Thus the differentials of $c$ normal parameters are independent in $\Omega_{S/k}\otimes_S\kappa(P)$. The initial form of a function of order $l$ in these parameters remains nonzero as the degree $l$ term in the coordinate Taylor expansion at $P$. Some derivative of order $l$ is therefore outside $P$. Iterate the derivative inequality dropping the sum; denominators outside $P$ have value zero.

**Dominating a competitor.** Let $w$ be any competitor downstairs, $A=A_R(w)$ and $I_j=\mathfrak a_j(w)S$ for integers $j\ge1$. These ideals are nonzero and proper, and $j\operatorname{lct}_S(I_j)\le A$. Take a divisorial valuation $u_n$ computing the threshold of $I_{n!}$, scaled to discrepancy one. For $j\mid n!$ we have

$$
I_j^{n!/j}\subseteq I_{n!},\qquad u_n(I_j)\ge\frac{j}{n!}u_n(I_{n!})\ge\frac jA.
$$

By (1), $u_n(h)\in[0,\operatorname{ord}_0 h]$ for every nonzero $h\in S$. Take a convergent subnet in the product of these intervals and multiply the limit by $A$ to get $v$. The valuation identities and inequalities pass to the limit and give a valuation on $\operatorname{Frac}S$. Finite generation gives $v(I_j)\ge j$ for every $j$, so $v$ is nontrivial, and $A_S(v)\le A$ by lower semicontinuity. Apply the ideal bounds to $h^l$ with $j=\lfloor l w(h)\rfloor$ when positive, and let $l$ tend to infinity. This yields

$$
w(h)\le v(h)\le A\operatorname{ord}_0 h\qquad(0\ne h\in R).\qquad (2)
$$

Only domination on the ring is asserted. Every conjugate $(gv)(h)=v(g^{-1}h)$ satisfies the same domination.

**2. Jump sums and the finite quotient.** For now suppose $p'$ is $G$-invariant, $p'$ and $p=p'|_R$ have finite discrepancy and closed centre, and on $S$ we have

$$
p'(\mathfrak m)=1,\qquad \operatorname{ord}_0\le p'\le C\operatorname{ord}_0,
\qquad C=21/20,\qquad C^4<2.\qquad (A)
$$

We construct this reference in Step 6. For $(B,p_0)=(S,p')$ or $(R,p)$, use valuation ideals in $B$ and put

$$
\begin{aligned}
\mathcal Q_q^B&=B/\mathfrak a_q(p_0),& N_q^B&=\dim_k\mathcal Q_q^B,\\
M_u^B(q,b)&=\dim_k\operatorname{im}\big(\mathfrak a_b(u)\to\mathcal Q_q^B\big),&
W_q^B(u)&=\int_0^\infty M_u^B(q,b)\,db.
\end{aligned}
$$

The quotient is zero for $q\le0$; omitted superscripts mean $S$. The jump sum $W_q^B(u)$ is the supremum of $\sum_i u(h_i)$ over lifts of bases of the quotient. At each threshold the independent columns above it are at most the dimension of the image. Conversely, for any finite partition of a bounded interval starting at zero, extend bases of the image spaces from the highest threshold down, using actual lifts at each step. This realizes at least the lower sum, without requiring the endpoints of jumps to be attained.

**Limits.** For fixed $t\ge0$ take the graded families $J_i=\mathfrak a_{it}(u)$ and $I_i=J_i\cap\mathfrak a_i(p_0)$. Embed both rings in $\widehat S=k[[\mathbf X]]$. For $f\ne0$ let $\beta(f)$ be the first exponent in degree-lexicographic order. Then $\beta(fg)=\beta(f)+\beta(g)$ and $|\beta(f)|=\operatorname{ord}_0 f$, using the order on the cover even for $B=R$. A sufficiently high power of any element of positive $u$-value gives some $0\ne h\in I_1$ since $p_0$ has closed centre. Fix an integer $L\ge\max(1,|\beta(h)|)$. For $F=I,J$ put

$$
\Gamma(F)=\{(\beta(f),i):i\ge 0,\ 0\ne f\in F_i,\ |\beta(f)|\le Li\}.
$$

Each is an additive semigroup. Its closed cone meets height zero only at the origin, and $(\beta(h),1)$ gives degree index one. By the Kaveh–Khovanskii counting theorem, the number of elements at height $i$ divided by $i^5$ converges: the compact unit slice has dimension at most five, and the limit is zero if its dimension is smaller. Row reduction in the monomial basis through total degree $Li$ identifies that number with the dimension of the truncated image of $F_i$. The two truncation kernels coincide, since $f\in J_i$ of order greater than $Li$ satisfies $p_0(f)\ge i$ by (A). Subtracting the counts proves convergence of $M_u^B(i,it)/i^5=\ell_B(J_i/I_i)/i^5$ without requiring $J_i$ to be primary.

At $t=0$ this yields $\operatorname{vol}(p_0)=\lim_m 5!N_m^B/m^5$ at integer scales. For $m\le q\le m+1$ the kernel of $\mathcal Q_{m+1}^B\to\mathcal Q_m^B$ has dimension $\Delta_m=N_{m+1}^B-N_m^B=o(m^5)$, so

$$
M_u^B(m+1,(m+1)t)-\Delta_m\le M_u^B(q,qt)\le M_u^B(m,mt)+\Delta_m.
$$

Thus the real-scale limsup $V_{p_0}(u,t)$ in the claim is the same limit multiplied by $5!$. By (1), (2) and (A), $u\le A_B(u)p_0$ on $B$. Hence the normalized integrands vanish for $t\ge A_B(u)$ and are bounded by $5!N_m^B/m^5$. Changing variables $b=mt$ in the jump sum and applying dominated convergence gives

$$
L_{p_0}(u)=\frac{6}{\operatorname{vol}(p_0)}\int_0^\infty V_{p_0}(u,t)\,dt
=\frac{6\cdot5!}{\operatorname{vol}(p_0)}\lim_{m\to\infty}\frac{W_m^B(u)}{m^6}.\qquad (3)
$$

Positivity of both reference volumes is proved below. If $0<u(h)<\infty$ for $h\in B$, multiplication by $h^a$, $a=\lceil mt/u(h)\rceil$, has image in the level $mt$ and rank $N_{m-ap_0(h)}^B$, by the valuation property of $p_0$. Thus

$$
V_{p_0}(u,t)\ge\operatorname{vol}(p_0)\big(1-tp_0(h)/u(h)\big)_+^5,
$$

where the subscript denotes positive part. This proves positivity of $S(p_0;u)$. In particular, an unbounded ratio $u(h)/p_0(h)$ on the nonzero elements of the maximal ideal would give full relative volume at every $t$ and infinite $S$. Infinite discrepancy with finite $S$ cannot minimize, and $\infty/\infty$ is not a ratio.

We use the following sums on the cover, obtained by summing the fifth-degree leading term of $N_q$:

$$
C_m=\sum_{j\ge1}N_{m-j}\sim\frac{\operatorname{vol}(p')}{6\cdot5!}m^6,
\qquad \frac{\sum_{j\ge1}N_{m-js}}{C_m}\longrightarrow\frac1s\quad(s>0).
$$

In particular $W_m(u)/C_m\to L_{p'}(u)$. Fixed shifts of the scale in (3) do not change the limit, by monotonicity in the scale.

**Comparing columns.** Choose $b_1,\ldots,b_D\in S$ forming a basis of $\operatorname{Frac}S$ over $\operatorname{Frac}R$. The conjugate matrix $(g b_i)_{g,i}$ is invertible. Clear its inverse's denominators into $S$ by some $0\ne a\in R$, using a norm if necessary. For $h=\sum_i b_i h_i\in S$ with $h_i\in\operatorname{Frac}R$, the elements $ah_i$ are $S$-linear combinations of the $gh$, so belong to $S\cap\operatorname{Frac}R=R$ and satisfy $p(ah_i)\ge p'(h)$. The same argument works for any invariant valuation upstairs. With $\gamma=p(a)$ this gives

$$
D N^R_{m-\gamma}\le N_m\le D N^R_{m+\gamma}.
$$

For the left inequality multiply lifts of independent columns downstairs by each $b_i$. If a combination has value at least $m$, each coefficient $h_i$ has value at least $m-\gamma$. For the right inequality send independent lifts upstairs to $(ah_i)_i$: if every component of a combination has value at least $m+\gamma$, then the original combination has value at least $m$. By (A) the upstairs volume is finite and positive, and hence $\operatorname{vol}(p')=D\operatorname{vol}(p)>0$.

For a $G$-invariant divisorial valuation $u$ the two comparisons apply also within every level $b$ of $u$ and its restriction. Integration, (3) and Step 1 give

$$
L_p(u|_R)=L_{p'}(u),\qquad A_R(u|_R)=A_S(u).
$$

For $v$ from (2) only the left comparison is needed. All the products with $b_i$ at a downstairs level $b$ lie in every conjugate valuation ideal, since $gv(b_i)\ge0$. Intersect the ideals before taking the image:

$$
J_b=\bigcap_{g\in G}\mathfrak a_b(gv),\qquad
D M_w^R(m-\gamma,b)\le\dim_k\operatorname{im}(J_b\to\mathcal Q_m)\le M_v(m,b).\qquad (4)
$$

**3. A length bound for Taylor expansions.** Fix an integer $m>0$ and abbreviate $\mathcal Q=\mathcal Q_m$, $\mathfrak n=\mathfrak m\mathcal Q$. Bars denote classes in $\mathcal Q$. Since $p'(\mathfrak m)=1$,

$$
(\mathfrak a_m(p'):\mathfrak m^j)=\mathfrak a_{m-j}(p'),\qquad
C_m=\sum_{j\ge1}\dim_k\mathcal Q/(0:\mathfrak n^j).
$$

In a regular system of parameters $\xi$ take the Taylor map $\rho:S\to S\otimes_k\mathcal Q$ given by $\xi_i\mapsto\xi_i+\bar\xi_i$, suppressing tensor signs. Indeed the Jacobian at the closed point is invertible, so on pointed étale neighbourhoods these substitutions lift uniquely across the nilpotent ideal from $\mathfrak n$. Modulo $\mathfrak n$ in the second factor the map is the identity, so it extends to $\operatorname{Frac}S\to\operatorname{Frac}S\otimes_k\mathcal Q$. Modulo $\mathfrak m$ in the first factor it is the quotient map, by the same uniqueness.

Take a divisor $E$ on a resolution obtained by blowups of smooth centres, and put $V=\mathcal O_{Y,E}$ on the final model $Y$, $\nu=\operatorname{ord}_E$, with uniformizer $t$. Suppose $h_1,\ldots,h_{N_m}\in S$ have Taylor columns $\rho(h_i)$ forming a basis of $B_0=V\otimes_k\mathcal Q$. We enlarge $B_0$ to a lattice containing $t^{-\nu(h_i)}\rho(h_i)$ for every $i$. Its length modulo $B_0$ is then at least $\sum_i\nu(h_i)$: the starting determinant is a unit in $V$, not just nonzero.

Each intermediate lattice $B$ is a full finite free $V$-subalgebra in $\operatorname{Frac}S\otimes_k\mathcal Q$ containing $V$, with reduction modulo the second-factor nilpotents in $V$. If $Y_0,H_0\in B$ reduce to $0,h$ respectively with $h\ne0$, then

$$
\ell_V\big(B[Y_0/H_0]/B\big)\le\nu(h) C_m.
$$

Indeed, add the modules $H_0^{-j}Y_0^j B$ successively; there are only finitely many nonzero ones. The $j$-th quotient is an image of $Y_0^j B/H_0Y_0^j B$. Multiplication by $H_0$ on the free module $Y_0^j B$ is scalar $h$ plus a nilpotent, so this last module has length $\nu(h)\operatorname{rank}_V Y_0^jB$. Over the fraction field $Y_0^j$ kills the scalar extension of $0:\mathfrak n^j$. Its rank is thus at most the $j$-th summand of $C_m$. Also any element with unit reduction is invertible in $B$ by a finite nilpotent expansion.

**Following the blowups.** Start with empty boundary or the reduced divisor given by one or two of the parameters, with equations in a set $\mathcal B$. First adjoin the units $\rho(u)/u$ for $u\in\mathcal B$, counting this initial length separately. At each step along the centre of $E$ keep the Taylor image of the current local ring and these units for the current reduced boundary, adding each exceptional divisor to the boundary. Use blowups having normal crossings with the boundary, omitting steps that are isomorphisms near the valuation centre. For this length calculation track only the initial boundary and the successive exceptional divisors, not any extra markings for retraction. For a centre of codimension $s$ take adapted generators of its ideal, of which $l$ are equations of boundary components containing the centre. Choose a generator $h$ of least $\nu$-value for the denominator of the blowup chart.

If $h$ is not a boundary equation, adjoin $\rho(h)/h$ using $Y_0=\rho(h)-h$ and $H_0=h$. For a boundary numerator $g$, $\rho(g/h)$ is already the scalar $g/h\in V$ times the quotient of the two available units, which also supplies the unit for the strict transform. For each other nonboundary generator $g\ne h$ adjoin $\rho(g/h)$ using $Y_0=\rho(g)-(g/h)\rho(h)$ and $H_0=\rho(h)$. Localizing at the centre costs nothing since the inverted elements have unit reduction. Boundary equations not containing the blowup centre keep their units.

Thus the length added is at most $(s-l)\nu(h)C_m$. The coefficient of the new exceptional divisor in the relative log canonical divisor is exactly $s-l$: the ordinary coefficient is $s-1$, the new boundary adds one and the pullback subtracts $l$. At the end, if $E$ is not a boundary component, add $\rho(t)/t$ at cost at most $C_m$. This accounts for the remaining log discrepancy on the final model. The lattice now contains $\rho(V)$ and $\rho(t)/t$, hence the required divided columns by writing $h_i=t^{\nu(h_i)}$ times a unit of $V$. Adding the relative log canonical divisors shows that the length after the initial step is at most

$$
\left(A_S(E)-\sum_{u\in\mathcal B}\nu(u)\right)C_m.
$$

**Empty boundary and the generic point.** Put $P=\{h\in S:v(h)>0\}$ and $K=\kappa(P)$. Use $\xi=\mathbf X$ and reduce the first Taylor factor at $P$, so $\mathbf X\mapsto\mathbf X(P)+\overline{\mathbf X}$ in $K\otimes_k\mathcal Q$. Write $\mathcal U_b$ for the $K$-span of the image of $\mathfrak a_b(v)$. The span $\mathcal U_0$ is the whole algebra, since subtracting the centre coordinates gives the five generators of the truncated algebra. Thus $\mathcal U_b$ is the extended ideal. We claim

$$
M_v(m,b)\le\dim_K\mathcal U_b,\qquad
\int_0^\infty\dim_K\mathcal U_b\,db\le A_S(v)C_m.\qquad (5)
$$

For the first inequality, any Taylor minor nonzero at the closed point is nonzero modulo $P$. For the second, choose a basis over $K$ from actual Taylor columns by extending from the highest level down for a finite partition as in Step 2. The determinant in $S$ is outside $P$. Resolve the corresponding functions together. Every component with positive retraction weight for $v$ has centre prime on the base contained in $P$, so the determinant is a unit in its discrete valuation ring. Apply the empty-boundary estimate at each such component and sum with retraction weights. The sum of the values of the chosen functions is recovered exactly, and the retraction discrepancy is at most $A_S(v)$. Taking the supremum of the lower sums proves (5).

By (3)–(5) and the volume ratio,

$$
L_p(w)\le L_{p'}(v)\le A_S(v)\le A_R(w).
$$

If the endpoints agree, $D W^R_{m-\gamma}(w)$ and $A_S(v)C_m$ have the same leading term. The two intermediate dimensions must then satisfy

$$
0\le\int_0^\infty\left(\dim_K\mathcal U_b-\dim_k\operatorname{im}(J_b\to\mathcal Q_m)\right)db=o(m^6).\qquad (*)
$$

**One or two prescribed parameters.** Now include the prescribed parameters in $\xi$. For any lifts of a basis of $\mathcal Q$ the Taylor determinant is a unit already at the closed point. For one parameter $f$ and $a=\nu(f)$ the initial enlargement just adjoins $t^{-a}\bar f$, since $\rho(f)=f+\bar f$. Its length is $a\sum_{j\ge1}N_{m-jp'(f)}$: the nested spaces $\bar f^j\mathcal Q$ have these dimensions by the colon formula, and a basis adapted to them counts $a$ layers per power.

For parameters $f,g$ put $a=\nu(f)$ and $b=\nu(g)$. The initial lattice is

$$
\sum_{j\ge0}t^{-j}V\otimes_k\left(\sum_{ai+bl\ge j}\bar f^i\bar g^l\mathcal Q\right).
$$

Choose basis columns $\bar f^i\bar g^l q$ from the highest weights $ai+bl$ down. In this basis the lattice is diagonal, so the length is the maximum sum of the labels $ai+bl$. Let $v_{f,g}$ denote ordinary order along $(f,g)$. Its integer ideals are $(f,g)^j$, since the associated graded ring of this regular sequence is polynomial over the domain $S/(f,g)$. On any such basis the sum of $i+l$ is at most $W_m(v_{f,g})$ and equals it for a basis chosen by decreasing total degree. The sums of $i$ and of $l$ separately are at most $C_m$, by the ranks of multiplication by the respective powers and $p'(f),p'(g)\ge1$. Splitting off the common weight $\min(a,b)$ bounds the initial length by

$$
\min(a,b)W_m(v_{f,g})+|a-b|C_m.
$$

Add the remaining length from the blowups. For a general $v$ resolve the chosen lifts with the starting boundary, principalizing also the whole ideal $(f,g)$ in the two-parameter case. Thus the componentwise minima $\min(a,b)$ sum with retraction weights to $v((f,g))$. Applying the bounds first on each component, then summing and taking the supremum over lifts, gives respectively

$$
\begin{aligned}
W_m(v)&\le A_S(v)C_m-v(f)\left(C_m-\sum_{j\ge1}N_{m-jp'(f)}\right),\\
W_m(v)&\le A_S(v)C_m-v((f,g))\big(2C_m-W_m(v_{f,g})\big).
\end{aligned}\qquad (6)
$$

These estimates allow zero weights.

**4. Equality forces a regular invariant centre.** Assume $L_p(w)=A_R(w)$, so that $(*)$ holds. The centre prime $P$ of $v$ is nonzero. If $P=\mathfrak m$ it is already stable and $S/P$ is regular. Otherwise write

$$
c=\operatorname{ht}P,\qquad d=5-c\in\{1,2,3,4\},\qquad
G\cdot P=\{\mathfrak p_1,\ldots,\mathfrak p_r\},\qquad e=e_{\mathfrak m}(S/P).
$$

All the quotients by the orbit primes have the same multiplicity $e$. For $b>0$ let

$$
\Lambda_b=\ell_{S_P}\big(S_P/\mathfrak a_b(v)S_P\big),\qquad
I=\bigcap_i\mathfrak p_i,\qquad q=\lceil b/v(P)\rceil.
$$

Here $v(P)>0$ by finite generation. The normal derivative estimate of Step 1 gives

$$
(PS_P)^q\subseteq\mathfrak a_b(v)S_P\subseteq(PS_P)^{\lceil b/A_S(v)\rceil}.
$$

Thus $\Lambda_b\asymp b^c$ for $b\ge1$, since $S_P$ is regular. The radical of $J_b$ from (4) is $I$, and

$$
I^q\subseteq J_b,\qquad
\ell_{S_{\mathfrak p_i}}\big(S_{\mathfrak p_i}/J_b S_{\mathfrak p_i}\big)\ge\Lambda_b.
$$

Indeed every conjugate takes value at least $v(P)$ on $I$, and for the length bound it suffices to retain one conjugate centred at $\mathfrak p_i$.

**Colength at the generic point.** Expand in $K[[Y_1,\ldots,Y_5]]$ by $\mathbf X\mapsto\mathbf X(P)+Y$, using the compatible Taylor maps at all finite orders. Elements outside $P$ become units, so this defines a map on $S_P$. By independence of the normal differentials, a regular system of parameters of $S_P$ maps to part of a regular system of parameters in the power series ring. For $T_m=K[[Y]]/(Y)^m$ we obtain $\dim_K T_m/PT_m=\binom{m+d-1}{d}$. Tensor a composition series of $S_P/\mathfrak a_b(v)S_P$ over $S_P$ with $T_m$. Right exactness bounds the dimension of the tensor product by $\Lambda_b\binom{m+d-1}{d}$. Since $\mathfrak m^m\subseteq\mathfrak a_m(p')$, we can further quotient by sending $Y$ to $\overline{\mathbf X}$ in $K\otimes_k\mathcal Q_m$. The extended ideal there is $\mathcal U_b$, so

$$
N_m-\dim_K\mathcal U_b\le\Lambda_b\binom{m+d-1}{d}.\qquad (B)
$$

**Colength at the closed point.** Choose $d$ general linear forms $t=(t_1,\ldots,t_d)$ giving a reduction of the maximal ideal on $S/I$: take linear parameters on its tangent cone over the infinite field $k$. They give a reduction on each $S/\mathfrak p_i$ as well. Fix an integer $B\ge1$ with $\mathfrak m^B\subseteq(t)\mathfrak m^{B-1}+I$. Iteration gives

$$
\mathfrak m^M\subseteq(t)^{M-Bq}+I^q\subseteq(t)^{M-Bq}+J_b\qquad(M>Bq).
$$

Indeed, extracting one factor of $(t)$ reduces the remaining exponent by one, whereas extracting one factor of $I$ reduces it by $B$. Before the remaining exponent drops below $B$, either $q$ factors of $I$ or at least $M-Bq$ factors of $(t)$ have been extracted.

Put $B_0=k[[t_1,\ldots,t_d]]$ and $\mathcal M=\widehat{S/J_b}$. The parameter property and completeness make $\mathcal M$ finite over $B_0$. Take a prime filtration of $S/J_b$, complete it and invert the nonzero elements of $B_0$. The lower-dimensional factors vanish. The only primes of dimension $d$ are the $\mathfrak p_i$, each occurring at least $\Lambda_b$ times by localization. Each $\widehat{S/\mathfrak p_i}$ has rank $e$ over $B_0$: the rank equals its $(t)$-multiplicity by the multiplicity formula over the regular power series ring of multiplicity one, and reduction and completion preserve the stated multiplicity. Hence

$$
\operatorname{rank}_{B_0}\mathcal M\ge re\Lambda_b.
$$

For any integer $s\ge1$, substitute $t+Z$ in a finite presentation matrix of $\mathcal M$ and reduce modulo $(Z)^s$. View the resulting map as $B_0$-linear via the inclusion of $B_0$ as constants in $Z$, using the monomial basis of $B_0[Z]/(Z)^s$. Over $\operatorname{Frac}B_0$ every substituted nonzero denominator becomes a unit, since its constant term in $Z$ is nonzero. The cokernel therefore has dimension $\operatorname{rank}_{B_0}\mathcal M\binom{s+d-1}{d}$. Specializing $t$ to zero can only decrease the matrix rank, and the specialized cokernel identifies with $\mathcal M/(t)^s\mathcal M$ by renaming $Z$ as $t$.

Take $M=\lceil m/C\rceil$. By (A), $\mathfrak a_m(p')\subseteq\mathfrak m^M$. Whenever $M>Bq$, put $s=M-Bq$. The inclusions above give a surjection from $S/(\mathfrak a_m(p')+J_b)$ onto $S/((t)^s+J_b)$. Thus

$$
N_m-\dim_k\operatorname{im}(J_b\to\mathcal Q_m)
\ge\ell\big(\mathcal M/(t)^s\mathcal M\big)\ge re\Lambda_b\binom{s+d-1}{d}.\qquad (C)
$$

Suppose $re\ge2$. Since $C^d\le C^4<2$, choose $\epsilon>0$ so small that $1/C-2B\epsilon/v(P)>(re)^{-1/d}$. For $\epsilon m\le b\le2\epsilon m$ we have $s/m\ge1/C-2B\epsilon/v(P)-B/m$, positive for large $m$. At the same $b$, subtract (B) from (C). Uniformly on this interval the difference of the colengths is bounded below by a positive constant times $\Lambda_b m^d$, hence by a positive constant times $m^5$. Integration contradicts $(*)$. Consequently $r=e=1$.

Now $P$ is invariant. The excellent henselian local domain $S/P$ has integral completion: its finite normalization is local by henselianity and remains normal local after completion by excellence, and flatness of completion gives an injection into this completed normalization. Thus $\widehat{S/P}$ is a finite torsion-free rank-one algebra over $B_0$. It lies in $\operatorname{Frac}B_0$ and equals $B_0$ by normality. Hence $S/P$ is regular.

**5. Reduction to linear directions.** The image of $P$ in $\mathfrak m/\mathfrak m^2$ is now a nonzero $G$-submodule of dimension $\operatorname{ht}P$, by regularity. The two-dimensional representation is irreducible: the second generator interchanges the two eigenlines of the first. Complete reducibility and Schur's lemma show that the image contains either the $z$ direction or both coordinates of

$$
l_{[a:b]}=ax+by\qquad\text{for some }[a:b]\in\mathbb P^1(k).
$$

We only need lifts in $P$ with these linear terms; $v$ itself need not be invariant.

The reference constructed below has $p'(z)=102/101$. In the first case choose $h\in P$ congruent to $z$ modulo $\mathfrak m^2$. Then $p'(h)=102/101$ by (A). Divide the first bound in (6) by $C_m$ and pass to the limit. This gives $A_S(v)-L_{p'}(v)\ge v(h)(1-1/p'(h))>0$, contradicting equality. In the second case take lifts $f,g\in P$ of the two coordinates. They are part of a regular system of parameters and (6) gives

$$
A_S(v)-L_{p'}(v)\ge v((f,g))\big(2-L_{p'}(v_{f,g})\big).
$$

It remains to show $L_{p'}(v_{f,g})<2$ for every such pair of lifts. On the other hand, let $v_t$ be ordinary order along $x+t y=0$ for $t\in k$. To approach the bound it suffices to prove

$$
\sum_{t\in T}\big(2-L_{p'}(v_t)\big)\le2\qquad\text{for every finite }T\subset k.\qquad (7)
$$

Indeed these orders are $G$-invariant and have discrepancy two, being the exceptional orders of blowups of stable regular codimension-two centres. Step 2 preserves both $L$ and discrepancy on restriction.

**6. A reference assigning one plane at each step.** Enumerate $\mathbb P^1(k)=\{[a_i:b_i]\}_{i\ge1}$ without repetitions and write $(P_i,Q_i)^t=a_i x+b_i y$. The determinant $H=x_1y_2-x_2y_1$ is invariant and vanishes on every plane. Choose distinct odd primes $e_i$ and positive even integers $E_i$. Put $\lambda_i=E_i/e_i$ and $m_i=(E_i+8)/2$. Require

$$
\begin{aligned}
e_1&=101,\qquad E_1=102,\qquad m_1=55,\\
E_{i+1}&=n_{i+1}E_i-8,\qquad 0<\delta_i:=\lambda_{i+1}-(E_i+8)<2^{-i}/100.
\end{aligned}
$$

First choose a fresh prime $e_{i+1}$ so large that $E_i/e_{i+1}$ is smaller than the interval length, then choose the positive integer $n_{i+1}$ by this step size. The prescribed interval excludes integers, so $\lambda_i$ has reduced denominator $e_i$ at every step.

Set $A_i=(P_i Q_i)^4$. These degree-eight forms are invariant since each generator changes $P_iQ_i$ at most by a sign. In $k(x,y)$ put

$$
B_1=H^{m_1},\qquad B_i=H^{m_i}+R_{i-1}^{n_i}\quad(i>1),\qquad R_i=B_i/A_i.
$$

The degree of $R_i$ is $E_i$. Since $n_i m_{i-1}=m_i+4n_i$ for $i>1$, the unreduced expressions $B_i=H^{m_i}\mathcal C_i/\mathcal D_i$ are given by

$$
\mathcal C_1=\mathcal D_1=1,\qquad
\mathcal D_i=(A_{i-1}\mathcal D_{i-1})^{n_i},\qquad
\mathcal C_i=\mathcal D_i+H^{4n_i}\mathcal C_{i-1}^{n_i}\quad(i>1).
$$

Fix a plane $P_j=Q_j=0$. For $i\ne j$ the pair $(P_i,Q_i)$ restricts to coordinates on this plane, so $A_i$ is a unit at its generic point. Thus for all $i\le j$, $\mathcal C_i,\mathcal D_i$ have the same degree and are units there, since $\mathcal C_i\equiv\mathcal D_i$ modulo $H$. In particular $\mathcal C_j,\mathcal D_j$ lie in neither $(P_j)$ nor $(Q_j)$, and $H$ has no linear factor. It follows that $B_j$ is nonzero and a unit at the generic point of each hyperplane $P_j=0$ or $Q_j=0$.

In $S$ let $F_1=z$ and define

$$
F_{i+1}=A_i F_i^{e_i}-H^{m_i}-F_{i-1}^{e_{i-1}n_i},\qquad (8)
$$

omitting the last term for $i=1$. Give the four $x,y$ coordinates weight one and $F_i$ weight $\lambda_i$. The terms on the right have common assigned weight $E_i+8$, less by $\delta_i$ than the weight assigned to $F_{i+1}$. We verify that these cancellations define a valuation.

**Finite graded rings.** Put $\mathcal P_0=k[x,y]$ and

$$
\mathcal P_r=k[x,y,U_1,\ldots,U_r]/
\big(A_i U_i^{e_i}-H^{m_i}-U_{i-1}^{e_{i-1}n_i}:1\le i\le r\big),
$$

with the same omission and $U_i$ of weight $\lambda_i$. These are nested four-dimensional complete intersection domains. To see this, choose roots $U_i^{e_i}=R_i$ in an algebraic closure of $k(x,y)$ and extend the ordinary order at the four-variable origin. The nonzero homogeneous rational functions $R_i$ have values $E_i$, so the roots have values $\lambda_i$. The products $\prod_{i\le r} U_i^{d_i}$ with $0\le d_i<e_i$ have distinct values modulo one: multiply a putative integral difference by $\prod_{i\le r}e_i$ and reduce modulo each prime in turn. Coefficients in $k(x,y)$ change these values only by integers. Thus there can be no linear relation, as it would have a unique term of least value. After inverting all $A_i$ for $i\le r$ the successive equations are monic up to units and these products form a free basis. This proves injectivity into the chosen field on that open set.

There is no component over the omitted locus. At the generic point of a hyperplane factor of $A_j$, all earlier $A_i$ are units, and the earlier equations force $U_i^{e_i}=R_i$ for $i<j$. The $j$-th equation would then force $B_j=0$, which is impossible there. The image of the omitted locus in the four-variable base therefore has closure of dimension at most two. Over a fixed base point, fixing $U_r$ gives monic equations successively for $U_{r-1},\ldots,U_1$ by reading the relations backwards. Thus every fibre has dimension at most one and the omitted locus has dimension at most three. Every component cut out by $r$ equations in dimension $4+r$ has dimension at least four. The equations consequently have height $r$ and give a complete intersection with no embedded primes. The open set already treated is integral and meets every component, proving integrality and the compatible embeddings $\mathcal P_r\hookrightarrow\mathcal P_{r+1}$.

**Valuations at finite stages.** At stage $r\ge0$ filter $S$ by the ideals generated at level $a$ by all products of the four coordinates and $F_1,\ldots,F_{r+1}$ of assigned weight at least $a$. The associated graded ring, using level $a$ modulo levels strictly greater than $a$, receives a surjection from $\mathcal P_r[U_{r+1}]$. Send $U_i$ to the class of $F_i$ at its assigned weight, initially allowing zero. Products generate, coefficients reduce to $k$ since $\mathfrak m$ has positive weight, and the relations hold by (8). A nonzero kernel would give a proper quotient of a five-dimensional positively graded domain. After clearing the weight denominators, the Hilbert function bound for this quotient gives only $O_r(m^4)$ dimensions in weights below $m$. But the level $m$ ideal is contained in $\mathfrak m^{\lceil m/\max(1,\lambda_{r+1})\rceil}$, since each generator has ordinary order at least one. Its colength is therefore at least a positive constant depending on $r$ times $m^5$. This colength is the truncated graded dimension, a contradiction.

The filtration is separated, has finitely many possible jumps on bounded intervals, and has a domain as its associated graded ring. Taking the largest level of each nonzero element therefore defines a valuation $p_r$ with exactly the assigned values, centred at $\mathfrak m$. It is invariant: the coordinate span of weight one is stable in the $x,y$ variables and every $F_i$ is invariant.

**Discrepancy and passage to the limit.** The initial forms of $x_1,x_2,y_1,y_2,F_{r+1}$ are algebraically independent, so the four value-zero functions

$$
x_2/x_1,\qquad y_1/x_1,\qquad y_2/x_1,\qquad F_{r+1}^{e_{r+1}}/x_1^{E_{r+1}}
$$

have algebraically independent residues, by clearing powers of $x_1$ in any relation. Step 1 makes $p_r$ divisorial up to scale. The logarithmic differentials of these four functions wedged with $d\log x_1$ give a unit in the logarithmic frame of the divisor: the four residue differentials are independent and $x_1$ has nonzero order. Passing to the logarithmic differentials of the five original functions changes the wedge by a nonzero constant. The ordinary Jacobian of the five functions is $\partial_zF_{r+1}$, so

$$
A_S(p_r)=4+\lambda_{r+1}-p_r(\partial_z F_{r+1})
=4+\lambda_1+\sum_{i=1}^r\delta_i<5.02.
$$

For the second equality write $s_i=\lambda_i-p_r(\partial_z F_i)$. Then $s_1=\lambda_1$. Differentiating (8) gives terms of values $E_i+8-s_i$ and $E_i+8-s_{i-1}$, with only the first at $i=1$. Inductively the first is strictly smaller whenever both occur, giving $s_{i+1}=s_i+\delta_i$. Since $p_r(\mathfrak m)=1$, (1) yields

$$
\operatorname{ord}_0\le p_r\le\big(A_S(p_r)-4\big)\operatorname{ord}_0\le C\operatorname{ord}_0.
$$

When $F_{r+2}$ is added it already has value at least $E_{r+1}+8$ at the previous stage by (8). Hence at levels below that bound no new generator changes the ideals. The bound tends to infinity and the displayed upper estimate is uniform, so each nonzero function's value eventually stabilizes. This gives an invariant valuation $p'$ with closed centre, (A) and $p'(z)=\lambda_1$. The stabilized graded pieces give

$$
\operatorname{gr}_{p'} S=\mathcal P:=\bigcup_{r\ge0}\mathcal P_r.
$$

Indeed any bounded range of weights eventually lies below the weight of the free last variable and below all subsequent new relations. The union uses the rings with relations imposed, not the polynomial extensions by the free last variable.

Apply the divisorial restriction formula to $p_r|_R$ and then lower semicontinuity on both bases. This gives $A_R(p),A_S(p')\le4+102/101+\sum_i\delta_i<5.02$. The invariant function $x_1x_2y_1y_2z$ defines a reduced simple normal crossings divisor upstairs, so its threshold is one there and downstairs. Its value gives $A_R(p)\ge4+102/101>5$.

**7. Approaching the bound by a determinant in the plane parameter.** For an indeterminate $t$ put $f=x_1+t y_1$ and $g=x_2+t y_2$. They form a regular sequence in $\mathcal P\otimes_k k(t)$. Indeed, at each finite stage $r\ge1$ the restriction to the plane $x=-t y$ gives

$$
A_i=(b_i-a_i t)^8(y_1y_2)^4.
$$

All the coefficients $b_i-a_i t$ are nonzero in $k(t)$. The union of the zero loci of the $A_i$ on the plane consists of just two lines. Off these lines the projection is finite free; above the lines the fibres have dimension at most one by the backwards monic equations of Step 6. The inverse image of the plane therefore has dimension two. Thus the ideal has height two in the Cohen–Macaulay complete intersection $\mathcal P_r\otimes_k k(t)$, giving the regular sequence. Regularity passes to the union since any relation witnessing a zero divisor involves only finitely many elements.

Lift a homogeneous vector space basis modulo $(f,g)$ to homogeneous elements $h$ of the graded algebra. The products $f^i g^l h$ form a homogeneous basis of the full algebra: apply the exact sequences for multiplication by $g$ modulo $f$, then by $f$, in each weight. Both multiplications raise weight by one and bounded truncations are finite. Truncate to weights below $m$ and lift these products to a basis of $\mathcal Q_m\otimes_k k(t)$, using lifts of the $h$ and the same linear forms. The number of labels with $i\ge j$ is $N_{m-j}$ by removing $j$ factors of $f$; the same count holds for $l\ge j$. Therefore $\sum(i+l)=2C_m$.

Expand the lifted coefficients $h$ in a fixed $k$-basis of $\mathcal Q_m$. Multilinearity of the determinant lets us choose one fixed basis element per column in place of its coefficient, keeping the same labels and a nonzero determinant. This yields a polynomial

$$
0\ne D_m(t)\in k[t],\qquad \deg D_m\le2C_m.
$$

At $t_0\in k$, expand each column in powers of $t-t_0$. The lowest nonzero determinant coefficient contains a nonzero determinant of coefficient columns whose chosen orders sum to $\operatorname{ord}_{t_0}D_m$. A column of order $a$ from a label $(i,l)$ still lies in the image of the $(i+l-a)$-th power of the plane ideal at $t_0$, since each differentiation removes at most one plane factor. These columns give a basis. Together with the two separate multiplication-rank bounds of Step 3, this proves

$$
0\le2C_m-W_m(v_{t_0})\le\operatorname{ord}_{t_0}D_m.
$$

Sum first over any finite $T\subset k$, use the degree bound, then divide by $C_m$ and pass to the limit. This proves (7). Since $k$ is infinite, the nonnegative losses have infimum zero, so $\sup_{t_0\in k}L_{p'}(v_{t_0})=2$. No single ground-field parameter avoiding all the zeros is needed.

**8. Strict loss for each ground-field direction.** Fix any enumerated direction $j$, including the point at infinity. In this step write $P=P_j$, $Q=Q_j$ and $L=P+Q$, $M=P-Q$. Apply this same invertible linear change to any two lifts of $P,Q$ modulo $\mathfrak m^2$, and denote the resulting equations by $f,g$. This leaves their ideal and its ordinary order unchanged. Their initial forms for $p'$ are $L,M$, since the corrections have value at least two and the linear forms have weight one.

**A common multiple in the graded ring.** Choose $(P',Q')^t=a'x+b'y$ with $\Delta=a_j b'-b_j a'\ne0$. Then

$$
H=\frac{P Q'-Q P'}{\Delta}=LV+MW,\qquad
V=\frac{Q'-P'}{2\Delta},\qquad W=\frac{Q'+P'}{2\Delta}.
$$

On $k(P',Q')(P,Q)$ take the monomial valuation $\mu$ trivial on $k(P',Q')$ with

$$
\mu(P)=\omega=(m_j-4)/4>1,\qquad \mu(Q)=1.
$$

Thus $\mu(H)=\mu(L)=\mu(M)=1$, but $\mu(L^2-M^2)=\mu(4PQ)=\omega+1$. Extend $\mu$ to the algebraic extension $\operatorname{Frac}\mathcal P$. For $i\ne j$, $A_i$ has a nonzero term in the complementary coordinates alone, so $\mu(A_i)=0$, while $\mu(A_j)=4(\omega+1)=m_j$. The recurrence gives $\mu(\mathcal C_i)=\mu(\mathcal D_i)=0$ for $i\le j$. Hence $\mu(U_i)=m_i/e_i$ for $i<j$ and $\mu(U_j)=0$. At every later step $H^{m_i}$ has positive value and the preceding root power has value zero, so $\mu(U_i)=0$ for all $i\ge j$. In particular $\mu$ is nonnegative on the entire union $\mathcal P$.

In $\mathcal P_j$ let $J=(L,M)$. Clearing denominators in Step 6 gives the ring identity

$$
(L^2-M^2)^4\mathcal D_j U_j^{e_j}=4^4 H^{m_j}\mathcal C_j.
$$

The homogeneous element $T=\mathcal D_j U_j^{e_j}-4^4 L^{m_j-8}V^{m_j}\mathcal C_j$ has weight $\deg\mathcal D_j+E_j$ and $\mu(T)=0$, since the second term has positive value. Direct subtraction gives

$$
\begin{aligned}
TL^8={}&\mathcal D_j U_j^{e_j}\big[L^8-(L^2-M^2)^4\big]\\
&+4^4\mathcal C_j\big[(LV+MW)^{m_j}-(LV)^{m_j}\big]\in MJ^7.
\end{aligned}
$$

The brackets lie respectively in $MJ^7$ and $MJ^{m_j-1}$. Since $J^8=(L^8)+MJ^7$, we have $TJ^a\subseteq MJ^{a-1}$ for every $a\ge8$. Apply this for $a=15,14,\ldots,8$ to obtain $T^8J^{15}\subseteq M^8J^7$. In particular

$$
h=T^8 L^{15}\in(L^8)\cap(M^8),\qquad
\mu(h)=15<16=8\big(\mu(L)+\mu(M)\big).\qquad (9)
$$

This nonzero homogeneous element cannot be divisible by $L^8M^8$ even in $\mathcal P$.

**Enough independent multipliers.** Put $d_i^*=\prod_{a<i}e_a$. The recursion for the weights gives the uniform bound

$$
\frac{\lambda_i}{d_i^*}=\lambda_1+\sum_{a<i}\frac{8+\delta_a}{d_{a+1}^*}=O(1).
$$

Each integer $b\ge0$ has a mixed-radix expansion $b=\sum_i d_i d_i^*$ with $0\le d_i<e_i$ and finite support. Its product $\prod_i U_i^{d_i}$ has weight at most a fixed constant times $b$. Consequently the columns of weight at most $B$ among

$$
x^\alpha y^\beta\prod_i U_i^{d_i},\qquad 0\le d_i<e_i,\qquad (10)
$$

number at least a positive constant times $B^5$ for large $B$: allow weight $B/2$ for the digits and degree $B/2$ for the four coordinate variables. They are linearly independent. Equal weight forces the same digits by the distinct residues modulo one in Step 6, leaving a single digit product times an ordinary homogeneous polynomial in the four variables, and $\mathcal P$ is a domain.

In the coordinates $P,Q,P',Q'$ a nonzero polynomial of degree $a$ has $\mu$-value at most $a\omega$. For $i<j$ the ratio $\mu(U_i)/\lambda_i=m_i/E_i=1/2+4/E_i$ is less than one, and the later digits contribute zero. Thus every nonzero homogeneous combination $b$ of the columns (10) of weight at most $B$ satisfies

$$
\mu(b)\le C'_j B,\qquad C'_j=\omega.\qquad (11)
$$

This controls the combination after any cancellation, not just the individual columns.

**Passing to the truncated ring.** Set $N=8$, $\alpha=8(\deg\mathcal D_j+E_j)+15$ and choose a lift $H_0$ of $h$ with $p'(H_0)=\alpha$. Lift the two homogeneous quotients from (9). Since the initial forms of $f,g$ are $L,M$, we obtain two expressions for the same lift,

$$
H_0=f^N A+E'_1=g^N B+E'_2,\qquad
p'(E'_1),p'(E'_2)\ge\alpha+\sigma
$$

for some common $\sigma>0$. Take $\eta=1/64$ and choose $0<\tau<\kappa<\eta\sigma$ with

$$
\mu(h)+C'_j\tau<(1-2\eta)N\big(\mu(L)+\mu(M)\big).
$$

This is possible since $15<16(1-2\eta)$. For $\ell=\lfloor m/(\alpha+\kappa)\rfloor$ and large $m$ we have $(\alpha+\tau)\ell<m\le(\alpha+\eta\sigma)\ell$. For every integer

$$
(1-2\eta)N\ell\le r\le(1-\eta)N\ell
$$

we have $H_0^\ell\in f^r\mathcal Q_m\cap g^r\mathcal Q_m$ modulo $\mathfrak a_m(p')$. Indeed, in each binomial expansion any term lacking the required power uses at least $\eta\ell$ error factors, so its value is at least $(\alpha+\eta\sigma)\ell\ge m$.

Multiply $H_0^\ell$ by lifts of the columns (10) of weight at most $\tau\ell$. Any nontrivial linear combination of these products has initial form $h^\ell b$, with $b\ne0$ the lowest-weight combination of the multipliers. Its value is at most $(\alpha+\tau)\ell<m$. If its class lay in $f^r g^r\mathcal Q_m$, lifting that representation to $S$ would change the function only by an error of value at least $m$. Its initial form would therefore be divisible by $L^rM^r$. But by (11),

$$
\mu(h^\ell b)\le\ell\big(\mu(h)+C'_j\tau\big)<r\big(\mu(L)+\mu(M)\big),
$$

contrary to nonnegativity of $\mu$ on $\mathcal P$. Thus uniformly in this interval

$$
\dim_k\frac{f^r\mathcal Q_m\cap g^r\mathcal Q_m}{f^r g^r\mathcal Q_m}\gg\ell^5.
$$

This intersection is taken after passing to the quotient, unlike the intersection of ideals in (4).

**The loss in the jump sum.** Use one basis of product columns as in Step 3 adapted to total degree for $v_{f,g}$. Let $X_r$ and $Y_r$ be the spans of columns whose first and second exponents, respectively, are at least $r$. Their intersection is spanned by the common basis columns and lies in $f^r g^r\mathcal Q_m$. The natural map

$$
f^r\mathcal Q_m\cap g^r\mathcal Q_m\longrightarrow
(f^r\mathcal Q_m/X_r)\oplus(g^r\mathcal Q_m/Y_r)
$$

has kernel $X_r\cap Y_r$. Hence the sum of the two rank deficits is at least the dimension of the quotient just estimated. Since $p'(f)=p'(g)=1$, the ranks of the two multiplication maps are both $N_{m-r}$. Summing the deficits over all $r\ge1$ gives exactly $2C_m-W_m(v_{f,g})$. The indicated interval alone contains $\asymp\ell$ integers, and $\ell\asymp m$. We conclude that

$$
2C_m-W_m(v_{f,g})\gg m^6,\qquad L_{p'}(v_{f,g})<2.
$$

The positive lower bound after division by $m^6$ may depend on the direction and the lifts, but not on $m$.

This rules out the last equality case in Step 5. Thus $L_p(w)<A_R(w)$ for every allowed $w$, whereas the restrictions of the plane orders in Step 7 have discrepancy two and their $L_p$-values have supremum two. Therefore $\sup_w L_p(w)/A_R(w)=1$ without equality. By the definition of $L_p$ and positivity in Step 2, the infimum of $A_R(w)/S(p;w)$ is $5/A_R(p)$ and is not attained.

**References**

- [Question] [D. Kim, 2608.23019v1, §2 and §2.1, pp. 3–4, Definition 2.1, p. 5, Questions 4.1 and 4.3, pp. 22 and 25](https://arxiv.org/abs/2608.23019v1) — Question 4.3 asks for attainment after henselizing a local klt pair, with a nonzero reference centred at the closed point. Question 4.1 gives the infimum; §2.1 and Definition 2.1 specify centres, ideals in the original ring, discrepancy and the real-scale local S-invariant. The uncountability convention for varieties on p. 3 is distinct from the algebraically closed characteristic-zero field specified for schemes in §2.1 and Question 4.3. The example uses this latter wording, not an uncountability assumption.
- [Result] [Kaveh–Khovanskii counting theorem as stated in S. D. Cutkosky, arXiv:1301.5613v2, Theorem 3.1, p. 7](https://arxiv.org/abs/1301.5613v2) — For a strongly nonnegative semigroup the counts at heights divisible by its degree index have the normalized limit in the dimension of its unit slice. In Step 2 both semigroups have degree index one; no assumption on the index of the horizontal lattice is needed.
