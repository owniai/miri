# Proof `R-9DISV64S`

<!-- navigation -->
[Statement](../README.md) `R-9DISV64S` · [C-14J4IQVF](../../../constructions/fano-constructions-and-finite-level-tests.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Take two KE round spheres modulo simultaneous half-turns around the three coordinate axes, a diagonal Klein four action. The action is free except at twelve points, each with stabilizer of order two acting by $-I$. The quotient has six nodes, inherits a KE metric and has discrete automorphisms because lifted fields extend across points and the rotations have no common invariant vector.

The symmetric square of the sphere is the plane of binary quadratics, with the diagonal given by the discriminant conic. In coordinates $u,v,w$ diagonalizing the half-turns this conic is $u^2+v^2+w^2=0$. Indeed the symmetric square representation is the complexified rotation representation with invariant quadratic form. The half-turn quotient of the plane maps by $[u:v:w]\mapsto [u^2:v^2:w^2]=[U:V:W]$. The composite from the product has ramification index two over each coordinate line and the image line $U+V+W=0$, and no other divisorial ramification. The Klein quotient of the product is unramified in codimension one, so the remaining double cover has precisely this reduced branch divisor. It is the normal double plane branched along $UVW(U+V+W)=0$, since the square root of $\mathcal O(4)$ is unique.

Perturb the branch polynomial by $\tau(U^4+V^4+W^4)$. The first-order term is nonzero at all six crossings. The total space is smooth near the central fibre, and nearby nonzero fibres are smooth by the local smoothing of each ordinary node and compactness. The family is proper with connected fibres and relatively ample anticanonical bundle pulled back from $\mathcal O(1)$ by double-cover adjunction, with self-intersection two. A smooth representative of the relative anticanonical class positive on the total space exists after shrinking the disk, by a relative projective embedding and addition of a pullback from the disk. Pan–Trusiani give KE metrics on nearby smooth fibres converging smoothly on compact subsets off the nodes. Their automorphism groups are finite since they descend, modulo the deck involution, to automorphisms of a smooth genus-three quartic.

**Notes** The group acts diagonally, so ramification on the product is confined to isolated points. Openness uses the central metric and discrete automorphism group.

**References**

- [Pan–Trusiani, Theorems A and B, pp. 2–3](https://arxiv.org/abs/2304.08155v2) — Theorems A and B apply to a proper smoothing with smooth total space, connected fibres and a klt KE central fibre with discrete automorphisms.
