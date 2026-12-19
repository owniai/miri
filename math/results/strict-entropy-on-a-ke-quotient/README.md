# Strict entropy concavity on a Kähler–Einstein quotient `R-U9FUZHT0`

<!-- navigation -->
[Q-CNQWSUGO](../../public-questions/strict-entropy-concavity.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** There is a sequence of normal projective klt $\mathbb Q$-Fano fivefolds $X_j$ over $\mathbb C$, with zero boundary, each equipped with a fixed smooth semipositive anticanonical weight and its compatible volume. For every sufficiently large integer $j$, the variety $X=X_j$ admits a Kähler–Einstein metric, is K-polystable and has finite automorphism group, yet its specific entropy in the prescribed background is strictly concave on the whole interval $(0,\infty)$.

The examples are finite quotients of $\mathbb P^1\times Z_j\times Z_j$ for toric surfaces $Z_j$, by actions free in codimension one. Write $B$ for the prescribed weight on $X$, so that the squared norm in a local frame is $e^{-B}$, and set $dd^c=i\partial\bar\partial/(2\pi)$, $\theta=dd^c B$, $\theta_u=\theta+dd^c u$, $V=\int_X\theta^n$, $n=\dim X$. Use the adapted volume normalized to a probability $\nu_B$, so $\operatorname{Ric}\nu_B=\theta$ on $X_{\mathrm{reg}}$. The weight pulls back smoothly and semipositively to a resolution, and $\theta^n$ vanishes on a nonempty open subset of $X_{\mathrm{reg}}$. In particular $\theta^n\ne V\nu_B$.

For probability measures $\mu$ put $D_B(\mu)=D(\mu\mid\nu_B)$, the relative entropy, and use the dual Monge–Ampère energy

$$
\mathcal E_B(u)=\frac{1}{(n+1)V}\sum_{k=0}^n\int_X u\,\theta_u^k\wedge\theta^{n-k},\qquad
E_B(\mu)=\sup_u\left\{\mathcal E_B(u)-\int_X u\,d\mu\right\},
$$

where $u$ ranges over finite-energy $\theta$-plurisubharmonic potentials and the products are non-pluripolar. Define

$$
S_B(e)=\sup_{E_B(\mu)=e}(-D_B(\mu)),\qquad
p_B(t)=\sup_{D_B(\mu)<\infty}\{tE_B(\mu)-D_B(\mu)\},\qquad t=-\beta.
$$

For each such $j$, $p_B(t)$ is finite exactly for $t\le 2$. It is not attained at $2$ and has a unique maximizing law $\mu_t$ for every $t<2$. Its optimizing energy $e(t)=E_B(\mu_t)$ is continuous, tends to $0$ as $t\to-\infty$ and to $+\infty$ as $t\uparrow2$, and satisfies

$$
0<e_0=E_B(\nu_B)=e(0)<e(1)=e_c,
$$

where $e_c$ is the infimum of the energies of normalized Kähler–Einstein volumes. Every positive energy shell has a unique entropy maximizer, and $S_B$ is finite and strictly concave on $(0,\infty)$.

Thus, for fixed compatible semipositive data in the log terminal setting, strict concavity does not imply failure of K-polystability once the hypothesis $\operatorname{Aut}(X)^0\ne\{1\}$ is removed.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
