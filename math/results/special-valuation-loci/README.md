# Special valuations of a complement and their common models `R-VSNQAT15`

<!-- navigation -->
[Q-PIY80O5J](../../public-questions/special-places-of-a-complement.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $X$ be the Zariski local germ at a closed point $o$ of a normal integral complex variety. Let $f:Y\to X$ be projective with $Y$ normal and integral, of Fano type over $X$: for some effective rational boundary $\Gamma$ the pair $(Y,\Gamma)$ is klt and $-(K_Y+\Gamma)$ is ample over $X$. Suppose $\Delta,D\ge 0$ are rational Weil divisors, $\Theta=\Delta+D$ is a boundary, $(Y,\Theta)$ is log canonical and $K_Y+\Theta\sim_{\mathbb Q,X}0$. All data spread out over a neighborhood of $o$. Neither $f_*\mathcal O_Y=\mathcal O_X$ nor the rational Cartier property of $K_Y+\Delta$ is required.

Let $V$ be the cone of real valuations of $\mathbb C(Y)$ trivial on constants, centered on $Y$ and of log discrepancy zero for $(Y,\Theta)$, with the trivial valuation adjoined. Write $V_o$ for its nonzero elements centered over $o$; the center on $Y$ need not be a closed point. A witness is a proper birational morphism $g:Z\to Y$ with an effective dlt boundary $C\ge g_*^{-1}\Delta$ and $-(K_Z+C)$ ample over $X$. Its piece is $V\cap\mathrm{QM}(Z,C)$, where the monomial cones are those of the strata of $\lfloor C\rfloor$, with zero included. The special locus consists of the nonzero points of all such pieces. Write $X_S$ for its space of positive rays with the subspace topology in the projectivized log canonical cone.

**All pieces.** Fix an effective relatively very ample Cartier divisor $H$ on $Y$ and $r>0$ clearing the denominators such that $r(K_Y+\Theta)$ is principal. For $m\in r\mathbb Z_{>0}$ and a nonempty finite list $b=(b_i)$ of nonzero rational functions, normalize the closed graph of $[b_i]$ over $Y$, writing $g:Z\to Y$ for the projection. On the $j$-th chart put $G=\operatorname{div}_Z b_j$ and define $C_b$ by

$$
K_Z+C_b=g^*(K_Y+\Theta)+(G-g^*H)/m.
$$

Keep the list if both tests pass:

1. $\operatorname{div}_Y b_i+mD\ge H$ for every $i$.
2. On a log resolution of $(Z,\operatorname{Supp} C_b)$ isomorphic over the simple normal crossings locus, the crepant boundary has coefficients in $[0,1]$ on strict transforms and strictly below one on resolution-exceptional divisors.

Then the family of witness pieces is exactly the family

$$
T_b=\{v\in V:v(b_i)\ge v(H)\text{ for all }i\}
$$

for the retained lists. Thus an arbitrary set of nonzero elements of $V$, even an infinite one, admits a common witness precisely when one retained list works simultaneously for all its elements. Restrict to $V_o$ for the closed base center convention.

Each piece is a finite union of closed rational polyhedral cones in a fixed cone complex for $V$. Only finitely many pieces occur with bounded $m$, list length and degrees of numerators and denominators in fixed field generators. Hence the special locus is obtained, after deleting zero, from an increasing sequence of finite unions of pieces. On any compact set of rays of $V_o$, even fixing $m$ alone gives only finitely many restrictions of pieces.

**Existence of a witness.** There is also a test on one small projective model

$$
\tau:T=\operatorname{Proj}_Y\bigoplus_{j\ge 0}\mathcal O_Y(-jr(K_Y+\Delta))\longrightarrow Y,
\qquad L=-(K_T+\Delta_T),
$$

where $r$ is sufficiently divisible, the sheaves are reflexive and subscripts denote strict transforms. Choose $m$ sufficiently divisible that $mL$ is Cartier and very ample over $Y$, and its section ring over $X$ is generated in degree one over degree zero. Choose a sufficiently positive very ample $H_Y$ over $X$ so $H_T=mL+\tau^*H_Y$ is very ample over $X$. Put $N=\bigoplus_{j\ge 0}H^0(T,jmL-H_T)$. If $N=0$ there is no witness. Otherwise take $d\ge1$ bounding the generator degrees of $N$ as a graded module. On a simultaneous log resolution of the pair and the base ideals of $|mL|,|dmL-H_T|$, let $F,G$ be their fixed divisors. Mark all exceptional, boundary and fixed components, and write $A_E=A_{T,\Delta_T}(E)$.

A witness exists exactly when $(T,\Delta_T)$ is dlt and the following tests hold on the marked divisors:

$$
A_E=0\ \Longrightarrow\ G_E=0,\qquad A_E>0\ \Longrightarrow\ F_E<mA_E.
$$

In that case, for every $j\ge d$ with $jm>1$ and $j>(G_E-dF_E)/(mA_E-F_E)$ for every $E$ with $A_E>0$, a general $P\in|jmL-H_T|$ gives a witness $(T,\Delta_T+P/(jm))$ with unchanged integral part. Every witness is locally isomorphic to $T$ over $Y$ at the generic points of the log canonical centers of $(T,\Delta_T)$ and contains the corresponding monomial cones. Existence of a witness alone does not require its piece to contain a nonzero valuation.

**Nonemptiness and centers.**

If the witness-existence test fails, $X_S$ is empty. For the remaining conclusions assume it passes. Now use $F$ for the integral part rather than a fixed divisor, and put

$$
F=\lfloor\Delta_T\rfloor,\qquad Q=\mathrm{QM}(T,\Delta_T),\qquad K=\mathbb P Q,\qquad A=\Gamma(Y\setminus\operatorname{Supp}D,\mathcal O).
$$

Include zero in $Q$; thus $K=\varnothing$ if $F=0$. Then $K\subset X_S$, and

$$
X_S\ne\varnothing\quad\Longleftrightarrow\quad
F\ne0\quad\text{or}\quad v(b)>0\text{ for some }v\in V,\ 0\ne b\in A.
$$

Let $R=H^0(Y,\mathcal O_Y)$ be the Stein ring. Order the finitely many actual centers $p(v)=\{a\in R:v(a)>0\}$, $v\in V$, by inclusion, with $v(0)=+\infty$. There is a greatest actual center under each maximal ideal of $R$. For the distinct maximal elements $p_i$ of the actual centers put

$$
X_i=\{[v]\in X_S:p(v)\subseteq p_i\},\qquad O_i=\{[v]\in X_S:p(v)=p_i\}.
$$

The $X_i$ form a finite closed cover. For each nonzero $p_i$, $O_i$ is nonempty, and any continuous map from a closed subset of a metric space to $X_i$ extends over the space with all new points mapped into $O_i$. In particular every subspace between $O_i$ and $X_i$, inclusive, is an absolute retract for metric spaces.

If $\dim f(Y)>0$, $X_S\cap\mathbb P V_o$ is the disjoint union of the clopen branches $O_i$ indexed by the Stein closed points attained by nonzero places in $V$. It has the homotopy type of this finite discrete set, possibly empty. This concerns the center on the base, not closedness of the center on $Y$. If the image is a point, the closed-base-center space is $X_S$ itself.

**Ordinary homotopy models for the whole germ.**

**One Stein closed point.** In this case $X_S$ is homotopy equivalent to the nerve of all distinct nonempty $\mathbb P T_b$, with the CW topology on the realization. Use the empty nerve for the empty space. If $F=0$, the same holds after imposing on both the space and every piece any finite list of conditions

$$
v(a)\ge c_a h(v)\quad\text{or}\quad v(a)>c_a h(v),\qquad 0\ne a\in A,\quad c_a\in\mathbb R_{\ge0}.
$$

Discard empty pieces. Here $h(v)=v(D_{\rm amp})$, where $D_{\rm amp}$ denotes the pushforward of $D_T$ on the relative ample model of $-(K_T+\Delta_T)$; equivalently $h$ is the log discrepancy there for the pushforward of $\Delta_T$. This specifies the height, not an arbitrary PL normalization. For positive-dimensional base image, strict positivity on the nonzero pullbacks of generators of the base maximal ideal gives the closed-base-center case.

**Several Stein closed points, with zero the only actual center.** If $F\ne0$, $X_S$ strongly deformation retracts onto the common initial simplex $K$. If $F=0$, the space equals the special ray space of the localization at any one Stein closed point, so use the preceding nerve there.

**Several Stein closed points, with nonzero maximal actual centers.** Put $B=\bigcup_{i\ne j}(X_i\cap X_j)$ and take $M=B$ or $M=B\cup K$. For every

$$
M\cup\bigcup_i O_i\ \subseteq\ S'\ \subseteq\ X_S,
$$

the inclusion is a homotopy equivalence relative to $M$. Alternatively, replace each $X_i$ by any metric absolute retract containing a copy of $M\cap X_i$ as a closed subspace. Gluing by the same identifications on these marks gives the same homotopy type relative to $M$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
