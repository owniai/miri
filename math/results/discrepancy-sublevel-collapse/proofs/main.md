# Proof `R-4JWSHFMK`

<!-- navigation -->
[Statement](../README.md) `R-4JWSHFMK` · [T-25G0W81X](../../../theory/valuations-and-filtrations.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Work over $\mathbb C$ by descending the finite resolution data to a finitely generated field, taking its algebraic closure and embedding it into $\mathbb C$. Geometric components, incidence and containment of proper images are preserved, as are the klt inequalities on a log resolution. We may assume $Z\ne0$, hence $t$ is rational. Write $I\mathcal O_Y=\mathcal O_Y(-G)$. Choose an integer $N>t$ and a general sufficiently twisted member $H$ of $I^N$, with $f^*H=NG+M$. The twist gives a free moving part $M$ transverse to the resolution boundary. Put $B=\Delta+(t/N)H$. On $Y$ take coefficient one on $P+Z$, $1-\epsilon$ on other exceptional components and the strict transform coefficients of $B$ elsewhere. For this dlt boundary $\Gamma$ the difference $K_Y+\Gamma-f^*(K_X+B)=D^+-D^-$ has positive part exceptional and negative part supported precisely on $P$. Indeed the coefficient on $P+Z$ is $A_{X,\Delta}(E)-t\operatorname{ord}_E G$, on every other exceptional divisor it is this number minus $\epsilon$ and hence positive for sufficiently small $\epsilon$, and elsewhere it is zero.

Run a relative MMP with scaling. Subtracting a sufficiently small multiple of $f^*H$ gives a numerically identical relatively big klt program. Every integral component occurs in $f^*H$ and all other components of this pullback already have positive coefficients. Relative bigness is automatic for this birational morphism. Choose a relatively ample rational scaling divisor sufficiently positive that its sum with the perturbed log canonical class is relatively nef. By Lemma 21.3 this is a good scaling divisor for the perturbed klt pair. Lyu–Murayama give a finite program of extremal contractions and flips ending with a nef model, since the perturbed log canonical class is also relatively big. Each step is the same for the original boundary because the difference is pulled back from the base, also after transformation. Thus the original pair stays $\mathbf Q$-factorial dlt.

Keep the letters for the transforms. If the exceptional locus of a step contains an lc stratum $V$, take a contracted curve through its general point. This curve is not contained in $D^+$, whose components occur in the fractional boundary and cannot contain $V$ by the generic snc condition. Since $(D^+-D^-)\cdot C<0$, there is a component $P_i$ of $P$ positive on the ray. Theorem 19 of de Fernex–Kollár–Xu deletes the open cells corresponding to strata contained in the exceptional locus. The surviving cells are identified by strict transform. In the absence of any such stratum the complex stays unchanged, since discrepancies cannot decrease and are strictly improved over the inverse exceptional locus.

The collapse respects both images and sublevels. Indeed, the paired cells correspond to a stratum $U$ and the component of $U\cap P_i$ dominating the image of $U$ under the contraction, so they have the same image on $X$. The extra vertex belongs to $P$. Hence both cells are old, meaning in the strict sublevel, or both are new. This also applies to flips by taking the small contraction. The identification by strict transform keeps the vertex labels and images of the surviving cells.

On the final model $g\colon Y_*\to X$, negativity gives $D^+_*=0$, since $D^+_*-D^-_*$ is relatively nef with nonpositive pushforward. For each original component $E$ of $P$,

$$
0>A_{X,B}(E)=A_{Y_*,\Gamma_*}(E)-\operatorname{ord}_E(D^-_*).
$$

Thus $g(\operatorname{Supp}D^-_*)$ contains $f(P)$. In fact $\operatorname{Supp}D^-_*$ contains each fibre it meets. Otherwise, by connectedness, some irreducible component of a projective fibre meets the divisor without being contained in it. A curve in that component meeting the divisor properly has positive intersection with it, contrary to relative nefness of $-D^-_*$. Since $f(Z)\subset f(P)$, no component of $Z$ survives.

Now omit every old pair from the sequence of collapses. A retained old cell cannot obstruct a new free face because all faces of an old cell are old. The result is a collapse **onto the original lower subcomplex**. In particular the inclusion is a homotopy equivalence. For any closed subset $W\subset X$ the relative cellular chains $C_*(L_{\le t},L_{<t})$ of the two sublevels $L_{\le t},L_{<t}$ modulo cells whose images are not contained in $W$ are also acyclic. Taking faces only enlarges images, and each new pair either disappears in this quotient or remains a free pair with incidence coefficient $\pm1$.

For a primary ideal on a germ the complex of all finite-weight vertices is the dual complex of the reduced fibre over the point. It is contractible by de Fernex–Kollár–Xu, Theorem 2, since klt implies dlt. At each weight above the minimum the image condition holds. Descending through the finite list proves the last assertion, including strict sublevels.

**Notes** Shrink a germ to remove other cosupport before applying the primary-ideal statement. Distinct connected components of intersections give separate cells. No absolute collapse to a vertex is required.

**References**

- [de Fernex–Kollár–Xu, 1212.1675v3, Theorems 2 and 19](https://arxiv.org/abs/1212.1675v3) — The fibre over a dlt point has contractible dual complex. For dlt steps the pairs on pp. 11–12 have the same contraction image.
- [Comparison] [Nicaise–Xu, Theorem 4.10 and (4.12), pp. 12–14](https://arxiv.org/abs/1403.6792v2) — For a reduced principal divisor they obtain simultaneous collapses to the essential skeleton, using the exceptional subcomplex in the non-lc case. Compare their intersection argument in (4.12).
- [Lyu–Murayama, 2209.08732v4, Theorem A(0), Lemma 21.3 and Corollary 21.9](https://arxiv.org/abs/2209.08732v4) — for a finite relative program with scaling for the perturbed big klt boundary on a projective birational model over a complex variety. The klt perturbation is relatively big.
