# 推导记录 · R_ln2_bridge（推导过程为主体；Lean 仅可选脚注）

## 0. 命题

在「均匀二点」共同模型下：量子约化熵 = 经典边缘读数熵 = ln 2（自然对数，单位 nat）。

## 1. 前提（假设模型 H）

- H1 熵泛函（Shannon/Gibbs/量子 von Neumann 在二点对角情形同一式）：H(p,q) = −(p ln p + q ln q)，p+q=1。
- H2 外部输入：Bell 纯态约化 ρ_A 的本征值 (1/2, 1/2)（N&C §2.4.3 偏迹；这是外部标准，不是本推导证的）。
- H3 经典侧：完全关联对 P(t,t)=P(f,f)=1/2，其余 0；边缘 P(t)=P(f)=1/2。

## 2. 推导步骤

| 步 | 做什么 | 依据 | 中间式 |
|---|---|---|---|
| D1 | 量子侧代入 | H2 | S(ρ_A) = H(1/2,1/2) |
| D2 | 计算二点均匀熵 | H1，ln(1/2)=−ln2 | H(1/2,1/2) = −[½(−ln2)+½(−ln2)] = ln 2 |
| D3 | 经典侧边缘 | H3 | P(t)=P(f)=1/2 |
| D4 | 经典边缘熵 | H1 | H_edge = H(1/2,1/2) = ln 2 |
| D5 | 两式相等 | D2,D4 | S(ρ_A) = H_edge = ln 2 |

**结论**：共同模型下两边同为 ln 2。

## 3. Lean 形式化推导参考（四段式：命题 / 假设 / 规则 / 结论）
- **命题**：`H2 p₁ p₂ = marginal_entropy ∧ H2 p₁ p₂ = Real.log 2`（BridgeLn2.lean:71 bridge_reduced_reading，给定 p₁=p₂=1/2）。
- **假设**：p₁=1/2、p₂=1/2（h₁,h₂）；`H2` 定义、`marginal_entropy` 定义、`H2_half_ln2`；**ρ_A 本征值 1/2 是外部输入**（H2）。
- **规则**：`subst h₁; subst h₂` → `H2_half_ln2.trans marginal_entropy_ln2.symm` 与 `H2_half_ln2`。
- **结论**：D2/D4 的代数成立；外部输入不由 Lean 证。
- 同一个 Lean 文件里还有一条**边界反例**：`loss_not_reading_entropy : classical_info_loss ≠ marginal_entropy`，即把「损失」定义为经典信息损失时 loss=0 ≠ ln2。**这条边界本身就是推导记录里该写清的：哪儿成立、哪儿不成立。**

## 4. 边界
- 只成立在「均匀二点」模型。普遍的「投影损失=纠缠熵=面积」是另一回事，已有反例（经典信息损失 0 ≠ ln2），已 falsified。
- 自然对数 ⇒ 单位 nat；换 log₂ 则是 1 bit。

## 5. 证伪条件
- 同一模型下找出 H(1/2,1/2) ≠ ln2（不可能，纯代数）；
- 或指出 ρ_A 本征值≠(1/2,1/2)（推翻 H2 这个外部输入）。

