# Proof `R-T0TP8NUB`

<!-- navigation -->
[Statement](../README.md) `R-T0TP8NUB` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WGJFCTM8](../../random-ordering-entropy-bound/proofs/main.md) — Control logarithmic singularities at finite entropy.
<!-- /inputs -->

**Argument** First prove attainment for $\mathcal I$. Translate a median to zero without changing $\mathcal I$, so $q|x|\le q^2|x-y|$ by the minimizing property of a median. By the random-order estimate,

$$
\mathcal I(q)=D_{\tau_0}(q)-a q^2J+\tfrac a2 q^2|x-y|-q\log(\pi(1+x^2))
 \ge c(D_{\tau_0}(q)+q|x|)-C .
$$

Bounded first moments give tightness and convergence of the sublinear logarithmic term along weakly converging sequences. The remaining terms are lower semicontinuous.

We first show that every minimizer for either problem has uniform conditional angles.

Both functionals have the form $H+d q^2G-Wq\psi+\mathrm{const}$ with $(d,W)=(a,0)$ or $(2a,2a)$. In the latter case an $O(t)$ perturbation of the moment is corrected by a common translation of size $O(t)$ since $q \mathfrak m'>0$. This has zero first-order cost at a centered law, as $\psi'=\mathfrak m/2$ and all other terms are translation invariant. A minimizer is positive almost everywhere. Mixing in mass $t$ with bounded density on a bounded zero set of positive area gains an entropy term $t\log t$ while all other changes are $O(t)$. Bounded multiplicative variations of mean zero thus give, for $s=x/2$ and density $p$ relative to $ds\,d\theta$,

$$
\log p=\mathrm{const}+W\psi-2d\,G*q,\qquad
       \Delta\log p+8\pi d\,p=W\,\mathrm{sech}^2s .
$$

Here $\Delta$ is flat in $(s,\theta)$ and $\Delta G=4\pi\delta_0$ by the logarithmic pole. The convolution is continuous, with $J*q$ vanishing uniformly at the two ends. Indeed the local singular tail is uniformly small by Young's inequality against the integrable entropy density relative to $\tau_0$ and the exponential bound of the random-order estimate. More precisely, on $\{J>T\}$, $p_0 J f\le(f\log f)_++e^{p_0J}$ for $f=dq/d\tau_0$ and $0<p_0<1$. The first integral vanishes by absolute continuity and the second by a higher exponent. Truncate and use tightness. Thus $p$ is positive and smooth by local elliptic regularity.

Put $u=\log(8\pi d p)$ and reflect in any vertical meridian to obtain $v$. On the intervening strip, $\Delta u+e^u=\Delta v+e^v\ge0$, their difference vanishes on the sides and tends uniformly to zero at both ends, and their combined area is $8\pi d<8\pi$.

Rather than work on the entire unbounded strip, apply Bol's inequality (Gui–Moradifam, Proposition 2.1) to the regular superlevel sets $\{v-u>t\}$, $t>0$. Each is relatively compact in a simply connected bounded substrip of area below $8\pi$ for $e^u$. Let $A(t),B(t)$ denote the integrals of $e^u,e^v$ over the superlevel set, respectively. Then the squared $e^{u/2}$-boundary length is at least $A(8\pi-A)/2$. Coarea and the flux of $v-u$ therefore give

$$
A(8\pi-A)\le-2A'(B-A),\qquad B'=e^t A',\qquad
        (e^t A(8\pi-A))'\le (B(8\pi-B))'.
$$

These computations apply at regular levels and integrate by coarea. The critical sets on the positive regions have zero area since the corresponding Laplacians are strictly negative there (the gradient has zero derivative almost everywhere on its zero set). Integrating up to the maximum gives $A(0)(8\pi-A(0))\ge B(0)(8\pi-B(0))$. A nonempty positive region would imply $B(0)>A(0)$ and hence $A(0)+B(0)\ge8\pi$, impossible. Interchange the functions. All reflections preserve the density.

For uniform angles $q^2J=0$ by circular averaging. Use $q^2|x-y|=2\int U(1-U)dx$ by counting pairs straddling each level. With radial density $f$ and distribution function $U$, we get

$$
\mathcal I(q)=\int (f\log f+a U(1-U))dx\ge
 \int f[1+\log(aU(1-U))]dx=\log a-1 .
$$

Equality means $U'=aU(1-U)$, giving exactly the translates of the logistic density in the claim. Thus the minimum among all laws has this value by the reflection argument.

A finite-entropy minimizer of $F$ is impossible. For a radial candidate move $x$ to $x+t \mathfrak m(x)$ and translate back to center as above. Differentiating the Jacobian, external field and pair distance gives

$$
\left.\frac{dF}{dt}\right|_0=-\tfrac12 q(1-\mathfrak m^2)-a q \mathfrak m^2+a q^2|\mathfrak m(x)-\mathfrak m(y)|
 \le -(1/2-a)q(1-\mathfrak m^2)<0
$$

since $|u-v|\le1-uv$ on $[-1,1]$ and $q\mathfrak m=0$.

**Notes** Apply the result on relatively compact superlevels in bounded substrips. The strict restriction $2a<1$ matters.

**References**

- [Gui–Moradifam, Proposition 2.1](https://arxiv.org/abs/1605.06481v3) — Bol inequality on a bounded simply connected substrip.
