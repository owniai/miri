# Proof `R-5B1ZH0O8`

<!-- navigation -->
[Statement](../README.md) `R-5B1ZH0O8` · [Q-J0XQOUY6](../../../public-questions/dense-centres-of-green-potentials.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-B1F7SVFI](../../marked-cremona-steps/proofs/main.md) — Ensure all formal iterates of the initial line are realized on the same target.
<!-- /inputs -->

**Argument** Use the pairing and increments of the Cremona realization lemma, writing multiplicities after a vertical bar. Put $R=(1\mid1^4,0^5)$, $S=(41\mid11^4,24^5)$. Their squares are $-2$ and $[R,S]=38$. A string of four digits denotes the indices of a standard step. The chronological list

$$
U=(5678,9123,9456,9781,9234,9567,8123,8945,6123)
$$

reduces $S$ to $R_{6789}$, with successive degrees $27,24,20,15,10,6,4,2,1$. Thus $M=s_Rs_S$ is performed by $U,6789,U^{-1},1234$, where $s_D(x)=x+[x,D]D$ and $U^{-1}$ reverses the list.

Let $G(c)$ be the vector of twenty successive increment parameters starting from a formal curve $c$. Each component is linear because a step adds $\gamma R_I^\vee$ with $\gamma=R_I\cdot c$. For the line $L$ through the first two marks, direct substitution gives the following rows, split after ten steps.

$$
\begin{array}{c|rrrrrrrrrr}
 L&1&1&2&2&3&2&7&7&12&19\\
 S^\vee&-14&-3&-4&-5&-5&-4&-2&-2&-1&-2\\
 R^\vee&2&3&4&5&5&4&14&14&25&38\\ \hline
 L&7&31&31&74&92&93&74&56&265&721\\
 S^\vee&-1&-2&-2&-4&-5&-5&-4&-3&-14&-38\\
 R^\vee&13&62&62&148&185&185&148&111&530&1442
\end{array}
$$

Write $a=R\cdot c$, $b=S\cdot c$. A full block sends $c$ to $c'=c+bS^\vee+(a+38b)R^\vee$, hence $(a,b)$ to $(-a-38b,38a+1443b)$. The initial pair $(-1,19)$ satisfies $-b\le a<0$ and $b>0$, preserved by this map. Thus $G(c')-G(c)\ge(-38+37\cdot2)b$ componentwise. Every step is positive, so the realization lemma supplies actual curves $C_n$ after $n$ blocks on the same target.

Let $t=19+6\sqrt{10}$, so $t+t^{-1}=38$. The classes $v=tR+S$, $v'=t^{-1}R+S$ have eigenvalues $t^2,t^{-2}$ and the orthogonal complement is fixed. For the hyperplane pullback $H$ we have $t^{-2n}M^n H\to([H,v']/[v,v'])v$ with positive coefficient. Thus $v$ lies in the closed movable cone. By pairing invariance $v\cdot C_n=t^{-2n}(19-t)<0$. The degrees strictly increase and the density test in the realization lemma applies.

The quadric class $Q=2H-\sum E_i$ is effective since nine point conditions leave a nonzero quadric. It annihilates all $C_n$ since total multiplicity remains twice the degree. With $F=2\sum_{i\le4}E_i+\sum_{i>4}E_i$ one has

$$
v+(t-37)Q=(3t-33)H-(t-13)F.
$$

This class is pseudoeffective and has dense diminished base locus, since negative intersection persists after small ample perturbation for each fixed curve. It cannot be big: otherwise we could write it as the sum of an ample class and the class of an effective real divisor. Every curve on which the class is negative would then lie in the support of that divisor, contradicting density. As $H$ is big, interpolation shows $(t-13)/(3t-33)$ is exactly the pseudoeffective threshold for $H-\lambda F$. Corollary 58 identifies the centre downstairs as the image of the diminished locus at this threshold together with the original centres, using the reciprocal coefficients of $F$ as weights. The image is dense.

**Notes** The rationality assertion concerns the weights, not the threshold. This is a finite set, with no conclusion for a singleton.

**References**

- [Question] [Boucksom–Jonsson, Question 69](https://doi.org/10.5802/crmath.579) — in the published numbering.
- [Boucksom–Jonsson, Corollary 58 and Proposition 68](https://doi.org/10.5802/crmath.579) — identify the centre.
- [Comparison] [Jihao Liu, liuxiv 2612.0040v1, Theorem 1.7, Construction-Proposition 3.1 and Construction 6.5, pp. 3, 6–7, 25](https://jihaoliu.org/abs/2612.0040/) — The dense-centre example there uses twelve points on an elliptic quartic, with valuation multipliers $1,1/2,1/3$ in blocks of four. Here the Cremona steps use overlapping quadruples among nine very general points.
