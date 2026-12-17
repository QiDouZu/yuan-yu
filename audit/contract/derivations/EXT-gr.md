# 推导记录 · EXT-gr

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

GR 连接/曲率 ↔ 广义参考系、空间=默认耦合候选

形式语句：平坦极限测地线=惯性已证；一般曲率/tetrad/EFE Mathlib 缺

## 假设 H（模型 / 范围）

- Lorentz流形
- Levi-Civita
- EFE
- 局部tetrad

scope.regime: toy

domain: Lorentz 流形/Levi-Civita/EFE/局部 tetrad 为一般框架；Lean 仅证平坦极限测地线=惯性直线

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### lorentz_gr_relation（bridge_20261218/MetaModel.lean:241）
- P 命题：geodesicAccel 0 v 0 = 0 ∧ geodesicAccel 0 v a = a
- H 假设：binders=(v a : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['real']
- R 规则：style=term；tactics=[]；lemmas_used=['geodesic_flat_limit', 'geodesic_local_inertial']；mathlib_hits=[]
- C 结论：geodesicAccel 0 v 0 = 0 ∧ geodesicAccel 0 v a = a

## 结论 C

平坦极限测地线=惯性已证；一般曲率/tetrad/EFE Mathlib 缺

## 边界

一般曲率/tetrad/EFE Mathlib 缺；弱场/强场实验偏离/奇点经典失效

## 证伪条件

弱场/强场实验对 EFE 偏离；奇点经典失效

## 正例

Γ=0（平坦）：geodesicAccel 0 v a = a；曲率 R≠0 时 geodesicCurved R v a ≠ a。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
