# A lattice with a rank lower bound `R-JVTH2G3M`

<!-- navigation -->
[T-FHXHTAH9](../../theory/finite-series-and-determinant-thresholds.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Let $Y=X^N$ for an $n$-dimensional complex projective klt pair $(X,\Delta)$ with effective rational boundary. Write $\Delta^{[N]}$ for the sum of its pullbacks, and fix a divisorial order $v$ over $Y$.

Choose a log resolution $\pi:Z\to X$, and write $K_Z+B=\pi^*(K_X+\Delta)$, allowing negative coefficients in $B$. On a smooth model $P\to Z^N$ let $E$ realize $v=\operatorname{ord}_E$. All constructions on $P$ are near the generic point of $E$. Denote the $i$th map to $Z$ by $x_i$, choose local étale coordinates adapted to $B$ there, and also denote their pullbacks by $x_{i1},\ldots,x_{in}$. Let $K=\mathbb C(P)$, $R=\mathcal O_{P,E}$, $t$ a uniformizer and $\kappa$ the residue field. Put $B_i=v(x_i^* B)$, meaning the order of the pulled back rational divisor.

Let $\mathcal L$ be the lattice of derivations of $K$ generated over $R$ by $t\partial_t$ and the remaining coordinate derivatives for local étale coordinates starting with $t$ on $P$. It preserves each $t^jR$, $j\in\mathbb Z$, and is closed under brackets. Identify a derivation $D$ with $(D x_i)_i$ in $\bigoplus_i K^n$. This is an isomorphism over $K$ by generic separability. The logarithmic Jacobian is the usual Jacobian times $t$, so
$A=A_{Y,\Delta^{[N]}}(v)= \operatorname{length}_R\big((R^n)^N/\mathcal L\big)-\sum_i B_i$.

For a full sublattice $\mathcal H\subset\mathcal L$ closed under brackets, set $\Lambda_i=\{D x_i:D\in\mathcal H\}$, $d_i=\operatorname{length}_R(R^n/\Lambda_i)$, $e=\operatorname{length}_R(\mathcal L/\mathcal H)$ and $Q=\sum_i(d_i-B_i)$.
If $x_{ia}=0$ is a boundary component, $D x_{ia}\in x_{ia}R$. Thus $d_i$ dominates the sum of the orders of all local reduced boundary components, and $d_i-B_i\ge0$. Put $\Lambda=\bigoplus_i\Lambda_i$, $W_i=\Lambda_i/t\Lambda_i$ and $W=\bigoplus_i W_i$.
For $s\ge0$ let $T_s$ be the image of $t^{-\lfloor s\rfloor}\mathcal H\cap\Lambda$ in $W$. By Smith normal form its codimension $c_s$ counts the elementary divisor exponents of $\mathcal H\subset\Lambda$ exceeding $\lfloor s\rfloor$. Hence

$$
T_0\subset T_s,\qquad \int_0^\infty c_s\,ds=\operatorname{length}_R(\Lambda/\mathcal H)=A+e-Q.
$$

Given $C>1$ one can choose $\mathcal H$ with $Ce\le Q$ such that for every nonempty $I\subset\{1,\ldots,N\}$ and every choice $0\ne\ell_i\in W_i^*$, $i\in I$, one has

$$
\operatorname{rank}\left(T_0\longrightarrow\kappa^I,\quad z\longmapsto
                      (\ell_i(z_i))_{i\in I}\right)\ge |I|/(nC).
$$

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
