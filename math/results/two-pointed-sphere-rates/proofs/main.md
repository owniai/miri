# Proof `R-5OIZ8QSN`

<!-- navigation -->
[Statement](../README.md) `R-5OIZ8QSN` · [Q-EGOC1SBM](../../../public-questions/empirical-rate-on-the-zero-moment-fibre.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WGJFCTM8](../../random-ordering-entropy-bound/proofs/main.md) — Control the interaction uniformly in both shifts.
- [R-T0TP8NUB](../../rotational-logistic-profile/proofs/main.md) — Identify the angular minimizers and logistic profile.
- [R-PAPI18RK](../../uniform-orbit-chart/proofs/main.md) — Transfer between regular fibres and tubes.
- [R-S4VYZ1FP](../../moving-moment-fibres/proofs/main.md) — Obtain the lower bound at graph targets.
<!-- /inputs -->

**Argument** Use $J,G,\psi,B,H$ from the cylinder minimization result, with $H$ relative to $\lambda$. For the marked reference take the three copies with equal weights from the random-order estimate.

*Cylinder density.*

Then $\mathfrak m=\tanh(x/2)$ and $d\nu=C_a e^{-2a\psi}d\lambda$ by substitution. With $g$ minus the log squared chordal distance and $\sigma^2$ denoting integration against $\sigma\otimes\sigma$,

$$
g(u,v)=\psi(x)+\psi(y)-G(u-v),\quad E(\sigma)=a(\sigma^2g-1),\quad
 F(\sigma)=c_a+H(\sigma)-2a\sigma\psi+2a\sigma^2G ,
$$

where $H$ is entropy relative to $\lambda$. Then $dd^c_zg=\omega-\delta_w$ and $\omega g=1$ for probability Fubini–Study area. Pair the mean-zero potential $-2a\int(g-1)d\sigma$ with $-\sigma/2$ as in Andreasson–Berman–Svensson, (3.14). A finite $D_\nu$ implies finite first moment in $x$ by exponential tails. The integral of $J$ is finite by the random-order entropy bound. Truncating densities on bounded cylinders and smoothing extends the identities to all finite-entropy laws. All mixed kernel integrals converge by domination for truncation and local integrability for smoothing, giving Dirichlet convergence by the identity for differences.

Use $[K]_N=\sum_{i\ne j} K(u_i,u_j)/(N(N-1))$. The Vandermonde formula gives

$$
N^{-1}\log(d\Omega/d\lambda^N)
       =-c_a+2a(t_N-1)\widehat\mu\psi-\tfrac{a t_N}2[|x-y|]_N+a t_N[J]_N+o(1).
$$

Indeed with Hilbert volume $\omega$ the squared determinant is $e^{-\sum_{i<j}g(u_i,u_j)}\prod_{j=0}^{2\ell}N\binom{2\ell}j$. The log product divided by $kN$ tends to $a$ by Stirling. The change to $\nu$ costs $O(\log N/k)$ uniformly, since $d\nu/d\omega$ is bounded below and every unit section for $\omega$ has squared sup norm at most $N$ by symmetry. Thus all Gram eigenvalues lie in $[c,N]$.

*Compactness after splitting at the median*

For a centered law $\mu$ on the cylinder of finite first moment split it into ordered halves, each renormalized to a probability $q_-,q_+$, sharing a median atom if needed. Write $b_\pm$ for integer roundings of their medians, and $\rho$ for the marked probability with mass $1/2$ on each outer copy, given by the corresponding halves translated by $-b_\pm$. Denote the translated coordinate by $y$. Direct expansion gives

$$
\begin{aligned}
 R(\mu)&=a(\mu^2|x-x'|-\mu|x|)
 =\tfrac a4\sum_\pm q_\pm^2|x-x'|-aW(\mu),\\
 W(\mu)&=q_+(-x)_++q_-(x)_+
       =2\sum_\pm\int_0^\infty (\mu\{\pm x>t\}-1/2)_+dt .
\end{aligned}
$$

The moment condition gives $\mu\{\pm x>t\}\le(1+e^{-t})/2$. Thus $W$ is bounded and continuous along weakly convergent sequences on the sphere by dominated convergence, vanishing at $\sigma_*$. These conclusions on limits persist for tuples translated by at most $1/N$ from the zero level, using $e^{1/N-t}$ in the bound. In particular $R\ge c\rho|y|-C$.

For finite entropy, with $K_b$ the kernel restoring the two shifts, the disjoint halves yield

$$
F(\mu)=c_a-\log3+D_\tau(\rho)-2a\rho^2K_b
             +R(\mu)-2a\mu B-\rho\log(\pi(1+y^2)).
$$

Here the unused middle copy accounts for $\log(3/2)$ in $D_\tau$. Thus $F$ controls $D_\tau(\rho)+\rho|y|$ up to constants. On a bounded sublevel extract a weak limit of $\rho$ and limiting shifts. For bounded shifts, after restoring them the limiting halves are ordered, since order is closed for the product of their laws. Finite entropy excludes mass at the cut. The lower bound at the limit is $F$ by the random-order estimate, the splitting identity and sublinear growth of the logarithm. If either shift escapes, half the mass reaches a pole. Centering forces the other half to the opposite pole. The limiting kernel of the random-order estimate has no cross term, and $\mu B,W\to0$. Thus with $r_\pm$ the limiting translated halves,

$$
\liminf F(\mu)\ge c_a-\log2+\tfrac12\sum_\pm\mathcal I(r_\pm)\ge A .
$$

For the reverse bound place two equal copies of a symmetrically truncated radial logistic law at opposite translations tending to infinity. They are centered and approach equality after removing the truncation by exponential decay. Any minimizing sequence has a split limit. Bounded shifts would give a finite-entropy minimum, already excluded. This proves $\inf F=A$, strict inequality at every ordinary finite-cost point and the envelope assertion.

*Large deviations on the zero moment fiber*

Write $T_t$ for simultaneous translation by $t$ in $x$. Off the poles $M$ is strictly increasing along each orbit from $-1$ to $1$. In the coordinates $(z,t)\mapsto T_t z$ from the zero level the density relative to $d\Omega_0(z)\,dt$ is

$$
\tfrac12\widehat\mu_z(1-\mathfrak m^2)\exp\{2a(t_N-1)N\widehat\mu_z(\psi(x+t)-\psi(x))\}
$$

by the cylinder density and the transverse derivative at zero. Pole and collision sets are null by the flow boxes in the orbit chart. The prefactor lies in $[1/(2N),1/2]$ since at a vertex of the centered cube $[-1,1]^N$ all but one entries are endpoints and the last is zero. Hence

$$
\Omega_0(E)\le C N^2\,\Omega\{T_t z:z\in E,\ |t|\le 1/N\}.
$$

For a relatively open empirical event containing $\sigma$ of finite entropy, apply the moving-fibre comparison at $\beta=0$ to the event with $|h_k-E(\sigma)|<\epsilon$. The factor $e^{Nt_Nh_k}$ then gives a lower bound $-F(\sigma)$ for the log mass per point by letting $\epsilon\downarrow0$. Open infima are unchanged by relaxation.

*The median and the two translations.*

For tuples in the tube estimate, denote the middle coordinate by $x_0$. Then $|x_0|\le\log N+1$ by the tail bound of the median argument since at least $(N+1)/2$ points lie on its outer side. Let $q_\pm$ be the probability laws of the two groups of $\ell$ points. Write $b_\pm$ for their lower medians rounded to the nearest integers, $b_0=0$, $|b|=|b_-|+|b_+|$. Mark the three groups and let $\rho_N$ be the empirical law in $y=x-b_i$ on copy $i$. Put $S=N^{-1}\sum_{j\ne 0}|x_j|$, where $0$ labels the middle point.

Each upper coordinate occurs $\ell+1$ times with positive sign in the cross distances and each lower one as often with negative sign. Thus for $t=t_N$ the radial cost in the cylinder density is exactly

$$
\begin{aligned}
 R_N/a&=\tfrac t2[|x-x'|]_N-(t-1)\widehat\mu|x|\\
 &=\tfrac{t\ell}{4N}\sum_\pm q_\pm^2|x-x'|+\eta_N S
   -\tfrac{t(\ell+1)}{2\ell} W(\widehat\mu)+\eta_N |x_0|/N .
\end{aligned}
$$

Indeed $NW$ counts twice the total distance of outer labels on the wrong side of zero plus $|x_0|$. This formula isolates the only weakly confined directions.

For fixed $b$ integrate against $\tau^N$ retaining just the tuples whose restored coordinates give those marks and shifts. Almost every original tuple has a unique assignment. Including the sum over marks, the reference change contributes $\log3+\rho_N\log(\pi(1+y^2))$ per point. By the cylinder density the normalized log integrand is $at[K_b]_N-U_N+o(1)$, where
$U_N=c_a-\log3+R_N-2a(t-1)\widehat\mu B-\rho_N\log(\pi(1+y^2))$.
The first term of the radial identity on the second line controls $\rho_N|y|$ up to constants by the median property, and $S\ge(\ell/N)|b|-\rho_N|y|$. Hence for small fixed $\kappa>0$

$$
V_N=U_N-\kappa\eta_N|b|\ge c\rho_N|y|-C,\qquad
 \sum_{b\in\mathbb Z^2} e^{-N\kappa\eta_N|b|}\le C e^{2N\chi_N}.
$$

When $\rho_N|y|$ is bounded, $a\eta_NS-\kappa\eta_N|b|\ge-o(1)$.

*The large deviation upper bound.*

In what follows we subtract $2\chi_N$ from every log mass per point until normalization. By the random-order estimate and the reserved weight estimate, $\rho_N|y|>L$ contributes at most $C-cL$ in upper limit. On the remaining weakly compact set of laws, cover by balls of radii decreasing so slowly that their number is $e^{o(N)}$. By summing the reserved weights it suffices to bound the supremum over shifts and balls with $V_N$ in place of $U_N$. Select contributions within a factor two of this supremum. Along a subsequence realizing the upper limit, pass to limits of all shift differences in the extended line and a uniform weak limit $q$ of the marked empirical laws in the selected sets. With limiting kernel $K$, the random-order estimate gives the upper bound
$-\liminf_N\inf V_N-(D_\tau(q)-2a q^2K)$.
Infinite entropy gives $-\infty$. Otherwise take tuples approaching the infima along a further subsequence. Tightness gives the sphere limit by restoring finite shifts and sending diverging copies to the corresponding poles. The middle label disappears, the logarithmic correction converges by the moment bound and $W$ converges by the median argument. Since $t\ell/(4N)\to1/4$, the radial identity gives the same lower bound on the limiting radial cost as the splitting identity. Consequently the split cost formula and the escape bound give at most $-F(\sigma)$ for bounded shifts with sphere limit $\sigma$, and at most
$-c_a+\log2-\tfrac12\sum_\pm\mathcal I(r_\pm)\le-A$
for escaping shifts, with sphere limit $\sigma_*$. This proves the upper estimate $-A$ for the whole space.

For a closed event avoiding $\sigma_*$ the tube has uniformly bounded shifts at fixed $L$, since every escaping subsequence would force convergence to $\sigma_*$ and the tube widths vanish. Thus the finite shift sum costs $o(1)$ before subtraction. As all limits of the tube lie in the closed event, for $\chi_N\to \chi$ we obtain at most $-\inf F-2\chi$ on that event after letting $L\to\infty$, with the infimum taken over the event.

*The lower bound at the limiting measure.*

Consider any neighborhood of $\sigma_*$ and pass to a subsequence with $\chi_N\to \chi$. For $\chi=0$ the open lower bound already gives $-A$ after subtraction. For $\chi>0$, including infinity, take the logistic law truncated to $|x|\le R$ and normalized, denoted $r$. Put $\ell$ independent points with law $r$ at each of two shifts of opposite sign, with magnitudes between $N^2$ and $1/(N\eta_N)$, spaced $2R+1$ apart. There are $\exp(2N\chi_N+O_R(\log N))$ disjoint choices of the shift pair. The remaining point is determined radially by centering, with $|x_0|=O_R(Ne^{-N^2})$. Its angle is free, and integration on the fiber contributes the Jacobian $N/\mathfrak m'(x_0)$.

For each placement, $\eta_NS=o(1)$ uniformly, $W,\widehat\mu B=o(1)$, and all cross $J$ terms vanish uniformly in the limit. Within each half use the pair law of large numbers for $G$. Its truncations have variance $O_R(1/\ell)$ at fixed truncation by counting overlapping pairs. Remove the singular tail by its expectation. Changing from $r^{\otimes 2\ell}$ contributes $-H(r)$ per label in the limit. There are $N!/(\ell!)^2$ disjoint label assignments. Thus the cylinder density and the radial identity give a lower bound after subtraction of

$$
-c_a+\log2-H(r)-\tfrac a2 r^2|x-x'|+a r^2J
          =-c_a+\log2-\mathcal I(r).
$$

Let $R\to\infty$. This proves the matching bound even when $\chi_N$ grows without bound.

We now have the formula for $Z_N$ along every subsequence by compactness of $[0,\infty]$. Normalization proves the LDP when $\chi_N$ converges. Distinct subsequential limits give distinct rates at any centered smooth finite-cost law, precluding an LDP by uniqueness (recover the rate by shrinking open balls and their closures).

The closed bound and compactness give uniform exponential concentration at $\sigma_*$. To treat deviations of either recentered profile, repeat the upper bound for the corresponding translation-invariant event. Equality at $-A$ after subtraction would force escaping shifts by strict inequality for $F$, then both translated limits would minimize $\mathcal I$. Their radial distribution functions are continuous and strictly increasing, so their medians converge. Recentering gives the claimed logistic limits, contradicting failure.

**Notes** At $t_N=2$ one has $\eta_N=1/\ell$. The raw cost is infinite at the polar law. This is A(ii) on the fibre. Ambient B(ii) needs a separate argument. With an odd number of points, a tuple of poles cannot be centred. Thus at least one circle orbit is nontrivial and the scalar moment differential is onto. ABS A(ii) requires the normalized rate up to a finite additive constant.

**References**

- [Question] [Andreasson–Berman–Svensson, text after Theorem 1.7, §4.2.1 and Conjecture 4.7 A(ii)](https://arxiv.org/abs/2511.16173v4) — the regular-value hypothesis and the proposed centred rate.
- [Andreasson–Berman–Svensson, Theorem 1.3, (3.14) and (3.26)](https://arxiv.org/abs/2511.16173v4) — Threshold on a two-marked curve, the potential energy convention and the orbit criterion.
