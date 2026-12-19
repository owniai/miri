# A rational wall rule for graph capacities `R-VBJOZC9Q`

<!-- navigation -->
[T-HH6IWLFU](../../theory/stable-graph-volumes.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**MSC 2020** · Secondary: `52B20`

**Claim** Let $\Gamma$ be a finite connected graph with vertices $V_\Gamma$ and edges $E$. Give its vertices real degrees $d_v$ of nonnegative total $V$. Choose an orientation and write $D_\Gamma$ for inflow minus outflow. For $S\subseteq E$ and $x\ge0$ set

$$
H_S(x)=\mathbf1\{\exists b\in\mathbb R^E:\ d+D_\Gamma b\ge0,\ b_e^2\le2x_e\ (e\in S)\} .
$$

Flows are signed. Edges outside $S$ have no constraint and may be contracted, adding degrees. Define the formal series

$$
K_\Gamma(X)=\int_{\mathbb R_+^E} e^{\sum_e x_e X_e}\sum_{S\subseteq E}(-1)^{|S|}H_S(x)\,\mathrm dx . \tag{2.1}
$$

The alternating sum has bounded support. The edgeless graph gives $1$, a loop gives zero, and two vertices joined by two parallel edges with a deficit $b>0$ on one side give $K_\Gamma(0,0)=-b^4/24$.

For each multi-index $\alpha\ge0$, $[X^\alpha]K_\Gamma$ is piecewise homogeneous of degree $2(|E|+|\alpha|)$ in $d$, with rational coefficients. On $V>0$ its first derivatives are locally Lipschitz. Both values and first derivatives have continuous traces at $V=0$, with the derivatives Lipschitz on bounded sets. The values there still equal (2.1).

For a stable graph of type $(g,n)$ put $K=2g-2+n>0$, $d_v=2g_v-2+n_v-\sum_{i\mapsto v}t_i$, with $n_v$ counting all flags and $t_i\ge0$ with $V=K-\sum t_i\ge0$. The only possible interior walls are $t(I)=\sum_{i\in I}t_i=h$, $1\le h<K$ integral. Coefficientwise, a finite sum over forests and bases gives both chamber polynomials and their differences across a wall. With any order on the edges it suffices to retain forests containing no cycle with its largest edge removed; only the forest edges need to be oriented independently.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
