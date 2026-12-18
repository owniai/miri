# Proof `R-4KBKMUVV`

<!-- navigation -->
[Statement](../README.md) `R-4KBKMUVV` · [Q-5HT4VRZE](../../../public-questions/smoothness-of-volume.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-5YNZ37HC](../../nonsmooth-volume-chambers/proofs/main.md) — Use the fourfold, its rational-exit coordinate and the rescaled logarithmic estimate with uniform radius and error.
<!-- /inputs -->

**Argument** Use the open set, direction and uniform expansion for rational exits. At a rational exit the fourth-order obstruction already suffices. Otherwise write $F(z)=\mathcal V(l+z,D+zL)$ on the chosen line. The exit matrix has the form $\rho(z)(x(z),1)^t(x(z),1)$ with $\rho>0$, $x'(0)\ne0$ and $x(0)$ irrational.

Let $p_n/q_n$ be the continued-fraction convergents of the irrational slope at zero. Put $p=2p_n+p_{n-1}$, $r=2q_n+q_{n-1}$ and take the rows of $g$ to be $(q_n,-p_n),(r,-p)$. This is unimodular, $1/3\le q_n/r\le1/2$ and $|p/r-p_n/q_n|=1/(rq_n)$. The convergent error is at most $1/q_n^2$, so there is $z_n=O(r^{-2})$ with $x(z_n)=p/r$. At this exit the normalization constants satisfy $A_n=\rho(z_n)/r^2\asymp r^{-2}$ and $B_n=(r,-p)M(H)(r,-p)^t\asymp r^2$. Moreover $(q_n,-p_n)=(q_n/r)(r,-p)+(0,\pm1/r)$. The off-diagonal entry of $gM(H)g^t$ divided by $B_n$ is therefore $q_n/r+O(r^{-2})$, keeping $\mu_n$ uniformly away from $\pm1/2$. This gives precisely the uniform estimate needed, with no Diophantine hypothesis.

Put $K_n=36A_n^4/B_n\asymp A_n^5$ and $f_n(s)=F(z_n+A_ns/\eta_n)$. The transverse coefficients $\eta_n$ are bounded away from zero. If $F(z)=T(z)+o(|z|^5)$ for a polynomial $T$ of degree at most five, then at every fixed finite set of $s$ values one has $f_n(s)=T(z_n+A_ns/\eta_n)+o(K_n)$, since $z_n=O(A_n)$. Define $\mathcal D_h f=h^{-4}\sum_{j=0}^4(-1)^{4-j}\binom4j f(jh)$. The difference $\mathcal D_h-\mathcal D_k$ kills every quartic and sends $s^5$ to $240(h-k)$. For fixed sufficiently small $h,k>0$ this yields $|(\mathcal D_h-\mathcal D_k)f_n|/K_n\le C_T|h-k|+o(1)$. On the other hand the uniform expansion gives

$$
K_n^{-1}(\mathcal D_h-\mathcal D_k)f_n=24\log(k/h)+O(1).
$$

Indeed the finite terms involving $j^4\log j$ cancel, and the normalized differences of the $O(s^4)$ error are bounded independently of $h,k,n$. Fix $k$ in the common radius with $4k$ still admissible and then $h$ small enough to contradict the polynomial bound as $n\to\infty$. This excludes an expansion at every irrational exit as well.

**Notes** The order of limits is essential. The two difference steps are fixed before passing to the approximation sequence. No inference from a dense exceptional set to pointwise failure is used.

**References**

- [Cao–Tosatti, Remarks 1.5–1.6](https://arxiv.org/abs/2505.14495v2) — for directional and almost-everywhere differentiability.
- [Question] [Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, after Conjecture 2.18](https://arxiv.org/abs/math/0505054v1) — for the explicit density question.
