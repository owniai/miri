# Proof `R-JVTH2G3M`

<!-- navigation -->
[Statement](../README.md) `R-JVTH2G3M` · [T-FHXHTAH9](../../../theory/finite-series-and-determinant-thresholds.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Maximize $Q-Ce$ among the indicated lattices. For $\mathcal H=\mathcal L$ the value is nonnegative. By the length identity the value is at most $A-(C-1)e$, so only bounded integral $e$ and bounded integral $\sum_i d_i$ need be considered. In particular a maximum exists and $Ce\le Q$ there.

If the displayed map has rank $u<|I|/(nC)$, choose $J\subset I$ consisting of $u$ coordinate functionals spanning its row space on $T_0$. Replace $\mathcal H$ by
$\mathcal H^\prime=\bigcap_{j\in J}\{D\in\mathcal H:D x_j\in t\Lambda_j\}$.
Each condition costs at most $n$ in colength and defines the Lie subalgebra $\ker(\mathcal H\to\Lambda_j)+t\mathcal H$, since the kernel kills the coordinates and $t\mathcal H$ is a Lie ideal. For every $i\in I$, the new image modulo the *old* $t\Lambda_i$ is annihilated by $\ell_i$. Thus $Q$ increases by at least $|I|$ and $e$ by at most $nu$, contradicting maximality.

**Notes** The vanishing condition is the sum of the kernel killing the local coordinates and the uniformizer times the lattice. The latter is a Lie ideal since all derivations preserve the uniformizer ideal.
