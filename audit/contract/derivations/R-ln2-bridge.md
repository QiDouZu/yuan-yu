# 推导记录 · R-ln2-bridge

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

均匀二点共同模型：边缘读数熵=量子约化熵=ln2（读数熵层面；一般投影损失=熵见 U3/REJ）

形式语句：H2 λ₁ λ₂ = marginal_entropy ∧ = ln2 (given λ=1/2)

## 假设 H（模型 / 范围）

- Bell 约化 ρ_A=I/2(外部输入)
- 二点谱

scope.regime: conditional

domain: 均匀二点共同模型（Bell 约化 ρ_A=I/2 作外部输入）：边缘读数熵=约化熵=ln2（仅读数熵层面）

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### bridge_reduced_reading（bridge_20261218/BridgeLn2.lean:71）
- P 命题：H2 p₁ p₂ = marginal_entropy ∧ H2 p₁ p₂ = Real.log 2
- H 假设：binders=(p₁ p₂ : ℝ) (h₁ : p₁ = 1/2) (h₂ : p₂ = 1/2)；hypotheses=[{'name': 'h₁', 'type': 'p₁ = 1/2'}, {'name': 'h₂', 'type': 'p₂ = 1/2'}]；typeclasses=[]；model_tags=['real']
- R 规则：style=tactic；tactics=['exact', 'subst']；lemmas_used=['H2_half_ln2', 'marginal_entropy_ln2']；mathlib_hits=['Real.', 'Real.log']
- C 结论：H2 p₁ p₂ = marginal_entropy ∧ H2 p₁ p₂ = Real.log 2

## 结论 C

H2 λ₁ λ₂ = marginal_entropy ∧ = ln2 (given λ=1/2)

## 边界

一般投影损失=熵 不成立（经典信息损失=0 反例已证，见 REJ-loss-entropy-general）

## 证伪条件

共同模型下两读数不等（已证相等）；但一般投影损失=熵可被经典信息损失=0 反例推翻

## 正例

Bell 约化 ρ_A=I/2（对角 1/2,1/2）：H2=ln2=读数熵。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
