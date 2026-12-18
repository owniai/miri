# 编号与依赖

[首页](../README.zh-CN.md) · [成果目录](../RESULTS.zh-CN.md) · [阅读指南](READING-GUIDE.zh-CN.md) · [English](IDENTIFIERS-AND-DEPENDENCIES.md)

编号标明所引用的成果、分项或证明。依赖关系说明一份证明使用了哪些前提。

## 编号指向什么

| 对象 | 含义 | 示例 |
|---|---|---|
| 专题 | 理论（`T`）、公开问题（`Q`）、构造与反例（`C`）或应用（`A`） | [Q-P25SDCQ0](../math/public-questions/gibbs-thresholds.md) |
| 独立成果 | 有自身假设和结论的命题 | [R-9K5IEK0W](../math/results/global-gibbs-limit/README.md) |
| 分项 | 联合命题中可单独引用的断言 | [R-9K5IEK0W.a](../math/results/global-gibbs-limit/README.md#part-a) |
| 内部命题 | 登记在某项成果之下、陈述自足的命题 | `R-7K3MX9P2.0A`（示例） |
| 内部命题的分项 | 联合陈述的内部命题中的一项断言 | `R-7K3MX9P2.0A.a`（示例） |
| 备选证明 | 同一命题的另一份具名证明 | `R-7K3MX9P2.0A:geometric`（示例） |

- **推论**：由一般定理特化得到，具有独立的陈述和证明。
- **分项**：共享同一设定，可以单独引用。
- **内部命题**：具有独立的假设、结论和证明，可以直接引用。
- **共用的辅助引理**：保留独立的成果编号，可在证明路线中查阅，不在成果目录中单列。
- **备选证明**：在相同假设下证明同一命题，可以使用不同的前提和方法。

## 如何读懂编号

以 `R-7K3MX9P2.0A.a:geometric` 为例：

- `R-7K3MX9P2`：独立成果
- `.0A`：内部命题
- `.a`：分项
- `:geometric`：备选证明

后三部分均可省略。

| 组成部分 | 规则 |
|---|---|
| 专题、独立成果或共用的辅助引理 | 类型前缀、连字符和八位大写字母或数字 |
| 内部命题 | 点号后接两位大写字母或数字 |
| 分项 | 点号后接小写字母 |
| 备选证明 | 冒号后接证明名称 |

编号区分大小写，开头的零不可省略。例如，`.AB` 表示内部命题，`.ab` 表示分项。修改题名或文件路径不会改变编号。

引用证明时，省略证明名称即指主证明。

- `R-7K3MX9P2.a`：分项 (a) 的主证明。
- `R-7K3MX9P2.a:geometric`：分项 (a) 的几何证明。

## 依赖关系的含义

每份证明列出直接使用的前提及其用途。每项依赖都指向某个命题或分项的一份具体证明。沿这些依赖关系，可以追溯完整的证明路线。

例如，[R-9K5IEK0W.a](../math/results/global-gibbs-limit/proofs/main.md#part-a) 只依赖比较定理的正向估计 [R-IU8G4KXR.a](../math/results/finite-level-threshold-comparison/proofs/main.md#part-a)，因此其[证明路线](../math/results/global-gibbs-limit/PROOF-ORDER.md#r-9k5iek0w-a)不包含反向估计。

## 如何准确引用

引用时使用永久编号。如需指明具体版本，请同时附上相应 Git 提交的永久链接。
