# Proof `R-4EHXNONQ`

<!-- navigation -->
[Statement](../README.md) `R-4EHXNONQ` · [Q-U6ELXQAR](../../../public-questions/vanishing-sequences.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** Write $R_m=H^0(X,mL)$, $N_m=\dim R_m$ and $F_m^\lambda=\{s:v(s)\ge\lambda\}$ using a frame at the centre. The empirical measure gives mass $1/N_m$ to each order divided by $m$ of a filtration-adapted basis. This is independent of the basis and converges weakly to a probability measure by Boucksom–Küronya–Maclean–Szemberg. Multiplication makes the unscaled width superadditive. Since $R_m\ne0$ for all large $m$, its normalized width tends to the supremum $B$, finite by linear growth. Ratios in a sufficiently large degree generate the function field by bigness, so $B>0$.

Choose nonzero $f,g\in R_\ell$ with $D=v(f)-v(g)>0$. For integral $r\ge0$ with $r\ell\le m$, intersect $F_m^\lambda$ with $g^rR_{m-r\ell}$, losing at most $N_m-N_{m-r\ell}$ dimensions. Sending $g^rh$ to $f^rh$ embeds this intersection in $F_m^{\lambda+rD}$. Thus $\dim F_m^\lambda-\dim F_m^{\lambda+rD}\le N_m-N_{m-r\ell}$. For $(a,a+t)$ with $0<t<D/\ell$, take $\lambda=ma$ and $r=\lceil mt/D\rceil$. The empirical mass is at most $1-N_{m-r\ell}/N_m$. Since $N_j\sim\operatorname{vol}(L)j^n/n!$, the open-set inequality under weak convergence gives $\mu((a,a+t))\le1-(1-t\ell/D)^n$. Let $D/\ell$ approach $B$. For $t\ge B$ use total mass one. The bound excludes atoms by shrinking intervals, so either endpoint may be included. Covering by intervals and using $1-(1-t/B)_+^n\le nt/B$ gives $\mu\le(n/B)\,dt$. For the hyperplane order of $\mathcal O(1)$ on $\mathbf P^n$, the fraction with order at least $mt$ tends to $(1-t)^n$ for $0\le t\le1$ by counting monomials. Hence the interval estimate and the density constant are sharp.

**Notes** Question 2.26 asks whether $\mu_{L,v}$ is absolutely continuous for all real valuations of linear growth. Theorem A(i)–(ii) gives a probability limit for big $L$ on a normal projective variety and leaves open a possible atom at the upper endpoint. Section 2.1 uses real rank one, triviality on the algebraically closed ground field and a centre on $X$, in arbitrary characteristic. The zero valuation would give a Dirac mass. The replacement argument needs exact additivity and does not apply to arbitrary multiplicative filtrations.

**References**

- [Question + Result] [Boucksom–Küronya–Maclean–Szemberg, §2.1, Theorem A(i)–(ii) and Question 2.26](https://arxiv.org/abs/1306.2181v2) — for the rank convention, weak convergence and absolute continuity question.
