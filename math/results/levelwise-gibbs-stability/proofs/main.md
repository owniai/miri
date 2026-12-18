# Proof `R-USRC18A2`

<!-- navigation -->
[Statement](../README.md) `R-USRC18A2` · [Q-WPRCOJLG](../../../public-questions/levelwise-gibbs-polystability.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-QJOC2GXO](../../basis-threshold-interpolation/proofs/main.md) — Product valuation upper bound of the determinant threshold by its basis threshold.
<!-- /inputs -->

**Argument** Blow up $[1:0:0]$ on $\mathbb P^2$. For exceptional curve $E$, strict transforms $D,F_1,F_2$ of the coordinate lines and $C$ of $\sum Z_i=0$, take $\Delta=(36D+33E+32F_1+32F_2+2C)/40$. Here $D$ is the line $Z_0=0$ and $F_i$ are the other two lines. The boundary has simple normal crossings, $L=(9/40)(2H-E)$ is ample and a connected automorphism fixes all four lines downstairs. Thus it is trivial. Degrees are multiples of 40. Write $s=9/40,a=4/40,c=8/40,e=2/40$. In torus coordinates $z=Z_0/Z_1,w=Z_2/Z_1$ the monomials have $0\le p\le m$, $0\le q\le2m-p$. The mean normalized exponents are $u=s(4m+2)/(9m+6)$, $v=s-u/2$. The divisor $D$ bounds $\delta_k$ by $a/u$. Blowing up $D^N$ gives the same upper bound for $\gamma_k$.

For $0<b<a/u$ split log squared radii $(x,y)$ into unit boxes. Rescale each to fixed annuli. Write $H_1=\max(0,x,y)$, $H_2=\max(0,y)$. The two generated hyperplane and pencil metrics have weights $H_1,H_2$ up to bounded errors. Against cylinder volume the adapted density is comparable to $\exp(ax+cy-s(H_1+H_2)-eH_1)|1+z+w|^{-2e}$, by the two coordinate discrepancies and the norm of $C$. The determinant inverse power contributes $\exp(bs(H_1+H_2))$ per point besides the raw polynomial inverse power. A determinant monomial of maximum radial weight has no cancellation and its weight is at least the permutation mean. Successively factoring in each variable and applying Hölder to the roots bounds inverse moments by inverse powers of the chosen coefficients, since the total weighted degree is at most $2bs+e<1$.

For the one-variable estimate, divide each root factor by the maximum of one and the modulus of the root. The inverse power of each normalized factor is uniformly integrable on the annulus at every exponent below two, and the coefficients of their product are bounded by binomial constants. Thus one may retain any chosen coefficient and iterate, also taking a largest radial term for the line factor. The remaining radial decay exponent per point is $(1-b)s(\max(0,x,y)+\max(0,y))+e\max(0,x,y)+(bu-a)x+(bv-c)y$. Its values on the four rays are $a-bu,c-bv,s+e-a-b(s-u),2s+e-a-c-bv$, on $(-1,0),(0,-1),(1,0),(1,1)$ respectively. All are positive by substitution (at $b=a/u$ the first vanishes). Summing boxes gives integrability. The product valuation inequality gives $\gamma_k\le\delta_k$. The limit is one, precluding K-polystability with finite group.

**Notes** The coefficient estimate needs only fixed-degree constants. The example has a nonempty boundary. It leaves the uniform criterion intact. The quantifiers in ABS Definition 2.1 distinguish the two equivalences of Conjecture 1.1. This example addresses only the first.

**References**

- [Question] [Andreasson–Berman–Svensson, Conjecture 1.1 and Definition 2.1](https://arxiv.org/abs/2511.16173v4) — The nonuniform quantifier in the first equivalence.
- [Liu–Xu–Zhuang, Theorem 5.2 and first paragraph of its proof](https://arxiv.org/abs/2102.09405v3) — K-stability implies $\delta>1$. With finite automorphism group K-polystability implies K-stability.
