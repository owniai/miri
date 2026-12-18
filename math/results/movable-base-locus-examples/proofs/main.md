# Proof `R-762GFA9D`

<!-- navigation -->
[Statement](../README.md) `R-762GFA9D` · [Q-UOY5W3ZT](../../../public-questions/diminished-base-loci.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-B1F7SVFI](../../marked-cremona-steps/proofs/main.md) — Realize the positive Cremona steps by actual curves on one blowup.
<!-- /inputs -->

**Argument** We use two families of divisor classes $x_t$ and $y_t$ on a threefold and a surface. On $2\le t\le3$ both classes are pseudoeffective only at $s=\sqrt5$. This will force the coefficients of sections on a projective bundle to vanish along a dense family of curves on the threefold.

**The threefold.** Let $Z$ be the blowup of twelve very general points of $\mathbf P^3$ over $\mathbf C$, grouped into blocks $A,B,C$ of four. Write $(d,m_A,m_B,m_C)$ for $dH-\sum_I m_I\sum_{i\in I}E_i$, with $H$ the pullback of a hyperplane and $E_i$ the exceptional divisors. Set

$$
p=(12,7,3,2),\qquad q=(4,3,1,0),\qquad x_t=p+tq.
$$

Use the reflections of the realization lemma and put $M=s_As_Bs_C$, acting first at $C$. The step at $I$ adds $2d-4m_I$ to both $d$ and $m_I$. It preserves the closed movable and pseudoeffective cones and the form $[D,D']=2dd'-4\sum_I m_I m_I'$. Substitution gives $Mv_\pm=(9\pm4s)v_\pm$ for $v_\pm=p\pm sq$. These eigenvectors span a plane of signature $(1,1)$; its orthogonal complement is negative definite, so the iterates there are bounded. Thus

$$
(9+4s)^{-n}M^nH\longrightarrow\frac{[H,v_-]}{[v_+,v_-]}v_+.
$$

The coefficient is positive, so $x_s=v_+$ is in the closed movable cone. In $x_t=(1+t/s)v_+/2+(1-t/s)v_-/2$ the second coefficient is negative for $t>s$. Then the degree of $M^{-n}x_t$ is eventually negative since $v_-$ has positive degree. This excludes pseudoeffectivity, as degree is intersection with $H^2$.

Start with the line through the first two points of $A$ and repeat $C,B,A$ on curves. The sum of the multiplicities stays twice the degree. At degree $\delta$ the step at $I$ adds $\gamma=\delta-\sum_{i\in I}\mu_i$ to each multiplicity in $I$ and $2\gamma$ to the degree. If $\gamma>0$, the next block has total multiplicity at most $2\delta-(\delta-\gamma)=\delta+\gamma<\delta+2\gamma$. This proves positivity by induction from $\gamma=1$. The realization lemma gives curves $C_n$ on the fixed target after $n$ cycles, of strictly increasing degrees. Invariance of the pairing gives

$$
x_s\cdot C_n=(M^{-n}x_s)\cdot C_0=(9+4s)^{-n}(-2-2s)<0.
$$

Their union is dense by the same lemma.

**The surface.** On the blowup $Y$ of eleven very general points of $\mathbf P^2$ let $h$ be the pullback of a line and $e_i$ the exceptional classes. Put

$$
a=h-e_9-e_{10}-e_{11},\qquad b=3h-2e_1-\sum_{i=2}^8 e_i.
$$

Both have square $-2$ and $a\cdot b=3$. Reflection $s_a(z)=z+(z\cdot a)a$ preserves the nef cone: the plane Cremona transformation lifts to an isomorphism between the marked blowups, and very general markings have the same effective cone and hence the same nef cone, as in Lesieutre, §3. The reflection in $b$ does too, since $h-e_2-e_3-e_4$ is sent to $b$ by the steps at $(1,5,6)$ then $(1,7,8)$. The product $s_as_b$ acts by $\left(\begin{smallmatrix}8&-3\\3&-1\end{smallmatrix}\right)$ on $a,b$ and fixes their orthogonal complement. Its expanding eigenvector $u=(3+s)a+2b$ is nef by iteration of $h$, because the coefficient of $u$ is $(h\cdot u')/(u\cdot u')>0$ for $u'=(3-s)a+2b$. Set $y_t=5a+t(3a+2b)$. Then $u\cdot y_t=10(t-s)$, so pseudoeffectivity requires $t\ge s$, and $y_s=su$ is nef.

**The eightfold.** On $Z\times Y$ write $L_t=x_t\boxplus y_t$ for the sum of the two pullbacks. The endpoint divisors $L_2,L_3$ are integral. Take the bundle of one-dimensional quotients

$$
\pi\colon X=\mathbf P_{Z\times Y}\big(\mathcal O(L_2)^{\oplus2}\oplus\mathcal O(L_3)^{\oplus2}\big)\longrightarrow Z\times Y
$$

and let $D$ be a Cartier divisor for $\mathcal O_X(1)$. Then $X$ is smooth, projective and rational of dimension $3+2+3=8$. For each $i=2,3$ the two coordinate sections of $D-\pi^*L_i$ have common zero set of codimension two in every fibre. Thus these classes are movable. Pullback by either projection and by $\pi$ preserves movability, and a nef class is a limit of ample classes. Hence

$$
D=(3-s)(D-\pi^*L_2)+(s-2)(D-\pi^*L_3)+\pi^*L_s
$$

lies in the closed movable cone.

Choose ample Cartier divisors $F,J$ on $Z,Y$ sufficiently positive that $P=D+\pi^*(F\boxplus J)$ is ample. In the line-bundle case of Fulger–Ray's definition,

$$
\mathbf B_-(D)=\bigcup_{j\ge1}\mathbf B(jD+P),\qquad
\mathbf B(jD+P)=\bigcap_{m\ge1}\operatorname{Bs}|m(jD+P)|.
$$

A section of $m(jD+P)$ is a sum of monomials in the four fibre coordinates. Let $k_i$ be the combined exponent of the two coordinates for $L_i$, put $N=k_2+k_3=m(j+1)$ and $t=(2k_2+3k_3)/N$. By the symmetric power formula the coefficient is a section on the base of

$$
k_2L_2+k_3L_3+m(F\boxplus J)
=N\left[\left(x_t+\frac F{j+1}\right)\boxplus\left(y_t+\frac J{j+1}\right)\right].
$$

For a nonzero coefficient both factor classes in brackets must be pseudoeffective, by restriction to general fibres of the projections. As $j\to\infty$, this forces $t\to s$ uniformly in $m$ and the monomial: any other limit point in $[2,3]$ would give a second parameter at which both unperturbed classes are pseudoeffective.

Fix $n$. For all sufficiently large $j$ the first factor then has negative intersection with $C_n$. Every coefficient vanishes on $C_n\times Y$, by restricting to $C_n\times\{y\}$ for each $y\in Y$. This holds for every $m$, so $\pi^{-1}(C_n\times Y)\subset\mathbf B(jD+P)$. These inverse images have dense union since $\pi$ is open. On the other hand each $jD+P$ is big, so its stable base locus is proper. Countably many such closed subsets cannot cover $X$ over $\mathbf C$.

**References**

- [Question] [Fulger–Ray, Definition 2.1 and the paragraph following it, pp. 2–3](https://arxiv.org/abs/2303.13201v1) — The closedness question concerns line bundles, not just real divisor classes.
- [Method] [Lesieutre, Lemma 2.2 and §3, pp. 3–5](https://arxiv.org/abs/1212.3738v2) — The marked plane Cremona action preserves nefness at very general configurations.
- [Comparison] [Jihao Liu, liuxiv 2612.0040v1, Theorem 1.1 and Proposition 5.5](https://jihaoliu.org/abs/2612.0040/) — Liu's fivefold has a pseudoeffective Cartier divisor with proper dense diminished base locus containing a prime divisor. Here the two copies of each summand put the integral class in the closed movable cone.
