# Proof `R-S4VYZ1FP`

<!-- navigation -->
[Statement](../README.md) `R-S4VYZ1FP` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-PAPI18RK](../../uniform-orbit-chart/proofs/main.md) — Use a uniform local orbit chart in both directions.
- [R-RSA1B2TN](../../conditional-marginal-recovery/proofs/main.md) — Control the ambient coupling and independent recovery.
- [R-WKMISS1Z](../../entropy-normalized-convex-sets/proofs/main.md) — Convert the entropy estimates into threshold statements.
- [R-P5K5D0FT](../../energy-graph-deviations/proofs/main.md) — Use the graph large deviation theorem.
- [R-WHXIU7QZ](../../ambient-entropy-comparison/proofs/main.md) — Localize ambient pressure on a band.
- [R-2264Q2TH](../../quantized-energy-bounds/proofs/main.md) — Apply the potential bound to both directions of the moment correction estimate.
<!-- /inputs -->

**Argument** *Correcting a small moment.*

The density $w=d\nu/dm$ satisfies $w\in L^{1+p_0}(m)$ for some $p_0>0$ and $w\ge c>0$ by klt and a log resolution. For rational bundles clear a common denominator and divide the energies by it. Suppose $r>0$, the unconstrained case being immediate. The covariance of $\mathfrak m$ under $m$ is invertible by effectiveness and centering. Thus densities $1+\langle u,\mathfrak m\rangle$ relative to $m$ realize all small moments. Any law $\sigma$ of small moment admits a correction $\sigma'=(1-t)\sigma+t\zeta\in\mathcal P_0$ with $t\le C|\sigma\mathfrak m|$ and $D(\zeta)\le C$. For any such mixture, including arbitrary $\sigma$ mixed with a bounded-entropy $\zeta$, testing normalized potentials in the normalized potential bound and using convexity gives

$$
D(\sigma')\le (1-t)D(\sigma)+Ct,\qquad
 |\mathbf E(\sigma')-\mathbf E(\sigma)|\le Ct(1+D(\sigma)).
$$

Consequently if $s_{\mathcal P_0}(c)<1$, the local pressure bound applies in a fixed moment band, also for nearby weights. Indeed the moment correction changes each normalized potential integral by at most $Ct(1+D(\sigma))$ by uniform exponential integrability and entropy duality. A bound $c\cdot\mathbf E\le (1-\delta)D+C$ on $B$ therefore persists with a smaller positive margin for small moments. Restriction of the ambient forward inequality to tuples in a sufficiently small band and entropy duality give at most exponential mass on that band.

*Orbit estimates.* Use $g_s$, the field Gram matrix $\mathsf B$ and its empirical mean from the orbit chart. Effectiveness gives $m\mathsf B>0$ since a field with zero integral squared norm vanishes identically.

The conditions $\widehat{\mathsf B}\ge\lambda I$ and $|M|\le c_*\lambda$, $\lambda>0$, imply stability for a constant $c_*>0$ depending only on the action and metric. Along $g_{ts}x$, $|s|=1$, the derivative of $\langle M,s\rangle$ is at least $c_1\lambda$ on $[0,1]$ since the generating field is preserved and the inverse differentials are uniformly bounded. Thereafter it is nonnegative. Take $c_*<c_1$ and apply Georgoulas–Robbin–Salamon, Theorems 9.8 and 12.6 to the resulting strictly positive limiting weights.

Put $\ell(x)=\min(1,\lambda_{\min}(\widehat{\mathsf B}(x)))$. Let $R=\{\ell>0\}$, the submersion locus of $M$. For each fixed $p>0$ and all large $N$,

$$
\int\ell^{-p}\,d\nu^N\le C_p .
$$

Indeed some block of $j\le r$ points separates the complex infinitesimal actions, by choosing points successively to decrease the common kernel. The complexified action is effective. A nonzero maximal holomorphic minor of the evaluation of the vector fields on the block, locally in frames, gives a lower bound up to a constant for the determinant of the complex Hermitian Gram matrix by its squared modulus. The real Gram form on real coefficients has smallest eigenvalue at least that of the complex form, up to a fixed metric factor. The other eigenvalues are bounded. On a finite cover choose such minors, none identically zero on its connected patch since full rank holds on a dense open set. Local integrability of a small negative power and Hölder with the $L^{1+p_0}$ background for some $p_0>0$ give a finite negative moment of order $p_1>0$ on a block. In particular $R$ has full measure for large $N$. For $d$ disjoint full blocks with block minima $\ell_j$ we have
$\ell\ge\tfrac12 d^{-1}\sum_{j=1}^d\ell_j\ge\tfrac12(\prod_j\ell_j)^{1/d}$.
Independence gives an integral bounded by $2^p(\mathbb E\ell_1^{-p/d})^d\le 2^p(\mathbb E\ell_1^{-p_1})^{p/p_1}$ once $d\ge p/p_1$.

Write $\Omega=e^{Nc\cdot\mathbf h_k}\nu^N$ and $\Omega_y$ for its regular-locus Gelfand–Leray measure. Work first off the determinant and boundary divisors. For small $s$ the pullback by the diagonal action of $g_s$ satisfies

$$
e^{-CN|s|}\Omega\le g_s^*\Omega\le e^{CN|s|}\Omega,\qquad
 \operatorname{dist}(Y_k(g_s x),Y_k(x))\le C|s|.
$$

In fact the log volume transforms by a smooth multiplier by naturality of the metric on $L$ and invariance of the boundary. Each determinant transforms by a character and $N_i$ fiber metric factors. The operator norm of $g_s$ and its inverse on sections with the sup norm is at most $e^{Ck|s|}$ by compactness and smoothness of the lift. Thus the determinant character and its inverse are bounded by $e^{CkN_i|s|}$, giving the distortion estimate without a vanishing assumption.

*Entropy transfer and recovery.*

Use the flow in both directions. From a regular tuple $x$ sample $s$ uniformly on $|s|<\ell(x)/N$ and send $x$ to $g_s x$ by this kernel $T$. The orbit chart gives

$$
T\lambda_k\le C N^r\ell^{-2r}\nu^N .
$$

On each fiber the ball density costs $C N^r\ell^{-r}$ and the inverse Jacobian costs another $C\ell^{-r}$. By the inverse moment bound the mass has subexponential upper growth. The references are nonatomic since regular fibers have positive dimension for large $k$. Positivity follows from the construction below.

Given $Q$ of finite entropy relative to $\lambda_k$, let $P=TQ$. For fixed $p>1$, data processing and Hölder give

$$
(1-1/p)D(P\Vert\nu^N)
 \le D(Q\Vert\lambda_k)+\log\|d(T\lambda_k)/d\nu^N\|_p .
$$

Indeed test entropy against $(1-1/p)f$ for bounded $f$. By the spreading estimate and the inverse moment bound the last term is $O_p(\log N)$. Taking $p$ to infinity sufficiently slowly gives $N^{-1}D(P\Vert\nu^N)\le d_Q+o(1)(1+d_Q)$. Couple $P$ to $\rho$ by the ambient entropy coupling. By the distortion estimate, $Y_k$ moves by $O(1/N)$, so $\rho$ has uniformly vanishing moment. Correct it by the mixing inequalities. This gives the entropy comparison on $\mathcal P_0$.

For the recovery estimates fix a small $u>0$. For any $\sigma\in B_f$ sample $P=\tau^N$ with $\tau=(1-u)\sigma+um$. Since $m\mathsf B>0$, the event $A=\{\ell\ge c_0u,\ |M|\le u^3\}$ has probability tending to one uniformly in $\sigma$ for small $c_0>0$, by the variance bound for bounded independent observations. Conditioning on $A$ costs a factor $P(A)^{-1/2}$ in the $L^2$ estimate for independent product sampling. By the entropy chain rule the conditional entropy per point is at most $(D(\tau)+(\log2)/N)/P(A)$.

For $z\in A$ and $|y|\le u^3$ solve $M(g_{-s}z)=y$. The inverse derivative at zero has norm $O(1/u)$ and second derivatives are bounded, so contraction on a ball of radius $Cu^2$ gives a solution there. The solution lies in the orbit chart with $\alpha=C'u$ since $\ell(g_{-s}z)\ge c_0u/2$. The projection $z\mapsto g_{-s}z$ is smooth locally in $(z,y)$ and sends $\mathbf1_A\nu^N$ to a measure bounded by $C e^{CNu}(\nu^N)_{M=y}$ by the upper Jacobian bound.

Choose $y$ independently with law $\xi_k$. Data processing now bounds the projected entropy per point by the conditional one plus $O(u)+O(1/N)$, with no cost for the size of the support of $\xi_k$. By the distortion estimate and the mixing inequalities the $L^2$ error relative to $\mathbf E(\sigma)$ is at most $(Cu+o_k(1))(1+D(\sigma))$. The empirical distance from $\sigma$ tends to zero in probability as $k\to\infty$ then $u\downarrow0$, uniformly by the uniform empirical matching estimate. Diagonalize in $u$. This proves both estimates.

For continuity at fixed level use the orbit chart with a small fixed $\alpha$ and $\Omega=e^{Nc\cdot\mathbf h_k}\nu^N$. As in the spreading estimate, bound the fiber mass by $C_{k,\alpha}\int_{\mathrm{band}}\ell^{-2r}d\Omega$ for small $y$. This is finite by Hölder, the inverse moment bound and the local pressure estimate at $ac$ for some $a>1$. The part with $\ell(x)<t$ uses only $\ell(z)<2t$ in this integral. Neighborhoods of the invariant divisors likewise map into shrinking neighborhoods by uniform Lipschitz bounds at fixed $k$. Both errors tend to zero uniformly in $y$. On the remaining region continuous cutoffs and submersion charts give continuity. Coarea identifies volume averages with normalized restrictions since the critical set is ambient null.

Finally, at every fixed exponent below $1/s_B(c)$, the local pressure estimate gives integrability on a fixed moment band. For $x\in(X^N)^{ss,\epsilon_N}$ one has $\inf_{g\in G}|M(gx)|\le C\epsilon_N$. Indeed the infimum vanishes on semistable orbits and otherwise equals the negative minimum weight by Georgoulas–Robbin–Salamon, Theorem 12.1(i),(iv). For the product form divided by $N$, Georgoulas–Robbin–Salamon, Theorem 9.7(iii) identifies normalized weights with $w_\lambda/(N|\lambda|)$ up to a fixed positive factor. Local integrability transports along orbits by invariance of the divisors.

Conversely the laws conditioned on $A$ before projection already satisfy the recovery estimates relative to $\nu^N$ along the same diagonal. The compact set $A$ consists of stable tuples by the criterion in the stability test, since $u^3=o(u)$. If a fixed exponent $a>0$ is locally integrable throughout the stable locus, entropy duality on $A$ yields $a c\cdot\mathbf E(\sigma)\le(1+o_k(1))D(\sigma)+C_{k,a}$ for every centered finite-entropy $\sigma$. Hence $a s_B(c)\le1$ if this happens infinitely often. Locus inclusions finish the proof.

**Notes** Only the regular part is integrated. A volume-normalized band differs from its raw mass. Keep a radius depending on the least eigenvalue. For a connected compact group and the rational linearized form, use the product lift with the moment map divided by N. The infimum of normalized weights is minus the orbital infimum of the moment norm only in the unstable case. ABS A(i) concerns the unnormalized law with a strict margin.

**References**

- [Georgoulas–Robbin–Salamon, Theorems 9.7(iii), 9.8, 12.1(i),(iv) and 12.6](https://arxiv.org/abs/1311.0410v2) — relate positive limiting weights and stability and identify the unstable orbit infimum.
- [Question] [Andreasson–Berman–Svensson, Conjecture 4.7 A(i)](https://arxiv.org/abs/2511.16173v4) — the strictly subcritical centred assertion.
- [Andreasson–Berman–Svensson, (3.2), (3.7), §3.2.9 and Lemma 3.3](https://arxiv.org/abs/2511.16173v4) — Normalize the moment and the log volume. Vanishing Futaki character centres the curvature volume.
