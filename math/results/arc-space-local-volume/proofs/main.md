# Proof `R-Q04XX18K`

<!-- navigation -->
[Statement](../README.md) `R-Q04XX18K` · [Q-5GL6795T](../../../public-questions/local-volume-on-arc-space.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Normality and effectiveness give the map on top forms by extension from codimension one. Replacing $r$ by a multiple raises $\mathfrak n$ to the corresponding power. The arc-volume limits exist by de Fernex–Mustaţă, §4. On a regular curve, if the minimum uniformizer order is $q$, then $J(S)\ge q$, $V(S)=1/q$ and the correction is $q$ times the boundary coefficient at the point. The order-at-least-$q$ cylinder attains equality. Assume $n\ge2$.

Choose a component $D$ realizing $J(S)$. It is fat, meaning that its generic arc does not factor through a proper closed subvariety. Otherwise some nonzero $f$ would vanish identically along its arcs, so de Fernex–Mustaţă, Proposition 4.22, would give $J(D)\ge m\,\widehat{\operatorname{lct}}(f)$ for every $m$, impossible by positivity of the Mather threshold. Let $C_j=\operatorname{Cont}^{\ge j!}(\{e_D\ge j!\})$. The loci contain $D$ and decrease by taking powers. Each has only finitely many components containing $D$, all fat and hence maximal divisorial sets by de Fernex–Ein–Ishii, Propositions 2.12 and 3.5. Each such component lies in one at the preceding level. Since there are only finitely many choices at each level and chains of arbitrary length, we can choose an infinite nested chain. Each strict inclusion is detected by a function of finitely many jet coordinates, so it increases the jet codimension by at least one. This codimension is bounded by $J(D)$, so the chain stabilizes at the maximal divisorial set $W(qE)$ of $v=q\operatorname{ord}_E$.

For a nonzero nonunit $f$ let $d=e_D(f)$. For large $j$ divisible enough that $d\mid j!$, the order condition on $f^{j!/d}$ gives $v(f)\ge d$. Containment of $D$ gives the reverse inequality. Thus $e_D=v$.

On a smooth model carrying $E$, let $\widehat k_E$ be the order of the pulled-back top differentials in the canonical bundle. Comparing their $r$th tensor powers gives $r\widehat k_E=r\operatorname{ord}_E(K_Y-\pi^*(K_X+\Delta))+\operatorname{ord}_E(\mathfrak n)$. The divisorial jet formula gives

$$
J(S)\ge J(W(qE))=q(1+\widehat k_E)=A(v)+v(\mathfrak n)/r.
$$

Since minimum order is unchanged by closure, $e_S\le e_D=v$. Thus the corrected codimension is at least $A(v)>0$ and $V(S)\ge\operatorname{vol}(v)$. This proves the lower bound and the necessity of a divisorial minimizer for attainment.

For any competing valuation $u$, put $I_j=\{u\ge j\}$ and let $w$ be a prime divisor computing $\operatorname{lct}_{X,\Delta}(I_j)$. Since $I_j^p\subseteq\{w\ge p w(I_j)\}$, its Hilbert–Samuel multiplicity $e(I_j)$ gives

$$
A(w)^n\operatorname{vol}(w)\le\operatorname{lct}_{X,\Delta}(I_j)^n e(I_j)\le A(u)^n e(I_j)/j^n.
$$

The last bound tends to $A(u)^n\operatorname{vol}(u)$ by Cutkosky, Theorem 11.5, since the excellent normal ring is analytically unramified. Hence prime divisors suffice for approximation.

Write $\mathfrak a_j(v)=\{v\ge j\}$. For $v=\operatorname{ord}_E$ put $N=v(\mathfrak n)$ and require the arcs to have order at least $j$ on $\mathfrak a_j(v)$ and at least $N$ on $\mathfrak n$. For $N>0$ these two conditions amount to a single one: order at least $jN$ on $\mathfrak a_j(v)^N+\mathfrak n^j$. For $N=0$ omit the second condition. Containment of $W(E)$ forces the correction to be exactly $N/r$, and $J(S_j)\le J(W(E))$ for this cylinder $S_j$. By $\mathfrak a_j(v)^p\subseteq\{e_{S_j}\ge jp\}$ and $W(E)\subseteq S_j$, the volume lies between $\operatorname{vol}(v)$ and $e(\mathfrak a_j(v))/j^n$. Taking limits proves equality.

It remains to prove attainment when $v$ is a primitive divisorial minimizer. By Xu–Zhuang, Theorem 1.1, $\operatorname{gr}_vR$ has finitely many homogeneous generators, say $s$ generators of positive integral degrees dividing $d$. Set $j=sd$. For $\ell\ge2$ every monomial of degree at least $j\ell$ has a subproduct of degree exactly $j$. Indeed, group copies of each generator into blocks of degree $d$, leaving total remainder below $sd$. Removing $s$ blocks and iterating partitions the monomial into $\ell$ factors of degree at least $j$. Consequently $\mathfrak a_{j\ell}(v)=\mathfrak a_j(v)^\ell$. To see this in the local ring, subtract products of lifts representing the initial form. Each step raises the integral order strictly. By the fixed-germ Izumi estimate a sufficiently high remainder belongs to the prescribed primary ideal. Thus $e(\mathfrak a_j(v))/j^n=\operatorname{vol}(v)$ and the indicated single cylinder attains the infimum.

**Notes** The Nash contact condition fixes the correction at exactly $N/r$. The fat-component and codimension statements are those of de Fernex–Ein–Ishii. For the indicated base field use equation (21) and the proof of Proposition 4.22 in de Fernex–Mustaţă. Li–Xu work over $\mathbb C$. The attainment argument uses Xu–Zhuang and an explicit degree grouping argument to avoid imposing that restriction.

**References**

- [Question] [Zhuang, Question 6.21, p. 38](https://arxiv.org/abs/2307.10525v1) — Zhuang credits Chenyang Xu with communicating the question about local volume and arc spaces.
- [de Fernex–Mustaţă, 1506.06424v1, §4, (21), Proposition 4.22](https://arxiv.org/abs/1506.06424v1) — Volume, jet codimension and Mather threshold bounds.
- [de Fernex–Ein–Ishii, math/0701867v3, Propositions 2.12 and 3.5, Theorem 3.8](https://arxiv.org/abs/math/0701867v3) — Divisorial components and the jet formula.
- [Cutkosky, 1301.5613v2, Theorem 11.5](https://arxiv.org/abs/1301.5613v2) — Asymptotic multiplicity for analytically unramified local rings.
- [Comparison] [Li–Xu, 1604.05398v5, Theorem 1.2](https://arxiv.org/abs/1604.05398v5) — Characterization by K-semistable Kollár components over the complex numbers. Background only.
- [Xu–Zhuang, 2205.10915v2, Theorem 1.1 and §2](https://arxiv.org/abs/2205.10915v2) — Finite generation for a normalized volume minimizer over any algebraically closed field of characteristic zero.
- [Blum–Liu, 1802.09658v2, Theorem 20](https://arxiv.org/abs/1802.09658v2) — The Izumi estimate on a fixed klt germ.
