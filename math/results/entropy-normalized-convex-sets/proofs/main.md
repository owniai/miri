# Proof `R-WKMISS1Z`

<!-- navigation -->
[Statement](../README.md) `R-WKMISS1Z` · [T-UN2F9END](../../../theory/determinant-energies-and-probability-limits.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** By the forward estimate, $\mathbb E_Q|\mathbf h_k|\le C(1+d_Q)$, giving tightness and boundedness after normalization. In $\mathcal A_k$ we may replace $d_Q$ in the denominator by any larger finite number. Indeed, mix $Q$ with a conditional reference law, giving the latter weight $\epsilon$. Condition the reference on a subset of a fixed bounded-energy region of positive mass. For a target $d>d_Q$, choose by nonatomicity a subset of mass $e^{-NL}$ with $(1-\epsilon)d_Q+\epsilon L=d$. By the chain rule the error is at most the binary entropy of $\epsilon$ divided by $N$. Let $\epsilon\downarrow0$ at fixed $k$. This also gives zero.

To obtain convexity, take coefficients $\alpha_i$ of a convex combination and denominators $b_i=1+d_i$. Mix with probabilities $(\alpha_i/b_i)/S$ where $S=\sum_i\alpha_i/b_i$. Convexity of entropy gives a denominator at most $1/S$, so enlargement to $1/S$ realizes the desired convex combination.

Write $u(\rho)=(\delta_{\mathcal G(\rho)},\mathbf E(\rho))/(1+D(\rho))$. The generators of $\mathcal A_B$ have compact closure. At bounded entropy any limit has the form $r(\delta_{\mathcal G(\rho)},\mathbf E(\rho))$ with $0<r\le(1+D(\rho))^{-1}$, by lower semicontinuity and continuity on sublevels. At diverging entropy only the vector coordinate remains. The barycenters of probabilities on this compact closure with zero adjoined form $\mathcal A_B$, by continuity and density of finite mixtures. Thus $\mathcal K_B$ is the closed convex hull of zero and the cluster values of $\mathbf E/D$ as $D\to\infty$ on $B_f$. This proves the last equality in the support formula.

More precisely, for a barycenter $(\tau,t)$ let $\pi$ be the first marginal of $\tau$. Its nonzero-measure generators give $\tau=\mathcal G_*\pi$, use at least $\int(1+D)d\pi$ of the mixing mass and contribute exactly $\int\mathbf E\,d\pi$ to $t$. The remaining vector lies in $(1-\int(1+D)d\pi)\mathcal K_B$. Conversely use $u(\rho)$ with weights $(1+D)d\pi$ and place the remaining mass on the face. For mass $m_\pi>0$ this gives the limiting triple formula with $\Pi=\pi/m_\pi$, $d=m_\pi^{-1}-1$ and mean $t/m_\pi$.

By the forward estimate a normalized point of $\mathcal A_k$ is within $o(1)$ of the average of $u(\rho)$ with weights $(1+D(\rho))/(1+d_Q)$. Their total mass is at most $1+o(1)$, so rescaling if necessary gives the outer inclusion.

For the reverse inclusion, fix $\sigma$ in the recovery estimate. The forward estimate forces $Y_k\to \mathcal G(\sigma)$ in probability. Indeed $\rho\to\sigma$ in probability and $D(\rho)$ is tight, so continuity on entropy sublevels applies. Enlarging the denominator to $\max(1+d_Q,1+D(\sigma))$ therefore approximates $u(\sigma)$. Convexity and compactness give Hausdorff convergence, hence also realization of each finite-entropy limiting triple by actual laws. Indeed convergence of the masses of the normalized measure coordinates to $(1+d)^{-1}>0$ forces convergence of the denominators to $1+d$, and representatives of the closed sets can be approximated to arbitrary precision.

This gives the outer inclusion for the faces as well. For the reverse inclusion fix $k$ large and take $D(\sigma)\to\infty$ along any sequence giving a cluster value above. With the same enlarged denominator, the recovery estimate approximates this value within $o_k(1)$ uniformly, while the measure coordinate vanishes. Taking a subsequential limit at this fixed $k$ gives a point of $\mathcal K_k$. This order of limits is essential. Convexity finishes the convergence of faces.

Finally $\max_{z\in\mathcal K_k}c\cdot z$ is the infimum of $b\ge0$ such that $\mathbb E_Q c\cdot\mathbf h_k\le b d_Q+C_k$ for all $Q$, since a diverging excess over any larger slope would require $d_Q\to\infty$ and give a point on the face exceeding its support value. An integrable power $a>0$ gives the bound with $b=1/a$ by entropy duality. Conversely test on the normalized exponential restricted to $|\mathbf h_k|\le R$ and let $R\to\infty$ to obtain integrability for $ab<1$.

For the last test, if its normalizing constant is $Z_R$, then $\log Z_R/N=a\mathbb E_Q c\cdot\mathbf h_k-d_Q\le aC_k+(ab-1)d_Q$. The lower bound $d_Q\ge-N^{-1}\log\|\lambda_k\|$ is uniform in $R$. This proves the threshold formula, including zero support.

Thus $\inf\{d_Q:\widehat\mu_*Q=\Pi,\ \mathbb E_Q\mathbf h_k=t\}$ is asymptotically equicoercive and $\Gamma$-converges in the weak and Euclidean topologies to the stated least cost, extended by infinity outside its domain. Indeed bounded entropy gives tight joint laws and bounded means, and the gauge infimum is attained whenever finite.

**Notes** The mean coordinate must be retained separately from the joint law. Face convergence does not follow formally from convergence of the sets. The estimates are hypotheses here.
