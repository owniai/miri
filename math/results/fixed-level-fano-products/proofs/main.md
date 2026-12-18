# Proof `R-6PCK6E9W`

<!-- navigation -->
[Statement](../README.md) `R-6PCK6E9W` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-7J2VSFX8](../../multiple-determinant-ideals/proofs/main.md) — Bound the threshold of the coefficient ideal on the product of the base factors, with one group for each basis section on the fibre.
<!-- /inputs -->

**Argument** Let $S$ be the blow-up of the plane at eight base points of a general cubic pencil whose members are integral and at worst nodal. Indeed the pencil has nine transverse base points; reducible cubics have codimension at least two, as do cubics singular with degenerate quadratic part somewhere (four conditions at a fixed point). The anticanonical pencil has no fixed curve, and a curve of intersection zero would miss the remaining base point and lie in an integral pencil member, itself of self-intersection one. Thus $-K_S$ is ample.

To check log canonicity of an effective anticanonical rational divisor, take a pencil member through the point in question. If it is not a component, the intersection number one bounds the multiplicity by one. Otherwise split off the member: its coefficient is at most one, and the residual divisor has multiplicity at most one minus that coefficient by the same intersection estimate. The member itself is log canonical, so convexity gives the claim after normalizing any nonzero residual divisor. Here multiplicity at most one implies log canonicity on a smooth surface: strict-transform multiplicities do not increase under point blow-ups, so the crepant exceptional coefficients stay nonpositive. For $k\ge2$ generation away from the base point follows from the pencil, and at it by restriction to a smooth elliptic member (degree $k$ and surjectivity by Kodaira vanishing).

For a system on a smooth product $Y\times T$ in an exterior tensor product, let $J$ be its base ideal and $I$ the ideal on $Y$ of all coefficients in a basis on $T$. Suppose every nonzero section of the fibre line bundle is lc at coefficient $q$. The restriction of a divisorial valuation $v$ to the base is zero or divisorial up to scaling by the relative residue transcendence degree inequality. In the latter case extract the divisor $E$ on a smooth base model $Y'$ and divide out the common coefficient order $\operatorname{ord}_E I$. Choose one residual section nonzero over the generic point of $E$. Its divisor at coefficient $q$ restricts to an lc boundary on $E\times T$ over an open part of $E$, by restricting a log resolution to general fibres. Near the generic point of $E$ the divisor $E$ is smooth, so Kawakita adds $E\times T$ with coefficient one to this effective residual boundary. The centre projects densely to $E$, and the residual ideal contains the chosen section locally. Accounting for the relative canonical divisor gives

$$
A_{Y\times T}(v)-qv(J)\ge (A_Y(E)-q\operatorname{ord}_E I)v(E).
$$

For trivial base restriction use lc or klt of the general-fibre ideal directly by restriction of a log resolution. Thus klt of $I$ and of the general-fibre ideal at $q$ gives klt of $J$. The lc version propagates lc of all nonzero anticanonical degree-$k$ sections to powers of $S$ at $q=1/k$: apply it to one section at a time, using a nonzero coefficient on the base for the induction.

For the complete system on $S^a$, add evaluation rows one at a time. At each step, the coefficient ideal of the maximal minors is the previous minor ideal since each smaller minor can be enlarged. The one-row ideal is trivial by generation. For independent preceding rows the fibre system of the new minors is the kernel of those rows, by row reduction. A smooth member exists by Bertini, and evaluations on it span its annihilating hyperplane since any section vanishing there is proportional to its equation. Choose the preceding points on this member so that their evaluations are linearly independent. Thus the kernel contains a smooth member also for general preceding points, by openness in the projective bundle of kernels and openness of its projection. Since $1/k<1$, this gives general-fibre klt. Induction proves klt of the full determinant at $1/k$.

For the product with $U$, Laplace expansion gives exactly the grouped coefficient ideal with $m=h^0(-kK_{S^a})$. Assign a fibre basis index to each label. The contribution vanishes unless each index occurs $h^0(-kK_U)$ times, in which case it is the grouped product up to sign. Distinct choices are independent on the fibre product. Choose evaluation points on $U$ whose evaluations form a dual-space basis and repeat each point $m$ times. The fibre determinant then splits up to a scalar into determinants on disjoint products of copies of $S^a$, hence is klt at $1/k$. This gives general-fibre klt: increase the coefficient slightly while retaining lc on this fibre, then lift lc along a smooth base flag by Kawakita. Properness gives lc over a neighbourhood, hence on a general fibre by a log resolution.

Apply the grouped determinant estimate to the complete system on $U$ with weight $1/k$ and $m$ groups. For every positive $t\le1$ with $t<(1-1/m)\delta_k(U)$ the coefficient ideal is klt at $q=t/k$, and every nonzero section on the fibre (a power of $S$) is lc there. The criterion therefore gives klt of the determinant, including at $t=1$ when the strict inequality holds.

For the upper bound, write $N=h^0(-kK_U)$. Over $U^{Nm}$ blow up the product of $Nm$ copies of any prime divisor over $U$ and extend trivially in the other factors. The log discrepancy is $Nm$ times the original log discrepancy; the determinant order is at least $m$ times the total basis order on $U$ by using an adapted basis tensored with the fibre basis. This gives the bound $\delta_k(U)$. Since $m=(1+k(k+1)/2)^a$ tends to infinity, every positive $t$ below both one and the basis threshold is admissible for all sufficiently large $a$. This gives the truncated limit. If $\delta_k(U)>1$, the strict inequality holds at $t=1$ for all sufficiently large $a$.

**Notes** Above one the untruncated limit is not established.

**References**

- [Kawakita, Theorem, p. 1](https://arxiv.org/abs/math/0511254v2) — Inversion of adjunction for log canonicity along a reduced divisor with effective boundary.
- [Method] [Fujita–Odaka, proof of Theorem 2.5, p. 8](https://arxiv.org/abs/1602.01305v2) — The product blowup is applied here only to the factors isomorphic to $U$.
