# Proof of concentration of horizontal curvature on smooth families `R-VHGAOMWN.D2`

<!-- navigation -->
[Statement](../README.md) `R-VHGAOMWN.D2` · [T-KZVZAFY2](../../../../../theory/cone-surface-currents.md) · [Q-MGDWMQ69](../../../../../public-questions/sauvaget-current-comparison.md) · [Q-9G9I6NJK](../../../../../public-questions/chen-mullane-higher-angles.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs** None
<!-- /inputs -->

**Argument** **Comparing the two lifts.** The horizontal curvature at a differential is obtained by minimizing the cost of a lift. For the hyperbolic limit we only have to exhibit one lift with the correct cost. Constancy of area determines it. Write ${\,\mathrm{d}}\mu=\rho\,{\mathrm{d}x\,\mathrm{d}y}$ for hyperbolic area divided by $2\pi V$ on a smooth fiber. On $L=K_\pi+\sum_i(1-t_i)x_i$ use the hyperbolic weight $\phi=\log(2\pi V\rho)$, subtracting $(t_i-1)\log|z|^2$ in the marked frame. Its curvature $\vartheta$ restricts to $V\mu$. Our intermediate target is

$$
\Omega=\tfrac12\pi_*(\vartheta^2).
$$

For a smooth background of curvature $\theta_0$ let $w$ be the hyperbolic weight minus the background weight. Define the half-square by the change-of-weight expression for the Deligne pairing:

$$
\Omega=\tfrac12\pi_*\theta_0^2+ \tfrac12{dd^c}\pi_*\big(w(\vartheta+\theta_0)\big). \tag{6.1}
$$

For smooth weights this follows by factoring the difference of squares and commuting $dd^c$ with integration. Only vertical measures enter the change of weight. The formula is independent of the smooth background even for the singular weights below: changing the background by $h$ uses only $\int_C w\,dd^c h=\int_C h\,dd^c w$ in distributions. The local target for $T_{k,d}$ is $\Omega^d/d!$.

**Control at a moving cone point.** Here is a construction of the metric in the regularity class we need. First take positive angles. On a fixed curve choose a smooth background on $L$ of curvature $V\sigma$ for a smooth probability area $\sigma$, by the Poisson equation. The corresponding physical area divided by $2\pi$ is a measure $R$ with density a smooth positive multiple of $|z|^{2(t_i-1)}$ near each mark. Curvature $-1$ asks for

$$
dd^c w=e^w R-V\sigma .
$$

Choose $p>1$ with $p(t_i-1)>-1$ for all $i$. Solve $dd^c u=cR-V\sigma$ with $c=V/\int R$; then $u\in W^{2,p}\subset C^0$. Constant translates $u_-\le\log c\le u_+$ give lower and upper solutions. For $M>\max e^{u_+}$ iterate from $w_0=u_-$ by solving

$$
(dd^c-MR)w_{j+1}=(e^{w_j}-Mw_j)R-V\sigma .
$$

The linear operator from $W^{2,p}$ to $L^p$ is invertible: it is a compact perturbation of the Laplacian of index zero and the kernel vanishes by integration against the solution. Its inverse reverses order by the positive-part test. The right side decreases with $w_j$ in the interval, so the iterates increase and stay below $u_+$. Dominated convergence on the right gives convergence in $W^{2,p}$. The same sign test gives uniqueness, and integration gives area $2\pi V$. A bounded regular part in the cone asymptotic suffices: subtract the local Poisson solution for the $L^p$ right hand side and remove the bounded harmonic singularity.

As in the regularity argument of Schumacher–Trapani, Theorem 2.3, after extracting the prescribed powers in fixed marked disks the log density depends smoothly on the base and real analytically on the angles in $W^{2,p}$ with the above choice of $p$. Choose the smooth background weights linearly in the angles. The powers are analytic in $L^p$ with a small margin in $p$. The linearization is a Laplacian minus an a.e. positive $L^p$ potential, invertible by compact embedding and the energy identity. The implicit function theorem applies also when an angle exceeds one turn. Off the marks use interior regularity.

Write $\mu_k,w_k$ for the data at $t_i^{(k)}=m_i/k$ with smoothly convergent backgrounds, and $V_k=N/k$. On relatively compact smooth families, in a marked disk put $l=\log(R/|z|)$ and $a=t_i^{(k)}$. For fixed $0<A<B'$ the two model densities

$$
\frac{a^2}{|z|^2\sinh^2(a(l+B'))},\qquad \frac{a^2}{|z|^2\sinh^2(a(l+A))}
$$

bound the hyperbolic density from below and above if $B'$ is large and $A$ small. For the rim lower bound, enlarge each limiting angle slightly while keeping $V>0$. Eventually this fixed metric is smaller everywhere by the maximum principle: the density ratio tends to zero at each mark. For the upper bound use Schwarz comparison on disks about rim points. The model comparisons now follow by testing the log-density difference with its positive part, in the appropriate order. After cancellation of equal powers this is a bounded $W^{1,2}$ test on the full disk and no point mass remains. Since $a\ge1/k$, this gives

$$
|w_k|\le C+2\log(1+\min(l,k)),\qquad {\,\mathrm{d}}\mu_k\le C(1+l)^{-2}e^{-c l/k}{\,\mathrm{d}} l\,{\,\mathrm{d}}\theta . \tag{6.2}
$$

The bounds on compact sets off the marks give subsequential smooth limits by interior elliptic estimates. The limiting barriers at a cusp are both asymptotic to $|z|^{-2}l^{-2}$, with relative error $O(1/l)$. At the remaining marks the regular parts stay bounded. Thus the limit is complete at each cusp and is unique: the difference of log densities tends to zero at the cusps, and one tests its positive part above any positive level across the remaining marks. This constructs the mixed metric, gives full convergence off the marks and, by (6.2), gives total variation convergence of $\mu_k$ and convergence of the undifferentiated integrals in (6.1).

Differentiating the implicit equation in the base expresses each base jet through the same invertible linearization and lower jets, hence analytically in the positive angles. For arbitrary positive angles tending to cusp data the bound in (6.2) holds with $\min(l,k)$ replaced by $l$ and the exponential omitted. The smooth convergence off the marks includes base derivatives. In a smooth trivialization fixing the marked disks, differentiate the logarithm of the density relative to a fixed smooth positive area form. This gives a global scalar; on the disks the reference density has zero base derivatives, and off them the extra terms involve only lower jets and their spatial derivatives. On each disk a base derivative $h$ of the log density satisfies $(\Delta-2e^\phi)h=e^\phi P$, where $P$ involves only lower derivatives. On the complement the additional terms from changing the background are bounded by interior estimates. Constant barriers give a uniform bound on $h$ inductively, since $e^\phi$ has a positive lower bound on that complement. The maximum principle applies on the whole compact fiber to the differentiated equation in a smooth background; on the disk rims the extra coefficient derivatives involve only lower base derivatives and their interior spatial derivatives. Interior estimates and these bounds at *every* base order give subsequential smooth convergence on compact sets off the marks, with the limit already unique at order zero. The same bounds dominate the base derivatives in (6.1) by (6.2), so the pairing is smooth in the base also at cusp data. At a cusp $w$ is $-2\log l+O(1/l)$ up to a smooth term. On unit cylindrical strips the equation and the oscillation bound give gradient $O(1/l)$. In particular its Dirichlet energy is finite, and the vanishing boundary flux proves the curvature equation in distributions with no atom there.

**The identity used in the proof.** For a matrix $G$ write ${\mathfrak f}(G)={\mathrm i}\sum G_{a\bar b} {\,\mathrm{d}} s_a\wedge{\,\mathrm{d}}\bar s_b$. Define $G$ by $\Omega=V{\mathfrak f}(G)/(2\pi)$. Along a base disk choose a smooth lift $X=\partial_s+\xi\partial_z$ equal to $\partial_s$ in the marked coordinates, and put

$$
b=\xi_{\bar z},\qquad a_\rho=\partial_z\log\rho,\qquad A_b=\partial_z b+a_\rho b,\qquad c_0=\pi V .
$$

We suppress ${\,\mathrm{d}}\bar z$ in $(0,1)$-forms. Their squared norm is integrated against ${\mathrm{d}x\,\mathrm{d}y}$. The coefficient $b$ represents the Kodaira–Spencer class $v$ of $\partial_s$.

**Lemma 6.1.** The logarithmic variation $f=X\phi+\partial_z\xi$ of the area satisfies

$$
G(v,v)=\int |b|^2{\,\mathrm{d}}\mu- \left(\int|f|^2{\,\mathrm{d}}\mu+c_0^{-1}\int|\bar\partial f-A_b|^2{\mathrm{d}x\,\mathrm{d}y}\right). \tag{6.3}
$$

The cost in parentheses is approximated by costs of smooth functions vanishing near every marking.

*Proof.* First take positive angles. Write $H=(\phi_{a\bar b})$ in coordinates $(s,z)$ off the marks, so $H_{z\bar z}=c_0\rho$. Differentiating the constant area gives $\int f{\,\mathrm{d}}\mu=0$. Differentiating once more along $\bar X$ and using

$$
\bar X f=H(X,\bar X)+(\partial_z+a_\rho)(\bar X\xi)-|b|^2, \qquad H(X,\partial_{\bar z})=\bar\partial f-A_b
$$

gives $\int H(X,\bar X){\,\mathrm{d}}\mu=\int(|b|^2-|f|^2){\,\mathrm{d}}\mu$. The divergence integrates to zero since $\xi=0$ near the marks. Expanding $\det H=c_0\rho H(X,\bar X)-|\bar\partial f-A_b|^2$ in $\Omega_{s\bar s}/{\mathrm i}=(2\pi^2)^{-1}\int\det H\,{\mathrm{d}x\,\mathrm{d}y}$ gives (6.3). This integral agrees with (6.1) by smoothing the regular parts of the weights in the marked charts. The vertical second derivatives converge in $L^p$, the mixed ones in $L^2$, and the two base derivatives uniformly, by the regularity above.

For a cusp pass to the limit through positive angles. The function $f$ is uniformly bounded, and $\partial_z(\bar\partial f-A_b)=c_0\rho f$ by differentiation. Testing this equality against $\bar f$ bounds $\|\bar\partial f\|_2$ uniformly. The limit solves the same distributional equation by (6.2) and weak $W^{1,2}$ compactness. Testing it again gives convergence of the derivative norms since the density term converges by boundedness and (6.2), and $A_b$ is supported off the marks. The test is justified by bounded smooth approximation in $W^{1,2}$ and a.e. convergence. This proves (6.3). Logarithmic cutoffs at the finitely many points have Dirichlet energy tending to zero, so boundedness of $f$ gives the last assertion.

**Products of continuous weights.** We give the continuous case of the Bedford–Taylor product rules needed here and at the boundary. Locally add smooth potentials as necessary to work with continuous plurisubharmonic functions. Their mixed products are the limits of products of smooth convolutions, positive, closed and independent of regularization. Indeed for a closed positive product $S$ of smaller degree, define $dd^c u\wedge S=dd^c(u S)$. In the smooth approximation, masses on smaller balls are bounded inductively by moving $dd^c$ to a cutoff against powers of the Euclidean form, at cost $C\|u\|_\infty$ times the previous mass. Thus locally uniform convergence of the functions and weak convergence at the previous degree give the asserted convergence by induction, including symmetry. The same identities apply after undoing smooth shifts.

These products give no mass to a proper analytic set. Induct on degree, working inside a ball where the set lies in $\{h=0\}$, $h$ holomorphic, not identically zero, $|h|<1$. Take smooth plurisubharmonic $-1\le v_l\le0$ equal to $-1$ near $\{h=0\}$ and tending to zero elsewhere (smooth convex truncations of $l^{-1}\log|h|$). By induction $v_l S\to0$ and $v_l^2 S\to0$. Thus $dd^c v_l\wedge S$ has mass tending to zero on smaller balls, and so does $\mathrm i\partial v_l\wedge\bar\partial v_l\wedge S$ by differentiating $v_l^2$. For a nonnegative compactly supported cutoff $\zeta$, move $dd^c$ in $\int -\zeta v_l\,dd^c u\wedge S$ to $-\zeta v_l$, inserting a complementary Euclidean power. All terms tend to zero by these bounds and Cauchy–Schwarz. This proves the assertion for $dd^c u\wedge S$.

**The corresponding lift of a differential.** Let $Y_1,\ldots,Y_N$ be the extra zeros of an ordinary section $q$, $Z_q=\sum_jY_j$, ${\,\mathrm{d}}\nu_q=|q|^{2/k}/\int |q|^{2/k}=\rho_q\,{\mathrm{d}x\,\mathrm{d}y}$ and $a_q=\partial_z\log\rho_q$. For an affine vertical variation $\dot q$ the Hermitian Hessian of $k\log\int |q|^{2/k}$ is

$$
k^{-1}\operatorname{Var}_{\nu_q}(\dot q/q). \tag{6.4}
$$

Indeed the mixed derivative of $|z|^{2/k}$ has locally integrable density $k^{-2}|z|^{2/k-2}$ and no atom at zero. This proves the formula by translation at a moving zero. It is strictly positive modulo scaling. On the projective fiber the area weight is continuous and plurisubharmonic across the exceptional analytic locus by removability. Thus $\alpha_k^m$ has mass one by comparison with a smooth Fubini–Study weight (telescope and use Stokes), and gives full mass to ordinary sections by the preceding argument. Denote its expectation by ${\mathbb E}_k$.

Define $G_q$ by writing $\alpha_k$ on the orthogonal complement of the vertical tangent space as $-k{\mathfrak f}(G_q)/(2\pi)$. Taking full vertical degree gives

$$
T_{k,d}=\binom{m+d}{d}(2\pi k)^{-d}{\mathbb E}_k[{\mathfrak f}(G_q)^d]. \tag{6.5}
$$

**Lemma 6.2.** For a smooth Beltrami representative $b$ vanishing near the marks,

$$
G_q(v,v)=\int|b|^2{\,\mathrm{d}}\nu_q-\min_{F,u_j}\int|F|^2{\,\mathrm{d}}\nu_q , \tag{6.6}
$$

$$
\bar\partial F=\partial_z b+a_q b+ \frac{\pi}{k}\sum_j u_j\delta_{Y_j} . \tag{6.7}
$$

The constraint is distributional, with coordinate delta relative to ${\mathrm{d}x\,\mathrm{d}y}$ and $u_j$ tangent vectors. In particular $G_q(v,v)\le\|v\|_{\mathrm{Teich}}^2$.

*Proof.* Take a lift $X$ as in Lemma 6.1 inducing $b$. Changing representatives amounts to adding a smooth vertical field vanishing at the marks, holomorphic near them since $b=0$ there. For a holomorphic family $q=q(s,z)(dz)^k$ set

$$
F=k^{-1}X\log q(s,z)+\partial_z\xi .
$$

This is the logarithmic derivative along $X$ of the unnormalized area element, and is bounded near the marks. Differentiation in $\bar z$ gives (6.7): at a moving zero the pole coefficient is $(\xi(Y_j)-\partial_s Y_j)/k=u_j/k$, with bounded remainder. Conversely subtract one lift, available by local freeness. The difference solves $\bar\partial$ with just point sources, hence is meromorphic with at most simple poles there. Multiplication by $kq$ gives an allowed vertical variation. Solvability requires exactly the $g$ pairings with holomorphic one-forms to vanish.

Off the divisor $\bar X F=(\partial_z+a_q)(\bar X\xi)-|b|^2$, as in Lemma 6.1 with zero log-density Hessian. Differentiating the area twice therefore gives

$$
\partial_{s\bar s}\log\int |q|^{2/k}
=\operatorname{Var}_{\nu_q}F-\int |b|^2\,d\nu_q .
$$

Indeed the mixed derivative across a moving zero is the locally integrable one used in (6.4); the divergence has zero integral, with boundary flux $O_q(r^{1+2/k})$ at a zero and $O_q(r^{2m_i/k})$ at a mark since $\bar X\xi=O(|z|)$ there. Minimizing first in the additive constant of $F$ realizes the variance. Minimizing over all projective lifts takes the horizontal block since the vertical Hessian is positive. This proves (6.6). Take the infimum of $\|b\|_\infty$ for the upper bound: truncation near the marks and smoothing a bounded representative approximate its pairings with integrable quadratic differentials with arbitrarily small increase in norm; fixed smooth compactly supported representatives correct these finitely many pairings.

In particular $\alpha_k/k$ is locally bounded below by a smooth negative base form, also across the exceptional set by continuity and removability after adding a base potential. Hence the continuous products just described compute the integrals over the ordinary stratum.

**Concentration on the smooth locus.** We use the probability measure $\alpha_k^m$ in two ways. Its entropy bound describes the locations of the poles of admissible lifts. The same bound identifies the average horizontal curvature. These facts force concentration once the hyperbolic lift can be approximated by admissible ones.

**Sampling and the first moment.** Let $h_k$ be the hyperbolic metric on $L_k$ at the angles $m_i/k$, so $c_1(h_k)|_C=N\mu_k$. On each fiber put

$$
u_q=k^{-1}\log |q|_{h_k}^2,\qquad a=k\log\int e^{u_q}{\,\mathrm{d}}\mu_k,\qquad b=k\int u_q{\,\mathrm{d}}\mu_k .
$$

Here $b$ is a potential, unrelated to the Beltrami differential. Then ${dd^c} a=\alpha_k$ and $(a-b)/k$ is the relative entropy of $\mu_k$ with respect to $\nu_q$. The advantage of $b$ is that its vertical curvature samples points independently.

**Lemma 7.1.** For each smooth fiber, ${\mathbb E}_k(a-b)/k\to0$. In probability, $\nu_q\to\mu$ in total variation and $Z_q/N\to\mu$ weakly.

*Proof.* For two fiber weights $a,b$ of positive curvature their change of energy is

$$
\mathcal E(a,b)=\sum_{j=0}^m \int_{{\mathbb P} E_k(C)}(a-b)({dd^c} a)^j({dd^c} b)^{m-j}.
$$

It is additive in successive changes. Integration by parts orders the summands, giving, with $\beta={dd^c} b$ on the fiber,

$$
\int(a-b)\alpha_k^m\le \frac{\mathcal E(a,b)}{m+1} \le\int(a-b)\beta^m. \tag{7.1}
$$

These facts hold for continuous weights by uniform approximation using unitary averages. Continuity of $b$ follows from local $L^s$ continuity of logarithms of moving linear factors for finite $s$, since for each $k$ the density of $\mu_k$ belongs to some $L^p$, $p>1$.

By Poincaré–Lelong, $\beta$ averages the hyperplanes $q(y)=0$ against $\mu_k$. Thus $\beta^m$ is the law of the unique projective section through $m$ independent points with this law. Indeed each condition drops dimension by one almost surely. On each intermediate linear space the continuous potential restricts to the same hyperplane average, ignoring finitely many base points. Induction using ${dd^c}(b\beta^{j-1})$ locally proves the assertion, also for mixed products with different sampling measures.

Take a symmetric Green kernel $G_C$ with ${dd^c}_xG_C(x,y)=\delta_y-\sigma$ for a smooth probability $\sigma$, and put $P_k(x)=\int G_C(x,y){\,\mathrm{d}}\mu_k(y)$. Up to an additive constant,

$$
u_q(x)=k^{-1}\sum_{j=1}^N(G_C(x,Y_j)-P_k(x)). \tag{7.2}
$$

We have $\|P_k\|_\infty=O(\log(2k))$ and $\sup_x\int G_C(x,y)^2{\,\mathrm{d}}\mu_k(y)=O(k)$, with bounded second moment off marked disks. Indeed remove $\max(|x|,|y|)$ from $|x-y|$ near a mark. The remaining logarithm has uniformly bounded angular moments, by comparison with $1+|\log|\theta||$ on $[-\pi,\pi]$. Integrate the radial term $O(1+l(y))$ using (6.2).

Under $\beta^m$ the first $m$ summands including $1/k$ are independent, centered and bounded above by $O(\log(2k)/k)$. Using $e^s\le1+s+C s^2$ for $s\le1$, the expectation of the exponential of their sum is at most $\exp(Cm/k)$ and tends to one off the marks. The other $g$ summands add at most $o(1)$ pointwise from above and change the $\mu_k$-mean by $o(1)$. Thus with the representative (7.2), Jensen gives

$$
0\le{\mathbb E}_{\beta^m}(a-b)/k\le \log\int{\mathbb E}_{\beta^m}e^{u_q}{\,\mathrm{d}}\mu_k -{\mathbb E}_{\beta^m}\int u_q{\,\mathrm{d}}\mu_k=o(1)
$$

by (6.2): on a compact set off the marks the exponential upper bound improves to $\exp(O(m/k^2))$, and on the omitted disks it stays bounded while their $\mu_k$-mass is uniformly small as the radii shrink. All normalized bounds are uniform on compact smooth families. Apply (7.1) and Pinsker's inequality.

To recover the zeros consider any sequence with $\nu_q\to\mu$ in total variation and $Z_q/N\to\tau$ weakly. Off the marks (7.2) converges locally in every finite $L^s$ to $VG_C*(\tau-\mu)$ with a local uniform upper bound, by continuity of the kernel in its pole as an $L^s$-valued function. Integrating $e^{u_q}{\,\mathrm{d}}\mu_k$ on one disk there determines the limiting normalizing constant. The limiting potential is therefore constant a.e., giving $\tau=\mu$ by differentiation. Compactness of the space of probability measures proves the claim.

**Proposition 7.2.** On $B$ one has $T_{k,1}\to\Omega$ in currents.

*Proof.* Locally choose smooth background metrics on $L_k/k$ of vertical curvature $V_k\sigma$ converging smoothly, by the fiber Poisson equation. Here $\sigma$ is a smooth family of probability areas. Let $u_0$ be the background version of $u_q$, $w_k=u_0-u_q$ the change of weight and

$$
b_0=k\int u_0{\,\mathrm{d}}\sigma,\qquad c=\log\int e^{ku_0}{\,\mathrm{d}}\sigma .
$$

Telescoping curvature powers gives

$$
T_{k,1}=k^{-2}\big(c_1(\det E_k,\mathrm{Hilb})-{dd^c}\mathcal E(a,c)\big). \tag{7.3}
$$

Indeed $p_*(dd^c c)^{m+1}=-c_1(\det E_k,\mathrm{Hilb})$: in a normal frame the horizontal block is minus the curvature evaluated on the unit vector representing the line, including the Chern factor. There are $m+1$ choices for this block, and averaging the line projector against Fubini–Study probability gives $\mathrm{Id}/(m+1)$. For the telescoping term use the continuous product rule above. The fiber integral of the difference of weights times the mixed vertical powers is the indicated energy: this holds for smooth local approximations and passes to the limit by uniform convergence and the same cutoff mass estimate on fiber charts, uniform on smaller base charts for fixed $k$.

By (7.1) and the proof of Lemma 7.1, $\mathcal E(a,b)=o(k^2)$. For $\mathcal E(c,b_0)=o(k^2)$ use $b_0\le c\le k\sup u_0$. Under the independent $\sigma$ sampling $\sup u_0-\int u_0{\,\mathrm{d}}\sigma\to0$ in expectation. Indeed truncate the Green kernel from below in the empirical sum. The truncated potentials converge uniformly in probability by the law of large numbers and compactness, and the omitted $\sigma$-mean is uniformly small. The gap is bounded by the uniform upper bound on the kernel after centering.

The remaining term is explicit. Green's identity gives

$$
(b-b_0)/k=\int w_k\,{\,\mathrm{d}}(Z_q/N-\sigma)-\int w_k{\,\mathrm{d}}\mu_k .
$$

The mixed product with $j$ factors of $\beta$ specifies $j$ points of law $\mu_k$ and $m-j$ of law $\sigma$. Averaging over $j$ and bounding the remaining $g$ evaluations by (6.2) gives

$$
\frac{\mathcal E(b,b_0)}{k(m+1)} =-\tfrac12\int w_k({\,\mathrm{d}}\mu_k+{\,\mathrm{d}}\sigma)+O(\log(2k)/k).
$$

Since $(m+1)/k\to V$, the energy term in (7.3) contributes precisely the change of metric in (6.1). All limits here hold in local $L^1$ for the potentials.

**The smooth determinant in (7.3).** We calculate its curvature by taking a trace. Write $e^{-k\varphi}$ for the background metric in a holomorphic frame of $L_k$, $\theta_{0,k}=dd^c\varphi$, and $\sigma=h\,dx\,dy$. Thus $\varphi_{z\bar z}=\pi V_k h$. All estimates below are uniform on smaller family charts. Over a base disk use the lift $X=\partial_s+\xi\partial_z$ horizontal for $\theta_{0,k}$, not necessarily the lift used for (6.3). Set

$$
H_X=(\partial\bar\partial\varphi)(X,\bar X),\qquad
\gamma=X\log h+\partial_z\xi,\qquad D_X q=\nabla_Xq+\gamma q
$$

with $\nabla$ the line's Chern connection. The horizontal lifts and the divergences $\gamma$ have bounded derivatives since $V_k$ stays positive. For a holomorphic section of $E_k$ the Hilbert connection in the $s$ direction is the orthogonal projection of $D_X q$ onto holomorphic fiber sections: differentiate its pairing with a holomorphic section under the integral. At the chosen base point extend a unit vector $q$ holomorphically with this projection zero. A second differentiation gives

$$
\partial_{s\bar s}\|q\|^2=\|D_X q\|^2-k\int H_X |q|^2\,d\sigma
+\langle \nabla_{[\bar X,X]}q+(\bar X\gamma)q,q\rangle .
$$

Indeed $\nabla_{\bar X}q=0$ and the commutator contributes the displayed curvature and vertical bracket. The last pairing is $O(\sqrt k)$ because $\|\nabla'_Cq\|=O(\sqrt k)$. Moreover

$$
\bar\partial_C D_Xq=((\partial_{\bar z}\xi)\nabla_zq+(\partial_{\bar z}\gamma)q)\,d\bar z,
$$

as the mixed curvature with $X$ vanishes. Its norm is $O(\sqrt k)$, so $\|D_Xq\|=O(1)$ by orthogonality and the fiber gap. For clarity, the two fiber estimates follow by integration by parts: for a line of weight $\Phi$,

$$
\|\nabla' u\|^2-\|\bar\partial u\|^2=\int \Phi_{z\bar z}|u|^2\,dx\,dy
$$

with $|u|$ the metric norm and $|dz|^2=h^{-1}$. Apply this first to $q$, then to an $L_k$-valued $(0,1)$-form raised to a section of $L_k\otimes T_C$ (weight $k\varphi-\log h$). In coordinates $f\,d\bar z$ becomes $(f/h)\partial_z$ with derivative coefficient $h^{-1}(\partial_z f-k\varphi_z f)$. Its $\nabla'$ norm is the $\bar\partial^*$ norm of the original form. This bounds $\bar\partial\bar\partial^*$ below by $c k$, hence also $\bar\partial^*\bar\partial$ off its kernel.

For a Hilbert orthonormal basis let $B_k=\sum |q_j|^2$. Then $\|B_k/k-V_k\|_{L^1(d\sigma)}\to0$ uniformly in the base. Indeed, center a frame at any point, removing pure terms through order two so that $\varphi=\pi V_k h(0)|z|^2+O(|z|^3)$ (use fixed smooth local weights on the summands and the smooth Poisson corrections). Integrate on $|z|<k^{-2/5}$: the angular mean inequality and the radial Gaussian integral give $\|q\|^2\ge(1-o(1))|q(0)|^2/(k V_k)$. Taking the squared norm of evaluation gives $B_k\le(1+o(1))kV_k$, while $\int B_k\,d\sigma=r=kV_k+1-g$. Hence $\|B_k/k-V_k\|_1=2\int(B_k/k-V_k)_+d\sigma-(1-g)/k=o(1)$.

Trace the negative Hessian in a normal holomorphic frame and divide by $k^2$. The error is $O(r\sqrt k/k^2)=o(1)$ and the main term, including the Chern factor, is

$$
\frac{\mathrm i}{2\pi}\,ds\wedge d\bar s\int H_X V_k\,d\sigma
=\tfrac12\pi_*\theta_{0,k}^2
$$

up to $o(1)$, by horizontality. This tends to the background term of (6.1), proving Proposition 7.2.

**The single test lift.** Knowledge of the mean alone would allow persistent fluctuations in the horizontal curvature. We exclude downward deviations by using the free zeros to realize the cost in (6.3).

**Proposition 7.3.** On a fixed smooth curve, if $Z_q/N\to\mu$ weakly and $\nu_q\to\mu$ in total variation, then $\liminf G_q(v,v)\ge G(v,v)$.

*Proof.* Fix a smooth trial function $f$ supported off the marks, and set

$$
u=(\bar\partial f-A_b)/(c_0\rho).
$$

This is a vector field. Try $u_j=u(Y_j)$ in (6.7). Its right hand side tends to $\bar\partial f$ since $\pi N/k\to c_0$ and $a_q\to a_\rho$ locally off the marks in $L^s$, $1<s<2$. The latter follows by differentiating (7.2), using continuity of the Cauchy kernel in its pole in these spaces. To impose the $g$ solvability conditions exactly, choose $g$ smooth vector fields supported off the marks whose $\mu$-pairings with holomorphic one-forms form an invertible matrix. Such fields exist by duality on any open disk. The empirical matrices converge to this matrix, so adding a linear combination with coefficients $o(1)$ gives an admissible field $u_k$.

The divergence $J_q(u_k)=\partial_z u_k+a_q u_k$ has exactly the required point sources in its $\bar\partial$. Thus $F_k=J_q(u_k)+R_k$ is feasible if

$$
\bar\partial R_k=\partial_z b+a_q b- \partial_{\bar z}\partial_z u_k-a_q\partial_{\bar z}u_k . \tag{7.4}
$$

The right side converges in $L^s$ to $\bar\partial(f-\partial_z u-a_\rho u)$ because $\partial_{\bar z}a_\rho=c_0\rho$. Choose the constants so that $R_k$ converges to $f-\partial_z u-a_\rho u$ in $W^{1,s}$, hence in every fixed finite $L^p$ by choosing $s$ close to two. The remainders converge uniformly on smaller marked disks by holomorphicity.

The poles have a finite cost even in the limit. Off the marks, distributionally,

$$
\rho_q a_q=\partial_z\rho_q,\qquad \rho_q|a_q|^2=\partial_{z\bar z}\rho_q \ \rightharpoonup\ \rho|a_\rho|^2+c_0\rho^2 .
$$

At each simple zero the boundary flux is $O_q(r^{2/k})$. The last convergence is of positive measures. By (7.2) and the normalization on a fixed disk, $\rho_q$ is locally bounded above off the marks. Thus the first expression converges weakly in local $L^2$. Expanding the square and pairing with the strongly convergent remainders yields

$$
\lim_k\int |F_k|^2{\,\mathrm{d}}\nu_q =\int |f|^2{\,\mathrm{d}}\mu+c_0\int|u|^2\rho^2{\mathrm{d}x\,\mathrm{d}y} =\int |f|^2{\,\mathrm{d}}\mu+c_0^{-1}\int|\bar\partial f-A_b|^2{\mathrm{d}x\,\mathrm{d}y} .
$$

Now approximate the logarithmic variation in Lemma 6.1 by such trials and use (6.6).

**Lemma 7.4.** On each relatively compact smooth family chart, for each fixed $p<\infty$ and sufficiently large $k$, $\sup_C{\mathbb E}_k\|G_q\|^p\le C_p$.

The only potentially unbounded step in constructing a lift is inverting a $g$-dimensional evaluation matrix. A small eigenvalue forces a positive fraction of the zeros near the marks or the zero set of a single holomorphic one-form. Appendix A estimates that probability on the prescribed Abel fiber.

**Corollary 7.5.** On compact subsets of $B$, $T_{k,d}\to\Omega^d/d!$ in every finite $L^p$.

*Proof.* Degree zero follows from the fiber mass, so suppose $D>0$. For a smooth local vector field $v$ put $Y=G_q(v,v)-G(v,v)$. By Lemma 7.1 and Proposition 7.3, $\Pr(Y<-\epsilon)\to0$ at each base point. Lemma 7.4 gives ${\mathbb E}_k Y_-\to0$ also after integration against any compactly supported smooth nonnegative density. But ${\mathbb E}_k Y$ tends to zero against that density by Proposition 7.2 and (6.5) with $d=1$. Thus ${\mathbb E}_k|Y|$ does too. Polarization and interpolation give joint $L^p$ convergence of the matrices for base area times the fiber law. The same holds for their fixed exterior powers. Take conditional expectations in (6.5) and use $\binom{m+d}{d}(2\pi k)^{-d}\to(V/(2\pi))^d/d!$.

**Appendix A. Moments on a prescribed Abel fiber.** Proof of Lemma 7.4.

Fix smooth background metrics, a normalized area $\sigma$ and a nonnegative smooth function $\chi$ equal to squared coordinate distance near each mark and strictly positive elsewhere. If $g>0$ set

$$
\lambda_Y=\min_{\|\eta\|_{L^2}=1} \frac1N\sum_j\chi(Y_j)|\eta(Y_j)|^2
$$

over holomorphic one-forms. It is positive at distinct unmarked $Y_j$, since $N>2g-2$. For $g=0$ put $\lambda_Y=1$ and omit the matrix arguments.

For uniform estimates use smooth background weights on $L_k/k$, chosen as fixed smooth weights on the summands with their varying coefficients. Normalize the log squared norm divided by $k$ to have smooth mean zero. Its Green representation has $N$ point terms with coefficient $1/k$ and a uniformly bounded smooth term. Thus it is bounded above. The area is bounded below by Jensen on a fixed disk off the marks, where the same representation bounds the integral of the log norm from below. Hence $\rho_q$ has a uniform upper bound off the marked disks, and in each such disk $\rho_q(z)\le C|z|^{-2+2/k}$.

**A bound by a fixed-size Gram matrix.** We claim $\|G_q\|\le C(1+\lambda_Y^{-2})$. Choose bounded smooth representatives $b$ of coordinate tangent vectors supported off the markings. The differentiated Green representation bounds $a_q$ in local $L^s$, $1<s<2$, including the prescribed logarithmic derivatives. Thus the obstruction pairings in (6.7) before adding the point masses are bounded. For an orthonormal basis $\eta_a$ of holomorphic one-forms take vector fields $\chi\eta_a^\sharp$, using the conjugate metric dual. Their empirical matrix is the Gram matrix above times $\pi N/k$. We can take $u_j=u(Y_j)$ for a linear combination $u$ with coefficients $O(\lambda_Y^{-1})$.

Write $F=J_q(u)+R$ as in (7.4). The vanishing of $u$ kills the logarithmic derivative point masses at the marks. The mean-zero remainder has $W^{1,s}$ norm at most $C_s(1+\lambda_Y^{-1})$. On a smaller marked disk write $R=R_0+zR_1$ with $R_0$ bounded and $R_1\in L^2$, with this same factor. Indeed $\partial_{\bar z}u$ is $z$ times a smooth function. Thus $\bar\partial R$ is a smooth term plus $z$ times an $L^s$ term. Apply the local Cauchy transform to each coefficient, and use an interior estimate on the holomorphic remainder. Since $|z|^2\rho_q$ is bounded and $\nu_q$ has mass one, this gives $\int|R|^2{\,\mathrm{d}}\nu_q\le C(1+\lambda_Y^{-2})$. In each chart with smooth cutoff $\zeta$,

$$
\int\zeta|u|^2|a_q|^2\rho_q\,dx\,dy =\int \rho_q\,\partial_{z\bar z}(\zeta |u|^2)\,dx\,dy .
$$

At a mark the boundary terms vanish for each $k$ since $u=O(|z|^2)$ and $m_i\ge1$. The integral is $O(\lambda_Y^{-2})$. Equation (6.6) now proves the claim.

**Density on ordered zeros.** Suppose $g>0$. Let $S$ be the fiber of the Abel sum on $C^N$ specified by $L_k$, on the locus of distinct points away from the marks. The map is submersive here as $N>2g-2$. The fiber of dimension $m$ maps with degree $N!$ to the ordinary projective stratum. The vertical curvature on $S$ is the restriction of a positive semidefinite ambient Hermitian matrix. Indeed $\dot q/q$ has principal parts $-\dot Y_j/(z-Y_j)$ and is determined modulo constants. Apply a Green right inverse of $\bar\partial$ after harmonic projection to each point source. Its kernel is bounded by $C/\operatorname{dist}(z,y)$ by the local Cauchy formula. The obstructions cancel on $TS$ by the Abel constraint. Use the variance of the same linear combination divided by $k$ on the ambient tangent space, as in (6.4). Its diagonal entries $D_j$ satisfy

$$
D_j\le C k^{-1}\int\operatorname{dist}(z,Y_j)^{-2}{\,\mathrm{d}}\nu_q(z).
$$

Take disjoint marked disks of radius $R$. In one disk write $l(z)=\log(R/|z|)$, set it to zero outside, and put

$$
B_j(L)=\frac c k\sum_{i\ne j}\min(L,l(Y_i)),\qquad 0<c\le1,\quad c N/k\le1 .
$$

Take $c$ fixed. For $y=Y_j$ the Green representation, extracting the $j$th zero and using $|z-Y_i|\le2\max(|z|,|Y_i|)$ in the disk, gives

$$
\rho_q(z)\le C\,\operatorname{dist}(z,y)^{2/k} |z|^{-2+2/k}\exp[-B_j(l(z))].
$$

It follows that for $y$ in this disk

$$
D_j\le C|y|^{-2}\exp[-2l(y)/k-B_j(l(y))] . \tag{A.1}
$$

Indeed on $|y|/2\le|z|\le 2|y|$ the remaining singular integral is $O(k)$, and on the inner disk use monotonicity of $B_j$ and integrate the radial power. On the outer part use the Lipschitz bound $1+2/k\le3/2$ on $B_j(L)+2L/k$ and integrate $(|z|/|y|)^{3/2}|z|^{-4}$ against plane area. For $y$ near the rim or outside the marked disks the bound $D_j\le C$ follows locally from the extracted zero factor and elsewhere from total mass one.

**Coordinate projections.** Let $p_I:S\to C^m$ keep the coordinates in $I$, $|I|=m$. In smooth unit frames the diagonal entries of the $m$th exterior matrix are bounded by $\prod_{j\in I}D_j$ by Hadamard. Bound each off-diagonal entry by the geometric mean of the corresponding diagonal bounds and apply Cauchy–Schwarz to the Plücker coordinates of the tangent plane. Their squared moduli are the projection volume ratios. Thus

$$
\frac{\alpha_k^m}{N!}\le \frac{m!}{N!}\binom Nm C^N\sum_{|I|=m} \Big(\prod_{j\in I}D_j\Big)p_I^*\sigma^{\otimes m}.
$$

In (A.1) discard all terms of $B_j$ indexed outside $I$. The resulting bounds depend only on retained coordinates. Each projection has at most $g!$ sheets over a general point since the remaining degree $g$ bundle has one effective divisor. Indeed the Abel map of $C^m$ is surjective for $m\ge g$, so the inverse image of the special locus is a proper analytic set. Critical points contribute zero to the pulled-back volume. We can therefore integrate the bounds over independent coordinates on $C^m$ at a cost of at most $C_1^N$, including the sum over $I$.

**Integrating the radial factors.** For $M$ retained coordinates in a disk order the logarithmic radii as $l_1\ge\cdots\ge l_M$. Then $\sum_{i\ne j}\min(l_i,l_j)=2\sum_j(j-1)l_j$. Including the factors $2l_j/k$ in (A.1), the joint bound after angular integration is $C^M\exp(-c'\sum_j j l_j/k)\prod_j{\,\mathrm{d}} l_j$ for a fixed $c'>0$. Use half the exponent for integration. Changing to $l_i-l_{i+1}$, $l_{M+1}=0$, and counting orders gives

$$
M!\prod_{i=1}^M\frac{4k}{c'i(i+1)} =\frac{(4k/c')^M}{(M+1)!}\le e^{4k/c'} .
$$

Since $N/k\to V>0$ this is absorbed in $C_2^N$. If at least $\gamma N$ points in a disk have $l_j>L$, the other half gives an additional factor $\exp(-c_\gamma NL)$.

**Small eigenvalues.** For each unit holomorphic one-form $\eta$, $\sigma\{|\eta|^2<4\sqrt u\}\le Cu^\delta$ for some uniform $\delta>0$. In a local holomorphic frame the coefficient is nonzero as a function on each fiber. Weierstrass preparation at any zero reduces integrability of a small negative power to that of the same power of a monic polynomial of degree $l$. Use Hölder on its linear factors with the power smaller than $2/l$ and take a finite cover, including the compact unit sphere of coefficients in the parameters. One may first use holomorphic frames for the Hodge bundle and bound the changes of basis on compact sets.

If $\lambda_Y<u$, at least half the points have $\chi|\eta|^2<2u$ for some unit form. A net of radius $c''\sqrt u$ and size $O(u^{-g})$ gives a form with $\chi|\eta|^2<4u$ on those points. For $k$ sufficiently large, $N\ge6g$; discarding at most $g$ points leaves at least $N/3$ such points. Fix $0<\beta<\min(1/2,\delta/2)$. If half of these have $\chi<u^\beta$, some disk contains a fixed proportion with $l_j>(\beta/2)\log(1/u)-O(1)$. Otherwise a fixed proportion have $|\eta|^2<4\sqrt u$ and $\chi\ge u^\beta$. Drop their interactions with all other points. Their individual weighted integrals are at most $C u^{\delta-\beta}$ by the smooth sublevel estimate and (A.1). Integrate the others as before. Absorbing all subset counts yields

$$
\Pr(\lambda_Y<u)\le C_3^N u^{c_1 N-g},\qquad 0<u<1
$$

for a fixed $c_1>0$. Integrate below a fixed $u_0$ with $C_3u_0^{c_1/2}<1$, and use the bound one above it. For $s=2p$ and $c_1N>g+s$, layer integration gives $\mathbb E_k\lambda_Y^{-s}\le u_0^{-s}+s C_3^N u_0^{c_1 N-g-s}/(c_1 N-g-s)$, uniformly bounded for sufficiently large $N$. In particular the argument does not treat all $N$ zeros as independent: independence is used for the hyperplane law in (7.1), and here product volume occurs only **after** projecting away $g$ coordinates.

**References**

- [Comparison] [Mondello, Poisson structures on the Teichmüller space of hyperbolic surfaces with conical points](https://arxiv.org/abs/0812.1602v2) — §2, Theorem 2.4, pp. 3–4 (McOwen–Troyanov): the uniformization statement including cusps. The construction above uses bounded regular parts at positive cones, not smoothness of a factored density at the puncture.
- [Method] [Schumacher and Trapani, Weil–Petersson geometry for families of hyperbolic conical Riemann surfaces](https://arxiv.org/abs/0809.0058v3) — Theorem 2.3, p. 5: the Sobolev regularity argument for small cone angles. The positive-angle continuation and the cusp estimate are given here.
