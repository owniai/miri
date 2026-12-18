# Proof `R-4LIH7O05`

<!-- navigation -->
[Statement](../README.md) `R-4LIH7O05` · [Q-K2ILA7FL](../../../public-questions/ambient-empirical-rate.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-ACJBAUWU](../../log-fano-surface-contractions/proofs/main.md) — Use the log Fano surface, its group, finite masses, log volume density and contraction formula for the energy.
<!-- /inputs -->

**Argument** Use the surface calculation with $\tau=4/9$ and $\tau_k=(4k+2)/(9k+6)$. It gives the triviality of the connected group and finite positive mass since $b=a/\tau<a/\tau_k$. These are the levels of §2.1 and Remark 2.3 ($k\Delta$ integral). The trivial group is reductive, the positive metric is invariant, and zero is a regular value of the map into the zero vector space. The log volume and determinant energy thus give exactly the measure of §4.2.3 at $\beta=-b$.

Start with a smooth probability density supported on a compact subset of the chart with $z\ne0$ and $w\notin\{-1/i:1\le i\le4\}$. Under $z\mapsto e^{-j/2}z$ its pushforward has entropy $aj+O(1)$ and energy $\tau j+O(1)$. At $b=a/\tau$ the linear terms cancel. The weak limit, however, is supported on $D$ and therefore has infinite cost since $\nu(D)=0$.

To see the entropy estimate, use the factor $e^{ax}$ of the log volume, with the remaining factors bounded above and below on the contracting support for all sufficiently large $j$, away from the four intersections. The energy estimate follows from the contraction identity since the potential difference is bounded there. Hence $F$ fails to be weakly lower semicontinuous.

**Notes** The printed claim specifies a lower semicontinuous rate up to a finite constant. Section 3.2.7 assigns infinite cost at infinite energy. No finite constant restores lower semicontinuity. This concerns the critical implication from eventual finiteness, outside the strict-margin assertions: replacing $b$ by $b+\epsilon$ makes the same costs tend to $-\infty$.

**References**

- [Question] [Andreasson–Berman–Svensson, arXiv:2511.16173v4](https://arxiv.org/abs/2511.16173v4) — §2.1 and Remark 2.3, pp. 11–12 (levels); §3.1, (3.2), (3.7) and §3.2.7 after (3.17), pp. 23–27 (background, energy and infinite costs); pp. 37–38, 40–41 (determinant, Gibbs measure and §4.3, Conjecture 4.7 B(ii)).
