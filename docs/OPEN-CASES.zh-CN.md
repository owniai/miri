# 未解情形

[首页](../README.zh-CN.md) · [成果目录](../RESULTS.zh-CN.md) · [阅读指南](READING-GUIDE.zh-CN.md) · [English](OPEN-CASES.md)

## 公开问题

- [**Closed cells · Liu–Xu, Conjecture 1.8(2′)**](../math/public-questions/closed-cells-of-kollar-valuations.md) `Q-C70KXLDA` · 条件性解答

  **原题** 若对数解消的对偶复形中一个闭胞腔完全由 Kollár 赋值组成，能否将它剖分成有限个单形，使每个单形都能在某个 Kollár 模型上实现？

  **解答与范围** 设 klt 奇点芽的边界有效且系数为有理数，并给定一个具有孤立对数典范中心的有理补。当环境维数不超过三、胞腔为线段、满足不变域判据，或伴随三元组上有适当的独立对称性时，强细分断言成立。一般情形等价于在维数严格递减的各级链接上逐点验证有限生成性。对于维数 $n$，如果 [R-P3TZHY58](../math/results/maximal-tropical-valuations/README.md) 所述带分数边界的三元组在 $n-1$ 维时，每个极大热带赋值的初始代数都有限生成，就能推出完整结论。这里尚未在一般情形下证明这一假设。

  - [Subdivision by adjunction and invariant-field rank](../math/results/subdivision-by-adjunction/proofs/main.md) `R-GPQ7OA2Q` — 链接上的有理点自动满足有限生成性，无理方向的一般情形仍待证明。对于二维胞腔，只需考察第一级链接。

- [**Tropical valuations · Liu, Conjecture 6.3**](../math/public-questions/tropical-valuations.md) `Q-42QKLEPV` · 部分解答

  **原题** 若热带赋值在仿射坐标环上的逐点序下是极大的，它的伴随分次代数是否一定有限生成？

  **解答与范围** 猜想对曲面以及具有复杂度不超过二的有效环面作用的簇成立。对 $n$ 维簇，若边界 $D$ 约化且单位群秩至少为 $n-1$，猜想也成立。在对数典范单项式坐标图中的闭有界有理多面体族上，若每个有理成员都是极大的，则每个伴随分次代数有限生成的成员也都是极大的。

  - [Maximal tropical valuations and torus quotients](../math/results/maximal-tropical-valuations/proofs/main.md) `R-P3TZHY58` — 这里仍未解决的是这样的极大无理射线：存在初始导数非负的方向，但在该方向上保持不变的初形过少，且缺少一致比较。对每个函数分别在起始区间上仿射，并不能推出在同一区间上的支配关系。

- [**Gushel–Mukai Fano varieties · Xu–Zhuang, Problem 11**](../math/public-questions/gushel-mukai-fano-varieties.md) `Q-3H5Q4TPV` · 部分解答

  **原题** 所有光滑 Gushel–Mukai Fano 簇都 K 稳定吗？

  **解答与范围** 这里的论证给出普通型四维簇的局部阈值界。若四维簇不含平面，则当指定的二次曲面光滑，或为满足两个附加条件的秩三锥面时，可证其 K 稳定。以这些四维簇为分支的特殊型五维簇也 K 稳定。另一充分条件是分支的反典范稳定性阈值 $\delta$ 在特殊型五维簇情形至少为 $15/14$，在六维簇情形大于一。

  - [Ordinary Gushel–Mukai fourfolds](../math/results/ordinary-gushel-mukai-fourfolds/proofs/main.md) `R-B1MF01HU` — 整体判据排除了含平面的情形和两种例外的锥构型。
  - [Branch criteria for special Gushel–Mukai fivefolds and sixfolds](../math/results/special-gushel-mukai-varieties/proofs/main.md) `R-N1THKI5I` — 这些判据给出分支所需满足的充分条件。这里的证明没有对所有光滑双覆建立所需的分支阈值界。

- [**Reductivity at a single level · ABS, Remark 2.4**](../math/public-questions/single-level-reductivity.md) `Q-UH3LBRK6` · 条件性解答

  **原题** 若对数 Fano 流形在某一层 Gibbs 多稳定，其自同构群的单位连通分支是否一定是约化群？

  **解答与范围** 满足关于核、稳定子、复杂度、开轨道或整除性的判据时，可以由单层条件推出约化性。若有反例，线性系的维数必较小，且射影作用的连通核的导群必含未通过核判据的单因子。若 Fano 型光滑射影簇上的每个丰沛线丛都有非零截面，则可得到完整结论：若有反例，取 $h=1$ 即可在辅助的 Fano 型簇上得到没有非零截面的丰沛线丛。这里尚未证明这一非消失假设。

  - [Single-level reductivity and balanced configurations](../math/results/single-level-reductivity/proofs/main.md) `R-PRSX95MW` — 尚未排除的情形须同时满足：线性系维数较小，连通核的导群含未通过核判据的单因子，且辅助的 Fano 型簇上有一个丰沛线丛，其指定幂没有非零截面。

- [**Strict concavity · Berman, after Corollary 1.5**](../math/public-questions/strict-entropy-concavity.md) `Q-CNQWSUGO` · 部分解答

  **原题** 在给定的背景约定下，每个自同构群离散的 Kähler–Einstein Fano 簇的熵都不严格凹吗？

  **解答与范围** 光滑 Fano 簇是 K-多稳定的，当且仅当存在某个符合条件的光滑正相容背景，使比熵不严格凹。在自同构群有限的 Kähler–Einstein 情形，可找到任意接近 Kähler–Einstein 度量的背景，使通常的凹性也不成立。对于预先给定的背景，最优解判据和乘积检验给出了部分解答。

  - [Entropy concavity, K-polystability and the choice of background](../math/results/entropy-concavity-and-backgrounds/proofs/main.md) `R-ZXWOD1SB` — 某个合适背景的存在性并不能解决预先给定背景下的逆命题。

## 理论

- [**Valuations and filtrations**](../math/theory/valuations-and-filtrations.md) `T-25G0W81X`
  - [Rees derivations, simultaneous comparison and accumulation of valuation walls](../math/results/rees-derivations-and-valuation-walls/proofs/main.md) `R-SSR0OK7W` — 分支估计允许次线性损失。若 liuxiv 2612.0048v1 的所引陈述成立，则仅有 $n-2$ 个代数独立的静止初形一般不足以保证同时比较（$n\ge3$）。附注据此推出：在同一归一化 lc 单项式图内，沿直线段从满有理秩赋值出发，即使初斜率均非负，同时比较仍可在每个正时刻失效。Rees 判据要求有一组有限的可用分母。

- [**Determinant energies and probability limits**](../math/theory/determinant-energies-and-probability-limits.md) `T-UN2F9END`
  - [Critical windows, escape and scalar pressure tests](../math/results/critical-pressure-windows/proofs/main.md) `R-NAVOD6CC` — 归一化大偏差原理的可数压力判据不要求对称性。当每个逸散点都使松弛代价达到最小时，只需一个压力值就能检验未归一化公式。仅有有限性并不足以控制高熵集中带来的贡献。
  - [Critical determinant laws on curves, klt pairs with symmetry and toric varieties](../math/results/critical-determinant-laws/proofs/main.md) `R-85JOMVK3` — 临界行列式分布的轨道判据要求模约化群的强制性。它适用于具有不变边界和丰沛有理极化的环面型 klt 对，但在两条正亏格曲线的乘积上，强制性可能失效。这时熵可能逸散，且无法用自同构对集中的部分重新定标。
