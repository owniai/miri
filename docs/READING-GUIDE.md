# Reading Guide

[Home](../README.md) · [Results](../RESULTS.md) · [Identifiers and dependencies](IDENTIFIERS-AND-DEPENDENCIES.md) · [References](REFERENCES.md) · [Open cases](OPEN-CASES.md) · [简体中文](READING-GUIDE.zh-CN.md)

The question page presents the original problem. The result page gives the statement (**Claim**) and links to its proof.

- **Inputs**: The premises used directly in the proof.
- **Scope**: The conditions under which the conclusion holds.
- **Notes**: Additional technical details.
- **Proof route**: The full sequence of steps from the premises to the conclusion.

Do not cite or rely on a proof marked **Do not cite**.

Each premise appears before the step that uses it. Shared premises appear only once per route. Each part and alternative proof has its own route.

Each collection is grouped by primary MSC 2020 classification, with topics listed alphabetically within each group. Within a topic, prerequisites come first. The full proof route also includes premises from other topics.

Use your browser’s Find command to look up an MSC code in the catalogue. For example, a search for `32Q26` also finds stability questions that list it as a secondary code under Fano varieties (`14J45`).

Search the [reference index](REFERENCES.md) by author, arXiv identifier or DOI. Select a result title to see where and how the reference is used in the proof.

## Reading and citing individual parts

The result on the [global Gibbs threshold](../math/public-questions/gibbs-thresholds.md) contains several conclusions that can be cited separately.

- If you only need the finite-level inequality $\gamma_k \leq \delta_k$, cite [part (a)](../math/results/global-gibbs-limit/proofs/main.md#part-a).
- For the characterization of K-stability and K-semistability in terms of the global Gibbs threshold, cite [part (d)](../math/results/global-gibbs-limit/README.md#part-d). The criterion for K-stability is $\gamma > 1$; for K-semistability it is $\gamma \geq 1$.

The two parts have different proof routes. [Part (a)](../math/results/global-gibbs-limit/PROOF-ORDER.md#r-9k5iek0w-a) uses only one direction of the comparison theorem. [Part (d)](../math/results/global-gibbs-limit/PROOF-ORDER.md#r-9k5iek0w-d) also requires a reverse estimate, a limiting identity and the valuative criteria.

## Checking assumptions and dependencies

The [Gushel–Mukai question](../math/public-questions/gushel-mukai-fano-varieties.md) asks whether every smooth Gushel–Mukai Fano variety is K-stable.

- For a special fivefold, one [sufficient condition](../math/results/special-gushel-mukai-varieties/README.md) is that its branch fourfold satisfy $\delta \geq 15/14$.
- Check the [ordinary fourfold criterion](../math/results/ordinary-gushel-mukai-fourfolds/README.md). For a branch containing no plane, the rank-three cone case gives this bound under two further conditions. A smooth distinguished quadric gives uniform K-stability, but the [fivefold proof](../math/results/special-gushel-mukai-varieties/proofs/main.md) treats this case separately, without assuming the same numerical bound.

Before citing a result, check its assumptions, then follow the proof route to check the assumptions of each result it uses.

See also the [remaining open cases](OPEN-CASES.md#public-questions).
