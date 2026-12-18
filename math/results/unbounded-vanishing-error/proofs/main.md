# Proof `R-R32G2MA0`

<!-- navigation -->
[Statement](../README.md) `R-R32G2MA0` · [Q-8IVCHK5M](../../../public-questions/asymptotic-vanishing-error.md) · [Proof route](../PROOF-ORDER.md)
<!-- /navigation -->

<!-- inputs -->
**Inputs**

- [R-GIQX6AIM](../../elliptic-bundle-vanishing/proofs/main.md) — Use the two orders along the first coordinate divisor with the same fixed ample twist.
<!-- /inputs -->

**Argument** Use the projective bundle over the elliptic square, fixing an integer $b\ge3$. Choi–Park define $\operatorname{ord}_G\|D\|$ for pseudoeffective $D$ by ample perturbation, i.e. as $\sigma_G(D)$. For large integers $t$ the two orders in the input give

$$
t\sigma_G(D)-\operatorname{ord}_G\|tD+P\|=t-(t+1-\sqrt{b(t+1+b)})=\sqrt{b(t+1+b)}-1.
$$

This tends to infinity, so no bound holds on the positive real axis.

**References**

- [Question] [Choi–Park, §2.1, pp. 5–6, and Question 3.9, p. 15](https://arxiv.org/abs/2111.00934v1) — the fixed ample integral twist, prime divisor and range of positive real parameters.
