# Proof `R-1MZ9QWWO`

<!-- navigation -->
[Statement](../README.md) `R-1MZ9QWWO` · [Q-ND9FMF0Q](../../../public-questions/recovering-lelong-numbers.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Write $D=\sum d_iE_i$. Vary $D'$ in a rational open neighborhood of $D$ in the exceptional span. For a sufficiently divisible multiple of $-D'$, relative generation implies that $I=\pi_*\mathcal O(-kD')$ principalizes to $\mathcal O(-kD')$. This ideal contains no unit, but it contains a power of the maximal ideal because the latter has positive order along every exceptional prime. For finite generators $f_j$ put $|I|=(\sum |f_j|^2)^{1/2}$. Its weight $\log|I|$ is tame since $|I|$ is locally Lipschitz. Testing $u$ means evaluating $(dd^cu\wedge(dd^c\log|I|)^{n-1})(\{0\})$. The BFJ integral formula gives the row of coefficients $k^{n-1}(E_i\cdot(-D')^{n-1})_i$ acting on the generic Lelong numbers. The normalization factor of each exceptional valuation cancels its mass factor.

To see that the rows span, suppose a vector annihilates them all. After removing the nonzero scalar factor, the pairing is a polynomial in the coefficients of the varying divisor. It vanishes identically, so its derivatives vanish at $D$. For $n\ge2$ this puts the vector in the kernel of the matrix $M_{ij}=E_i E_j(-D)^{n-2}$. Its off-diagonal entries are nonnegative, and $(Md)_i=-E_i(-D)^{n-1}<0$. Thus $M\operatorname{diag}(d)$ is strictly row diagonally dominant. Hence the matrix is invertible and the vector is zero. We can therefore choose a basis of $r$ actual ideal tests.

**Notes** The relative ampleness assumption is preserved inductively on successive blowups by adding a new exceptional component to a sufficiently large pullback. Linear combinations enter only after testing with individual ideals.

**References**

- [Boucksom–Favre–Jonsson, Theorem B, Proposition 4.9 and Lemma 5.10](https://arxiv.org/abs/math/0702487v2) — Integral formula, divisorial masses and tameness of the tests.
