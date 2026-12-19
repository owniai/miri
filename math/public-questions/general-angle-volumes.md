# Computing the volume for general cone angles · Sauvaget `Q-DOZ4B1S9`

[Home](../../README.md) · [Results](../../RESULTS.md) · [Completion key](../../RESULTS.md#public-questions)

**MSC 2020** · Primary: `32G15` · Secondary: `14H10`, `14C17`

**Question** How can the volume of the moduli space of hyperbolic surfaces of genus $g$ with labelled cone angles $2\pi t_i$ be defined and computed for arbitrary $t_i\ge0$ with $\sum_i t_i<2g-2+n$?

**Source** [Sauvaget, A flat perspective on moduli spaces of hyperbolic surfaces](https://arxiv.org/abs/2405.10869v1) — pp. 1–2, (1)–(2) and the general-angle question under “What about general angle data?”.

**Completion** Complete · Descriptive

**Answer and scope** Pull back the relative Goldman form by holonomy and integrate its normalized top power with the complex orientation. The top-degree term of the stable graph formula computes this signed volume, including cusp angles. For $a=\sum_i\lfloor t_i\rfloor$, $b$ positive integral turns and $D=3g-3+n$, the Hermitian signature is $(D-a,a-b,b)$. Keep all markings: positive integral turns force the top power to vanish, whereas off resonance the sign is $(-1)^a$. At one turn the first-order limit of the top density is the old density times the fiberwise hyperbolic area divided by $2\pi$, in total variation. The construction does not require a positive Petersson metric at large angles.

<!-- contents -->
## Results

- [The inverse pairing and signature at arbitrary cone angles](../results/orientation-and-resonance/README.md) `R-VE5JGQZ4` · [Proof](../results/orientation-and-resonance/proofs/main.md) · [Proof route](../results/orientation-and-resonance/PROOF-ORDER.md)
- [Stable graph classes and wall crossing in every genus](../results/stable-graph-classes/README.md) `R-RCRJEBTC` · [Proof](../results/stable-graph-classes/proofs/main.md) · [Proof route](../results/stable-graph-classes/PROOF-ORDER.md)
<!-- /contents -->
