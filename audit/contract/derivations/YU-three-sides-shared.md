# 推导记录 · YU-three-sides-shared

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

三侧面（QM/DEC/相对论）共享具体子结构：Z2 符号 + 投影非单射 + 平移不变群作用（结构耦合交集模型，非全同构）

形式语句：z2_shared_struct（Bool 耦合）+ projection_shared_noninjective + group_action_shared（relDiff_shift）

## 假设 H（模型 / 范围）

- 三侧面各自模型
- 共享子结构 S
- 结构耦合映射

scope.regime: toy

domain: 具体共享点：Z2（Bool 耦合）、投影非单射、平移不变群作用 relDiff_shift

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### three_sides_shared_verified（bridge_20261218/MetaModel.lean:948）
- P 命题：(∃ ab : structCoupling Bool Bool Bool z2QM z2DEC, ab.val.1 = true ∧ ab.val.2 = true) ∧ (∃ x y : highDim, x ≠ y ∧ readR x = readR y) ∧ ((ω₁ + g) - (ω₂ + g) = ω₁ - ω₂)
- H 假设：binders=(ω₁ ω₂ g : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['bool', 'real']
- R 规则：style=term；tactics=[]；lemmas_used=['group_action_shared', 'projection_shared_noninjective', 'z2_shared_struct']；mathlib_hits=[]
- C 结论：(∃ ab : structCoupling Bool Bool Bool z2QM z2DEC, ab.val.1 = true ∧ ab.val.2 = true) ∧ (∃ x y : highDim, x ≠ y ∧ readR x = readR y) ∧ ((ω₁ + g) - (ω₂ + g) = ω₁ - ω₂)

## 结论 C

z2_shared_struct（Bool 耦合）+ projection_shared_noninjective + group_action_shared（relDiff_shift）

## 边界

全同构 G7（保运算映射 φ 双向互译）开放，不声称

## 证伪条件

找某侧面无 Z2/投影/平移不变结构（反例）；全同构需找保运算映射不存在反例

## 正例

z2 见证 (true,true)；readR(0,0)=readR(0,1)=0；relDiff_shift 取 ω₁=2,ω₂=1,g=5 → 1=1。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
