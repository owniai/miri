# Proof `R-FTOV709Z`

<!-- navigation -->
[Statement](../README.md) `R-FTOV709Z` · [Q-S163E8KM](../../../public-questions/deterministic-convergence.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Let $m$ be spherical probability, $q$ normalized squared chordal distance, $N=2k+1$ and $b=-\beta\in(0,1)$. With volume proportional to $fm$, Vandermonde in unit lifts gives density proportional to $W=\prod_{i<j}q_{ij}^{-b/k}\prod_i f_i^{1-b}$ relative to $m^N$. Indeed the induced squared norm at each row gains $f^k$.

For $0<t\le1$ set $Q=\min(1,q/t)$ and $p=bN/(2k)<1$ for all sufficiently large $k$. The product $\prod_{i<j}Q_{ij}^{-b/k}$ is the geometric mean of the $N$ stars $\prod_{j\ne i}Q_{ij}^{-p}$. For $0\le g\le1$ with $mg\le C_0t$, multiply by $\prod g_i$ and use the arithmetic mean bound. Integrating the leaves first costs at most $(C_0+(1-p)^{-1})t$ per leaf since $q(x,\cdot)$ is uniform on $[0,1]$. The same bound applies to the center. At $t=1$ this proves eventual finiteness for any fixed negative temperature parameter in the asserted range, by rescaling the bounded density. Nonnegative inverse temperatures are immediate.

Fix $s\ge2$, $0<\eta<1/2$. Center $s$ equal caps $q\le t$ on a cyclic orbit on the equator. Distinct caps have mutual squared distance at least $d>0$ for small $t$. For a prescribed compact interval $[b_0,b_1]\subset(0,1)$, choose a cyclically invariant smooth $t^{2/(1-b_1)}\le f\le1$ equal to one on the inner caps $q\le t/4$ and minimal outside the caps. Then $g=f^{(1-b)/2}$ has $mg\le(s+1)t$. This holds uniformly since $g\le t$ outside, and $1-p$ stays positive uniformly at large levels. With $u$ points outside and $v$ pairs in distinct caps,
$W\le t^{-bN}t^u(t/d)^{bv/k}\prod Q_{ij}^{-b/k}\prod g_i$.
If no cap holds more than $(1-\eta)N$ points, either $u\ge\eta N/2$ or the largest cap holds at least $N/(2s)$ points and the others together at least $\eta N/2$, giving $v\ge\eta N^2/(4s)$. Thus the mass here is at most $C^Nt^{(1-b+c)N}$ for one $c>0$ throughout the interval since $b\ge b_0$, using $t\le d^2$. All labels in one inner cap give mass at least $4^{-N}t^{(1-b)N}$. Fix $t$ so $4Ct^c<1$. The disjoint dominant-cap events have limiting probability $1/s$ each. A continuous function in $[0,1]$ equal to one on the first cap and zero on the others separates these events, excluding deterministic convergence on every subsequence.

**Notes** The numbered conditions and the additional convergence assertion are distinct. The printed text permits an arbitrary positive volume. The example does not impose positive Ricci curvature or concern the endpoint. It does not refute the open-interval large deviation conjecture.

**References**

- [Question] [Berman, Math. Ann. 388 (2024), pp. 4384–4386, Conjecture 1.1](https://doi.org/10.1007/s00208-023-02627-5) — additional subsequential convergence assertion. Page 4386 places it after the two numbered conditions and allows an arbitrary volume form.
