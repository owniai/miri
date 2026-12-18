# Proof `R-GANW0YS9`

<!-- navigation -->
[Statement](../README.md) `R-GANW0YS9` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-WM08P1XJ](../../logarithmic-jacobian-bound/proofs/main.md) — Provides the positive matrix $P$, normalized jets and nonnegative depth levels.
<!-- /inputs -->

**Argument** Starting from $S=\varnothing$, add the first $i\notin S$ with $e^{ku_i}T_{i,0}M^{-1}T_{i,0}^*>e^{k\varepsilon j}$, updating $M$ after each addition. This greedy rule is measurable since every choice tests finitely many Borel inequalities. At termination, taking logarithms gives the pointwise selection bound with scaling loss $2A_r(\log k)/k$.

For the counting argument, fix a very ample degree. At each point choose two sections of that degree: the first has unit value, and the second has a simple zero with unit derivative in the first coordinate. Right inverses for first jets are uniformly bounded on the finitely many compact patches. Multiplying $r-t$ copies of the first by $t$ copies of the second gives $h_t$ of a common fixed degree $q_0$, of order $t$ and with leading derivatives uniformly bounded below in metric units for $0\le t\le r$.

Use the auxiliary space $V_{k+q_0}$ of dimension $N_{k+q_0}$. At these same labels take matrices $T_i^+=T_{k+q_0,r}(x_i)$ and $M^+=I+\sum_{i\in S} e^{ku_i}(T_i^+)^*T_i^+$. At each addition choose $p$ with $p^*Mp=1$ and $e^{ku_i}|T_{i,0}p|^2>e^{k\varepsilon j}$. Let $C$ be the matrix of columns $p h_t$, $0\le t\le r$, at degree $k+q_0$, using the fixed-degree sections adapted to $x_i$. Then $C^*M^+C\le k^{C_\varepsilon}I$. Indeed $\|ph_t\|_2\le C_\varepsilon\|p\|_2$ and Leibniz gives $\|T_z^+(ph_t)\|\le k^{C_\varepsilon}\|T_zp\|$ at every selected point $z$, by bounded derivatives of the fixed-degree factors on all patches. The weights are identical on the two spaces. Let $A$ consist of the first-coordinate rows of $T_i^+$ of orders $0,\ldots,r$. By triangularity, $|\det(AC)|^2\ge k^{-C_\varepsilon}|T_{i,0}p|^{2(r+1)}$. In particular $C$ has independent columns. Writing $M^+_{\mathrm{new}}$ for the matrix after the addition, the determinant lemma and positivity give

$$
\begin{aligned} \frac{\det M^+_{\mathrm{new}}}{\det M^+} &\ge \det(I+e^{ku_i}A(M^+)^{-1}A^*)\\ &\ge e^{(r+1)ku_i}\frac{|\det(AC)|^2}{\det(C^*M^+C)} \ \ge k^{-C_\varepsilon}e^{(r+1)k\varepsilon j}. \end{aligned}
$$

The middle bound follows from $(M^+)^{-1}\ge C(C^*M^+C)^{-1}C^*$ by orthogonal projection. Hence each step increases $\log\det M^+$ by at least $(r+1)k\varepsilon j/2$ for large $k$, uniformly for $j\ge1$. Since $\|T_i^+\|\le1$, the final log determinant is at most $N_{k+q_0}(kj/\varepsilon+\log(N+1))$. Dividing by the step bound gives $|S|\le 3N/((r+1)\varepsilon^2)\le\varepsilon^6 N$ for large $k$, as $N_{k+q_0}/N\to1$.

Finally $\operatorname{tr}(P^{1/2}e^{ku_i}K_iP^{1/2})\le1$ at each selected label. Hence $I\le M\le(N+1)P^{-1}$, proving the determinant bound and giving $\lambda_{\max}(M^{-1})\ge1/(N+1)$. The supremum of the squared norm of a unit section in this eigendirection is at least one. The reverse bound on $\sup v$ follows from $M^{-1}\le I$ and submean. This proves the matrix bounds.

**Notes** The auxiliary degree shift depends on $\epsilon$ and stays fixed as $k$ grows. The upper bound on the scale is never assumed uniform.
