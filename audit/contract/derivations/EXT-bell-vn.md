# 推导记录 · EXT-bell-vn

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

Bell/von Neumann ↔ 最小二分=1bit、投影磨损

形式语句：ρ_A=I/2 内证（bellRhoA 偏迹计算）∧ 约化熵=ln2

## 假设 H（模型 / 范围）

- 密度矩阵Trρ=1
- 偏迹
- 量子公设

scope.regime: toy

domain: 2×2 对角 toy：偏迹计算 ρ_A=I/2、约化熵=ln2（纯态 S(AB)=0 为外部输入）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### bell_verified（bridge_20261218/MetaModel.lean:551）
- P 命题：(bellRhoA true true = 1 / 2 ∧ bellRhoA false false = 1 / 2 ∧ bellRhoA true false = 0 ∧ bellRhoA false true = 0) ∧ H2 (bellRhoA true true) (bellRhoA false false) = Real.log 2
- H 假设：binders=；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['bellRhoA_is_half_I', 'bell_reduced_entropy_ln2']；mathlib_hits=['Real.', 'Real.log']
- C 结论：(bellRhoA true true = 1 / 2 ∧ bellRhoA false false = 1 / 2 ∧ bellRhoA true false = 0 ∧ bellRhoA false true = 0) ∧ H2 (bellRhoA true true) (bellRhoA false false) = Real.log 2

## 结论 C

ρ_A=I/2 内证（bellRhoA 偏迹计算）∧ 约化熵=ln2

## 边界

一般密度矩阵/偏迹/量子公设 Mathlib 缺；一般投影损失=熵有反例

## 证伪条件

无模型定义则不成立；一般投影损失=熵有反例

## 正例

bellRhoA diag(1/2,1/2,0,0) → 熵 H2=ln2。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
