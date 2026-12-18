# Identifiers and dependencies

[Home](../README.md) · [Results](../RESULTS.md) · [Reading guide](READING-GUIDE.md) · [简体中文](IDENTIFIERS-AND-DEPENDENCIES.zh-CN.md)

An identifier specifies the result, part or proof being cited. Dependencies show which premises a proof uses.

## What identifiers refer to

| Object | Meaning | Example |
|---|---|---|
| Topic | Theory (`T`), public question (`Q`), construction (`C`) or application (`A`) | [Q-P25SDCQ0](../math/public-questions/gibbs-thresholds.md) |
| Standalone result | A statement with its own hypotheses and conclusion | [R-9K5IEK0W](../math/results/global-gibbs-limit/README.md) |
| Part | A separately citable assertion in a joint statement | [R-9K5IEK0W.a](../math/results/global-gibbs-limit/README.md#part-a) |
| Supporting result | A self-contained statement registered under an owner | `R-7K3MX9P2.0A` (illustrative) |
| Part of a supporting result | One assertion of a joint supporting statement | `R-7K3MX9P2.0A.a` (illustrative) |
| Alternative proof | A named argument for the same statement | `R-7K3MX9P2.0A:geometric` (illustrative) |

- **Corollaries** specialize general theorems and have their own statements and proofs.
- **Parts** share a common setting and can be cited separately.
- **Supporting results** have their own assumptions, conclusions and proofs and can be cited directly.
- **Shared auxiliary lemmas** keep their own result identifiers. They appear in proof routes but have no separate catalogue entry.
- **Alternative proofs** establish the same claim under the same assumptions but may use different premises and methods.

## How to read an identifier

Take `R-7K3MX9P2.0A.a:geometric` as an example:

- `R-7K3MX9P2`: standalone result
- `.0A`: supporting result
- `.a`: part
- `:geometric`: alternative proof

The last three components are optional.

| Component | Rule |
|---|---|
| Topic, standalone result or shared auxiliary lemma | A type prefix, a hyphen and eight uppercase letters or digits |
| Supporting result | A dot followed by two uppercase letters or digits |
| Part | A dot followed by one or more lowercase letters |
| Alternative proof | A colon followed by the proof name |

Identifiers are case-sensitive, and leading zeros are significant. For example, `.AB` denotes a supporting result, while `.ab` denotes a part. Identifiers remain unchanged when titles or file paths change.

When citing a proof, omit the proof name to refer to the main proof.

- `R-7K3MX9P2.a`: the main proof of part (a).
- `R-7K3MX9P2.a:geometric`: the geometric proof of part (a).

## What a dependency means

Each proof lists its direct premises and explains how they are used. Each dependency points to a specific proof of a statement or part. Following these dependencies reveals the full proof route.

For example, [R-9K5IEK0W.a](../math/results/global-gibbs-limit/proofs/main.md#part-a) uses only the forward bound [R-IU8G4KXR.a](../math/results/finite-level-threshold-comparison/proofs/main.md#part-a) from the comparison theorem, so its [proof route](../math/results/global-gibbs-limit/PROOF-ORDER.md#r-9k5iek0w-a) omits the reverse bound.

## Stable citations

Cite the permanent identifier. To specify an exact version, include a permalink to the corresponding Git commit.
