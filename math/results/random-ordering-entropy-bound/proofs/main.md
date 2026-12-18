# Proof `R-WGJFCTM8`

<!-- navigation -->
[Statement](../README.md) `R-WGJFCTM8` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** The kernel is bounded below and $\sup_{K,u}\int e^{pK(u,v)}d\tau(v)<\infty$ for $d<p<1$ by the planar logarithmic singularity. Entropy duality gives $p q^2 K\le D_\tau(q)+C$, hence coercivity. Put $V_{K,q}(u)=\int K(u,v)dq(v)$. For bounded continuous $f$, $L(K,q,d;f)=\log\tau\exp(f+d V_{K,q})$
is continuous under the indicated convergence, also as $d$ varies locally. Indeed truncated kernels converge uniformly on compact sets, truncation errors of the potentials are uniformly small in $L^1(\tau)$ by the exponential bound, and Jensen gives uniform integrability of the exponentials. Entropy duality now gives
$D_\tau(q)-d q^2 K=\sup_{f\in C_b}\{q f-L(K,q,d;f)\}$.
This holds also at infinity since finite entropy relative to the normalized tilted measure would imply integrability of $V_{K,q}$, by the higher moment, and thus finite original entropy.

For a tuple in a uniformly random order $\pi$, let $q_{i-1}$ be its empirical law before draw $i$. Starting with density one for the first draw, take successive conditional densities relative to $\tau$ with logarithms

$$
f(u_{\pi_i})+d_N V_{K_N,q_{i-1}}(u_{\pi_i})-L(K_N,q_{i-1},d_N;f),
 \qquad d_N=d'_N N/(N-1),\quad 2\le i\le N .
$$

For each ordering the product integrates to one. Average its log over orderings. The interaction contributes exactly $Nd'_N[K_N]_N$ since every ordered pair is sampled uniformly. On $A_N$ the other terms give $N(q f-L(K,q,d;f)+o(1))$ uniformly. Indeed for any bounded test the prefix average has variance at most $C_f/(i-1)$ by sampling without replacement. Use finitely many tests for a weak neighborhood, continuity of $L$, and its uniform boundedness. The geometric mean of the products integrates to at most one by Jensen, proving the bound for each test $f$. Optimize $f$. Taking $f=0$ and using just boundedness of $L$ gives the unrestricted estimate.

**Notes** The first draw is untreated. Uniform exponential integrability is used before removing the kernel truncation. This does not cover $d=1$.
