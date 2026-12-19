# A volume asymptotic for hyperelliptic curves `R-WML7DDYA`

<!-- navigation -->
[Q-12NV7FEH](../../public-questions/hyperelliptic-volume.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $g\ge2$, $n=2g+2$, and let $W_n$ be the Weil–Petersson volume of the moduli space of spheres with $n$ labelled cone points of angle $\pi$, divided by $n!$. Use the length–twist normalization, with $[\omega_{\rm WP}]=2\pi^2\kappa_1$ in the cuspidal case, and integrate the top power of the form divided by the factorial of the complex dimension. For the hyperelliptic locus $\mathcal H_g\subset\mathcal M_g$ with the induced form and stack multiplicities,

$$
\operatorname{Vol}(\mathcal H_g)=2^{n-4}W_n,\qquad
W_n=C R^n n^{-7/2}\bigl(1+O(n^{-1})\bigr)\quad(g\to\infty).
$$

Put $a=2\pi^2$ and use the Bessel functions of the first kind to define

$$
A(z)=J_0(\sqrt z),\qquad B(z)=J_1(2\sqrt z)/\sqrt z,\qquad
F=A/B,\qquad M(z)=zF'(z)/F(z),
$$

with $A(0)=B(0)=1$. Before the first positive zero of $B$, the equation $M(\rho)=1$ has a unique positive solution. The constants are

$$
R=\frac{a F(\rho)}{\rho},\qquad C=\frac{(\rho/a)^3 B(\rho)^2}{\sqrt{2\pi\rho M'(\rho)}}.
$$

More generally, for each fixed $J\ge0$ there is an expansion

$$
 W_n=C R^n n^{-7/2}\left(\sum_{j=0}^J c_j n^{-j}+O_J(n^{-J-1})\right),\qquad c_0=1.
$$

The coefficients are given by local derivatives at $\rho$. If the generic involution is divided out of the stabilizers, the corresponding volume is $2^{n-3}W_n$.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
