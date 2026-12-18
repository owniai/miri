# Proof `R-IU8G4KXR`

<!-- navigation -->
[Statement](../README.md) `R-IU8G4KXR` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Parts** [R-IU8G4KXR.a](main.md#part-a), [R-IU8G4KXR.b](main.md#part-b)
<!-- /inputs -->

**Argument** Work on the full product. A single system with unit weight on all labels gives $a\le b\le a+n$. The upper bound is automatic if $a=\infty$. Otherwise it suffices to treat rational weights, by approximating each coefficient within factors $1\pm\epsilon$ and using monotonicity and homogeneity.

**Notes** The lower bound loses the label fraction for unequal ranks. The upper error is independent of the number of labels. Normalization by $k$ enters only after specialization.

## Part a

<!-- inputs -->
[The product-centre lower bound](../README.md#part-a)

**Inputs** None
<!-- /inputs -->

**Argument** On a smooth model take ordinary order at the generic point of $G^N$ for a prime divisor $G$ over $X$. Its log discrepancy is $NA_{X,\Delta}(G)$ by the smooth-centre formula. Each term of a determinant uses every basis section once. Its order is at least the sum of their orders along $G$. Divide by $NA_{X,\Delta}(G)$, use $N_r/N\ge\vartheta$, and take the supremum over divisors and bases. The discrepancy formula adds $N$ crepant boundary contributions and the blowup contribution $N-1$.

**References**

- [Method] [Fujita–Odaka, Theorem 2.5](https://arxiv.org/abs/1602.01305v2) — the product-centre argument in the anticanonical case.

## Part b

<!-- inputs -->
[The derivative-row upper bound](../README.md#part-b)

**Inputs**

- [R-JVTH2G3M](../../lattice-rank-bound/proofs/main.md) — Select a lattice with $Ce\le Q$.
- [R-BJPL3NT2](../../single-point-derivative-determinants/proofs/main.md) — Bound the single-point costs.
- [R-SSY0TIIU](../../weighted-derivative-rows/proofs/main.md) — Control initial transversal orders.
- [R-F937OM0S](../../total-pivot-length/proofs/main.md) — Bound the slopes for almost every penalty.
<!-- /inputs -->

**Argument** Fix a divisorial order $v$ with log discrepancy $A$. Use the lattice with parameter $C>1$ and notation $Q,e,c_s$ of the rank estimate. For system $r$ let $h_r(s)$ be the minimum order penalized by total word length. At zero use the average of the single-point minima. At irrational $s>0$ the minimizing length equals the slope since distinct integral slopes with integral intercepts tie only at rational parameters. Projecting to the labels used by the system can only lower the codimension. Thus

$$
\sum_r c_r h_r(0)\le\sum_i\sum_{r:i\in I_r} c_r h_{ir}/N_r\le aQ,
 \qquad \sum_r c_r h_r'(s)\le dC c_s.
$$

The final value is $h_r(+\infty)=v(D_r)$. Integrate using $\int_0^\infty c_s\,ds=A+e-Q$ and $Ce\le Q$. This gives $v(D)\le dCA+(a+d-dC)Q$. Set $C=1+a/d$ if $a>0$. If $a=0$, discard the nonpositive last term and let $C\downarrow1$. Take the supremum after division by $A$.
