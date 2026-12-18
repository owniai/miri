# Proof `R-ZVG2NML9`

<!-- navigation -->
[Statement](../README.md) `R-ZVG2NML9` · [Q-E01KK1C7](../../../public-questions/liouville-minimizers.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** On the unit round sphere of area $4\pi$ let $G$ have mean zero and satisfy $-\Delta G=2\pi\delta-1/2$. Thus $G(x,y)=\log(1/d(x,y))+O(1)$. Put $m=e^{\sum_i\chi_iG(z_i,\cdot)}dA$, $a=4-\sum_i\chi_i=5/2$, $b=a/2$. In each of $k$ disjoint closed caps $B_j$ of small fixed radius place two marks of weight $1/2$ at opposite displacements $e^{-L_j}$ from its center on a fixed arc. Split the remaining weight $3/2-k$ among at least $2k$ negative marks away from the caps, with distinct weights and four of their points off any common generalized circle. Then $b<\min(2,\min_i(2-\chi_i))$.

For probabilities define $F=D_m-bP$ with $D_m(\rho)=\int\log(d\rho/dm)d\rho$, $P=\iint G\,d\rho^2$. For each fixed configuration $\sup_y\int e^{\beta G(x,y)}dm(x)<\infty$ for $\beta<3/2$ by Hölder near each positive mark. Choosing $b<\beta<3/2$, entropy duality and Jensen give $\beta P\le D_m+C$, first on upper truncations. On an entropy sublevel the densities $u=d\rho/dm$ are uniformly integrable, so masses of small balls tend uniformly to zero. Integrate $\beta G_+u\le u\log^+u+e^{\beta G_+}$ over $d(x,y)<\epsilon$ against $dm(x)d\rho(y)$. The first term vanishes uniformly by the ball bound and the second by slightly increasing $\beta$. Hence $P$ is continuous on those sublevels, so $F$ attains its minimum also under each closed constraint $\rho(B_j)\ge2/3$.

For mean-zero $h\in H^1$ put $\|h\|^2=(2\pi)^{-1}\int|\nabla h|^2dA$. Then $\langle h,G*\rho\rangle=\rho h$ and $\|G*\rho\|^2=P(\rho)$ by Green's formula first for bounded area densities and then by upper truncation, since $|G|$ is integrable against $\rho^2$. All exponential moments of $h$ under $m$ are finite by Moser–Trudinger and $dm/dA\in L^{1+\eta}$ for some $\eta>0$. Thus entropy duality gives the Liouville functional
$\tfrac12\|h\|^2-a\log\int e^hdm=\inf_\rho\{\tfrac12\|h-aG*\rho\|^2+aF(\rho)\}$.
The unique optimizing density for fixed $h$ is proportional to $e^h$. This identifies the two sets of minimizers bijectively. The resulting area densities lie in some $L^p$, $p>1$, hence the potentials are continuous by elliptic regularity and smooth off the marks.

Call the constrained minimum $M_j$. A uniform cap test at radius $\delta_j=e^{-L_j}$ has $D_m=L_j+O(1)$ and $P=L_j+O(1)$ by rescaling. Conversely $F(\rho)\ge-\log\int e^{bG*\rho}dm$. In the inner half of a cap carrying at most $2/3$ mass, sources outside that cap contribute boundedly. Jensen on the inside sources gives one additional singularity of exponent at most $2b/3$, uniformly integrable with the two marks since $1+2b/3<2$. Outside the inner caps use $b<2$. At most one cap can carry more than two thirds of the mass. In that cap use exponent $b$. Within radius $4\delta_j$, rescaling separates the two marks and $b+1/2<2$ bounds the integral by $C\delta_j^{-1/4}$. Each outer dyadic annulus of radius $R$ contributes at most $CR^{-1/4}$. Consequently $|M_j+L_j/4|\le C$ uniformly, while laws without a heavy cap have $F\ge-C$.

Near-identity smooth diffeomorphisms taking nearby marked configurations to one another preserve the caps. Their log Jacobians and the changes of all log distances are uniformly small, so comparison in both directions proves continuity of the minima. Fix $L_1$ large and vary the others by $\pm B$, $B>8C$. The components $M_j-M_1$ have opposite signs on opposite faces. The multidimensional intermediate value theorem equalizes them. The common minimum is below the cost of any law without a heavy cap. Since the constraints are disjoint, they give distinct global minimizers. An isometry must preserve the individual negative marks by their distinct cone angles. The four chosen points exclude every nonidentity Möbius or anti-Möbius map, giving the stated multiplicity.

**Notes** This answers the question about uniqueness under the strict inequalities alone. The conditional concentration assertion assumes uniqueness. Multiple global minimizers need not receive equal limiting probabilities.

**References**

- [Question] [Lacoin–Rhodes–Vargas, §2.3, pp. 1049–1050](https://doi.org/10.5802/afst.1713) — footnote 12 and (2.29), uniqueness under (2.25).
