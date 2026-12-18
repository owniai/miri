# Critical determinant laws on curves, klt pairs with symmetry and toric varieties `R-85JOMVK3`

<!-- navigation -->
[T-UN2F9END](../../theory/determinant-energies-and-probability-limits.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** For $N=h^0(kL)$ use the energy $H_k=-(kN)^{-1}\log\|\det\|^2$ for an orthonormal basis in the specified metric and reference probability $\nu$. Write $\sigma_N$ for the empirical law, and set $F_b=D_\nu-bE$ on finite-entropy laws, infinity elsewhere. On a connected smooth polarized curve of degree $d$, genus $g$, with smooth positive metric and reference, the integrability threshold of $e^{NbH_k}$ for large $k$ is $2k/N$, where $N=kd+1-g$. Suppose $b_k\to 2/d$ with $\eta_k=1-Nb_k/(2k)>0$. The normalized empirical laws have a speed-$N$ LDP **if and only if** $c_k^*=N^{-1}\log(1/\eta_k)$ has a limit in $[0,\infty]$.

For a finite limit $c$, the unnormalized measures have cost $\overline F_{2/d}(\rho)-c\mathbf1_{\{\rho\ \mathrm{is\ Dirac}\}}$, where the bar denotes weak lower semicontinuous relaxation. Consequently $N^{-1}\log Z_k\to\max(-\inf F_{2/d},c+\max_p B(p))$. For infinite limit, multiply the unnormalized measures by $\eta_k$. The cost then equals $\overline F_{2/d}$ on point masses and infinity elsewhere. In particular with $Z_k$ the mass before this multiplication, $N^{-1}\log Z_k-c_k^*\to\max_p B(p)$ in the infinite case, where $B(p)=-\overline F_{2/d}(\delta_p)=1+R(0,0)+\log(\pi f(0))$ in the local coordinates below.

In any dimension take a normal projective klt pair $(X,\Delta)$ of positive dimension with effective rational boundary, an ample rational $L$, a continuous semipositive metric and a probability $\nu$ adapted to a continuous metric on $-(K_X+\Delta)$. Thus on the regular locus the volume density is given by the metric times the boundary poles in local frames. Use all Cartier orders of $L$. Let $b_k\to b>0$. Assume that a connected complex reductive algebraic group $G$ with finite action kernel preserves $\Delta$ and linearizes the Cartier generator of the polarization, allowing a finite central cover. Assume coercivity modulo $G$, in the sense that for some $a>0$ and $C<\infty$,

$$
F_b(\rho)\ge a\inf_{g\in G}E(g_*\rho)-C
 \qquad (\rho\text{ of finite entropy}).
$$

This includes the case of a rational klt boundary $\Delta'\ge\Delta$ for which $-(K_X+\Delta')\sim_{\mathbb Q} bL$ and $(X,\Delta')$ admits a KE metric. It is preserved on taking the product with any polarized klt pair of entropy threshold strictly above $b$, using the sum polarization and sum boundary. Here the entropy threshold is $\sup\{t:tE\le D+C_t\}$.

Under this hypothesis, for all large orders integrability is equivalent to positivity of the finite list of radial gaps below. At any $b$ strictly below the entropy threshold the ordinary cost $F_b$ holds. At the entropy threshold $b$ let $\gamma_k$ be the smallest root of the radial gaps, the exact integrability threshold for large $k$. For $b_k<\gamma_k$ tending to $b$ the normalized empirical laws have a speed-$N$ LDP **if and only if**

$$
c_k=N^{-1}\log^+\frac{1}{\gamma_k-b_k}
$$

has a limit $c\in[0,\infty]$. The unnormalized cost for finite $c$ is $\overline F_b(\mu)-c\,j(\mu)$, where $j$ is a nonnegative integer on the finite-cost locus computed below from the projective span of the support. In particular the ordinary relaxed cost holds at every integrable fixed critical temperature. For $c=\infty$ multiply by $(\gamma_k-b_k)^\ell$, with $\ell$ the maximum of $j$ on $\{\overline F_b<\infty\}$. The cost becomes $\overline F_b$ on $j=\ell$ and infinity elsewhere. The log mass per particle after any indicated rescaling tends to minus the minimum cost. Subtract the minimum for normalized probabilities.

For **every toric** $(X,\Delta,L)$ with invariant boundary, choose an invariant Cartier representative of the Cartier generator and divide its polytope by the index. Write the result as $\Pi=\{m:\langle m,u_F\rangle\ge-h_F\}$ with primitive inward facet normals. Let $d_F$ and $d_{F,k}$ be the values of $h_F+\langle m,u_F\rangle$ at the volume barycenter of $\Pi$ and the mean of $k^{-1}(k\Pi\cap M)$ respectively, where $M$ is the character lattice and $\Delta_F$ is the boundary coefficient at $F$. Put

$$
b=\min_F\frac{1-\Delta_F}{d_F},\qquad e_F=1-bd_F.
$$

If $e_F>0$ set $r_F=0$. Otherwise let $r_F$ count facets $H\ne F$ with $e_H=0$ such that some $m\in M$ pairs with $u_F,u_H$ by $-1,1$ respectively and with every other normal by zero. Then the preceding LDP applies at this $b$, the limiting threshold, and for all large orders the exact integrability threshold is

$$
\gamma_k=\min_F\frac{1-\Delta_F-r_F/N}{d_{F,k}} .
$$

No torus invariance of the metric or volume is required. The same formula holds after adjoining the strictly subcritical factor above, with $N$ the full product dimension of sections.

For $X=\prod_j\mathbb P^{n_j}$ with $n_j\ge1$, $L=-K_X$ and smooth positive reference, set $d_*=\max_j n_j$. At $b=1$ the exact large-order threshold is $\gamma_k=1-d_*/N$, $\ell$ counts factors of dimension $d_*$ and $j(\mu)$ on the finite-cost locus counts those among them whose marginal is supported on some hyperplane. The same formulas hold on adjoining a strictly subcritical factor.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
