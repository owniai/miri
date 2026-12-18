# 阅读指南

[首页](../README.zh-CN.md) · [成果目录](../RESULTS.zh-CN.md) · [编号与依赖](IDENTIFIERS-AND-DEPENDENCIES.zh-CN.md) · [参考文献](REFERENCES.zh-CN.md) · [未解情形](OPEN-CASES.zh-CN.md) · [English](READING-GUIDE.md)

从题页了解原题，从成果页查阅命题陈述（**Claim**）及其证明。

- **Inputs**：证明直接使用的前提。
- **Scope**：结论的适用范围。
- **Notes**：补充的技术说明。
- **Proof route**：从各项前提到目标结论的完整证明路线。

请勿引用或依赖标有 **Do not cite** 的证明。

证明路线中，前提先于使用它的步骤出现，共用的前提只列一次。分项和备选证明各有独立的路线。

各类成果按 MSC 2020 主分类分组，组内专题按英文题名字母顺序排列。专题内优先列出其他成果所依赖的结果。完整的证明路线还包括来自其他专题的前提。

在成果目录中，用浏览器的页内查找功能搜索 MSC 分类号。例如，搜索 `32Q26` 也能找到以 Fano 簇（`14J45`）为主分类、以 `32Q26` 为次分类的稳定性问题。

在[参考文献索引](REFERENCES.zh-CN.md)中搜索作者、arXiv 编号或 DOI，点击相应的成果题名，即可查看文献在证明中的引用位置和用途。

## 如何阅读和引用分项

以[整体 Gibbs 阈值](../math/public-questions/gibbs-thresholds.md)为例，同一项成果包含多个可以独立引用的结论。

- 若只需固定层的不等式 $\gamma_k \leq \delta_k$，可引用[分项 (a)](../math/results/global-gibbs-limit/proofs/main.md#part-a)。
- 若需通过整体 Gibbs 阈值刻画 K 稳定性和 K 半稳定性，可引用[分项 (d)](../math/results/global-gibbs-limit/README.md#part-d)。前者对应 $\gamma > 1$，后者对应 $\gamma \geq 1$。

两个分项的证明路线不同。[分项 (a)](../math/results/global-gibbs-limit/PROOF-ORDER.md#r-9k5iek0w-a) 只需比较定理的一个方向，[分项 (d)](../math/results/global-gibbs-limit/PROOF-ORDER.md#r-9k5iek0w-d) 还需反向估计、极限恒等式和赋值判据。

## 如何核对假设与依赖关系

[Gushel–Mukai 问题](../math/public-questions/gushel-mukai-fano-varieties.md)问的是所有光滑 Gushel–Mukai Fano 簇是否都 K 稳定。

- 对于特殊型五维簇，一个[充分条件](../math/results/special-gushel-mukai-varieties/README.md)是其分支四维簇满足 $\delta \geq 15/14$。
- 再核对[普通型四维簇的判据](../math/results/ordinary-gushel-mukai-fourfolds/README.md)。若分支不含平面，且指定的二次曲面是秩三的锥面，还须满足两个条件才能用该判据得到这一界。若分支不含平面且指定的二次曲面光滑，判据给出一致 K 稳定性；[五维簇的证明](../math/results/special-gushel-mukai-varieties/proofs/main.md)单独处理这种情形，不要求上述数值界。

引用前，先核对结论本身的假设，再沿证明路线检查所依赖的各项结果。

另见[尚未解决的情形](OPEN-CASES.zh-CN.md#公开问题)。
