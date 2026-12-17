# 推导记录 · INT-three-sides

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

大模型整合：三侧面统一链（QM/DEC/相对论 子模型参考→共享切=读法结构Z2/投影/群作用→分层结论共享点→整合即证伪全同构G7待验）

形式语句：三侧面共享Z2/投影/群作用 + ∂²=0（DEC）+ Lorentz保s²（自包含）；全同构G7开放

## 假设 H（模型 / 范围）

- 子模型已证（参考）
- 共享结构：Z2/投影非单射/群作用
- 具体共享点（非全同构）

scope.regime: toy

domain: 三侧面具体共享点：Z2、投影非单射、群作用、∂²=0、Lorentz 保 s²

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### three_sides_integration_verified（bridge_20261218/MetaModel.lean:2254）
- P 命题：(∃ ab : structCoupling Bool Bool Bool z2QM z2DEC, ab.val.1 = true ∧ ab.val.2 = true) ∧ (∃ x2 y2 : highDim, x2 ≠ y2 ∧ readR x2 = readR y2) ∧ ((ω₁ + g) - (ω₂ + g) = ω₁ - ω₂) ∧ (AlternatingFaceMapComplex.objD X (n + 1) ≫ AlternatingFaceMapComplex.objD X n = 0) ∧ (minkowskiSq (lorentzT u t x) (lorentzX u t x) = minkowskiSq t x)
- H 假设：binders=(X : SimplicialObject (ModuleCat ℚ)) (n : ℕ) (ω₁ ω₂ g u t x : ℝ)；hypotheses=[]；typeclasses=[]；model_tags=['bool', 'complex', 'nat', 'rat', 'real', 'simplicial']
- R 规则：style=term；tactics=[]；lemmas_used=['dec_d_squared', 'lorentz_preserves_minkowski', 'unify_three_sides_group', 'unify_three_sides_projection', 'unify_three_sides_z2']；mathlib_hits=['AlternatingFaceMapComplex.', 'Complex.']
- C 结论：(∃ ab : structCoupling Bool Bool Bool z2QM z2DEC, ab.val.1 = true ∧ ab.val.2 = true) ∧ (∃ x2 y2 : highDim, x2 ≠ y2 ∧ readR x2 = readR y2) ∧ ((ω₁ + g) - (ω₂ + g) = ω₁ - ω₂) ∧ (AlternatingFaceMapComplex.objD X (n + 1) ≫ AlternatingFaceMapComplex.objD X n = 0) ∧ (minkowskiSq (lorentzT u t x) (lorentzX u t x) = minkowskiSq t x)

## 结论 C

三侧面共享Z2/投影/群作用 + ∂²=0（DEC）+ Lorentz保s²（自包含）；全同构G7开放

## 边界

全同构 G7 开放；不声称三侧面全同构

## 证伪条件

找某侧面无Z2/投影/群作用结构的反例；或全同构映射不存在反例

## 正例

z2 见证 (true,true)、readR(0,0)=readR(0,1)、Lorentz 保 s²、∂²=0 同时成立。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
