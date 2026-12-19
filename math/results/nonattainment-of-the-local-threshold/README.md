# Nonattainment of the local threshold after henselization `R-IBQBQISX`

<!-- navigation -->
[Q-5P7KHGN6](../../public-questions/henselian-local-thresholds.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Over $k=\overline{\mathbb Q}$ there is a five-dimensional klt local scheme with zero boundary whose henselization $X=\operatorname{Spec}R$ admits a nontrivial real valuation $p$ centred at the closed point $o$, with $5<A_R(p)<5.02$, for which Kim's local threshold satisfies

$$
\delta(X,0;p)=\inf_w\frac{A_R(w)}{S(p;w)}=\frac{5}{A_R(p)}<1,
\qquad \frac{A_R(w)}{S(p;w)}>\frac{5}{A_R(p)}\quad\text{for every }w.
$$

Here $A_R$ is log discrepancy for the zero boundary, defined by the supremum of retraction discrepancies on projective log smooth models over the henselized scheme. The competitors $w$ are all nontrivial real valuations of $\operatorname{Frac}R$ trivial on $k$, nonnegative on $R$ and of finite log discrepancy. Their centres need only have $o$ in their closure; neither discreteness nor a rational rank condition is imposed. Allowing additional defined ratios with infinite numerator does not change the infimum. We assign no value to $\infty/\infty$.

More precisely, take $x=(x_1,x_2)^t$, $y=(y_1,y_2)^t$ and let the quaternion group $G=Q_8$ act simultaneously on $x,y$ by the generators

$$
\begin{pmatrix}\mathrm i&0\\0&-\mathrm i\end{pmatrix},\qquad
\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad \mathrm i^2=-1,
$$

fixing $z$. The local scheme is the germ of $\mathbb A_k^5/G$ at the image of the origin. With $S$ the henselization of $k[x_1,x_2,y_1,y_2,z]_{(x,y,z)}$, one has $R=S^G$ and $p$ is the restriction of a $G$-invariant valuation $p'$ on $\operatorname{Frac}S$. The infimum is approached by the restrictions of the ordinary orders along $x+t y=0$ for $t\in k$.

For the normalization, put $\mathfrak a_b(u)=\{h\in R:u(h)\ge b\}$ in the original ring even for nonclosed centres. For $t\ge0$ set

$$
V_p(w,t)=\limsup_{q\to\infty}\frac{5!}{q^5}\dim_k
\frac{\mathfrak a_{qt}(w)+\mathfrak a_q(p)}{\mathfrak a_q(p)},
\qquad \operatorname{vol}(p)=V_p(w,0),
$$

where $q$ ranges over positive reals. Then $0<\operatorname{vol}(p)<\infty$ and for every competitor

$$
0<S(p;w)=\frac{6A_R(p)}{5\operatorname{vol}(p)}\int_0^\infty V_p(w,t)\,dt<\infty.
$$

This answers Kim's Question 4.3 under the stated hypothesis of an algebraically closed field of characteristic zero for the local scheme. Kim separately requires an uncountable field in the convention for varieties. The construction uses countability of $\mathbb P^1(k)$ and does not settle the question with uncountability added.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
