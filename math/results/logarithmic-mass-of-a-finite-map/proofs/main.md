# Proof `R-7XTG5E1I`

<!-- navigation -->
[Statement](../README.md) `R-7XTG5E1I` · [T-445XMJ68](../../../theory/local-monge-ampere-and-multiplicities.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** On a proper representative of degree $d$ take $h_k(w)=(2k)^{-1}\log(e^{-2k^2}+\sum_i |w_i|^{2k})$. These smooth psh functions decrease to $\log\|w\|_\infty$ by monotonicity of the power norms. Change of variables gives

$$
F_* (dd^c(h_k\circ F))^n=d(dd^ch_k)^n.
$$

Properness and decreasing continuity for isolated poles give the same identity in the limit, with right side $d\delta_0$ by the coordinate maximum formula. Positivity and $F^{-1}(0)=\{0\}$ give the assertion, including maximality off zero by local boundedness there.

**References**

- [Result + Comparison] [Demailly, Complex Analytic and Differential Geometry, June 21, 2012, III (4.3), (7.4) and Example (9.6), pp. 152, 167, 184](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf) — The first two give the mass of the coordinate maximum and continuity under decreasing limits at isolated poles. Example (9.6) gives the finite-map mass formula itself in equal dimensions.
- [Comparison] [Li–Xia, Lemma 2.3, (2.3), p. 4](https://arxiv.org/abs/2607.26549v1) — The same formula for the maximum norm in dimension two, with the origin as the only point over zero.
