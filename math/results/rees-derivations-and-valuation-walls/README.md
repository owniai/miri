# Rees derivations, simultaneous comparison and accumulation of valuation walls `R-SSR0OK7W`

<!-- navigation -->
[T-25G0W81X](../../theory/valuations-and-filtrations.md) · [Results](../../../RESULTS.md)
<!-- /navigation -->

**Claim** Work over an algebraically closed field $k$ of characteristic zero. Let $C$ be a closed rational simplex of Kollár valuations, normalized by $A_{X,\Delta}=1$, in a monomial chart of an isolated rational complement $D$ on a klt closed germ. If the finite denominator condition below holds at each rational point of $C$, then $C$ admits a finite rational triangulation by simplices realized on Kollár models.

Independently, let $R$ be an affine integral $k$-algebra of dimension $n\ge2$ or its localization at a closed point. Let $v_t$, $0\le t\le t_0$, be a pointwise continuous path of real valuations trivial on $k$, centered at that point in the local case. Assume $v_t(h)$ is concave for each $0\ne h\in R$ and affine on an initial interval depending on $h$. Write $v=v_0$ and $d(h)=\partial_{0+}v_t(h)$. Assume $d\ge0$ on $R\setminus\{0\}$ with some strict inequality.

Choose algebraically independent $h_1,\ldots,h_{n-r}$ from the affine ring, $1\le r\le n$, such that $v_t$ restricts to a fixed valuation of $K=k(h_i)$ on a common initial interval. With no $h_i$ take $K=k$. Write $T$ for the localization of the affine ring by the nonzero polynomials in the $h_i$. Then $v_t\ge v$ on all of $R$ for a common short interval, strictly on some element for $t>0$, in either of the following situations.

* The relative dimension $r$ is one. It suffices that the second-degree-zero part of $\operatorname{gr}_{(v,d)}R$ have transcendence degree $n-1$.
* In any relative dimension, $T$ is finite over a normal affine $K$-subalgebra $B$ satisfying the two conditions below. The joint condition on powers below can replace both finiteness and the branch condition.

The first condition concerns only the base of this finite map. Let $B$ be generated over $K$ by finitely many affine curve algebras $B_i\subset T$. Require each path on $B_i$ either to have a strictly positive initial derivative on some element or to be constant on the whole algebra on a common initial interval. The alternative for the factors is automatic if $v$ is Abhyankar over $k$. Assume that

$$
v(b)=\sup_{b=\sum_j\prod_i b_{ij}}\ \min_j\sum_i v(b_{ij}),\qquad b_{ij}\in B_i,\quad 0\ne b\in B .
$$

Zero terms are omitted. In particular one can take a polynomial algebra on any number of elements with algebraically independent $v$-initials over $\operatorname{gr}_v K$, or such a polynomial algebra over one moving normal curve ring with independence over the graded ring of that curve.

For the second condition put $L=\operatorname{Frac}T$. In a finite normal closure of $L/\operatorname{Frac} B$ extend $v$ once, and write $w$ for the distinct other restrictions to $L$ obtained by conjugation over $\operatorname{Frac}B$. If this set is nonempty require

$$
\inf_{c}\ \frac{d(c)}{\min_w(w(c)-v(c))}=0,
$$

where $0\ne c\in T$ is integral over $B$ and the denominator must be positive. One separator with $d(c)=0$ suffices. In particular no extra condition is needed when the extension is unique. The separation test uses the initial valuation and slopes. It does not require a family of compatible extensions of the moving valuations.

More generally let $B$ satisfy only the first condition, with $L/\operatorname{Frac}B$ finite. Put $H(a)=\max(\{0\}\cup\{v(a)-w(a)\}_w)$. It suffices that for each nonzero $f\in T$ there exist $m_j\ge1$ and $0\ne c_j\in T$ with $a_j=c_j f^{m_j}$ integral over $B$ and
$(d(c_j)+H(a_j))/m_j\to0$.
Neither exact branch separation nor an integral multiplier is required.

There is a quantitative variant. For any real $\lambda$ with $d\ge\lambda v$, apply the criteria to the residual slopes $d-\lambda v$, using $v_t/(1+\lambda t)$ for the fixed-field requirement. If the residual slopes are strictly positive somewhere and the criteria hold, then $v_t\ge(1+\lambda t)v$ simultaneously on a short interval. For instance, $n-1$ independent initials on the face $d=\lambda v$ suffice. If all residual slopes vanish and $v$ is Abhyankar, equality holds simultaneously without any factorization assumption.

The bound $n-1$ in the slope-zero criterion is sharp for these abstract paths. For every $n\ge3$ there is a path centered on a smooth closed germ, constant on a field of transcendence degree $n-2$, with slope-zero initial algebra of transcendence degree $n-2$ and with $d\ge0$ everywhere, strictly somewhere, for which **every** $t>0$ fails the simultaneous comparison. The construction starts at a non-Abhyankar valuation.

<!-- proofs -->
## Proofs

- [main](proofs/main.md) · [Proof route](PROOF-ORDER.md)
<!-- /proofs -->
