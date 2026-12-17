# 推导记录 · S7-dec

> 自动派生（来自 derivation_records.json / contracts.json；结构化记录，待人逐字复核）。

## 命题 P

∂²=0 任意维（切=边界，边界再取边界=空）

形式语句：objD X (n+1) ≫ objD X n = 0

## 假设 H（模型 / 范围）

- SimplicialObject (ModuleCat ℚ)

scope.regime: exact

domain: 任意维单纯对象（Mathlib SimplicialObject，ModuleCat ℚ）：∂²=0

## 规则 / 步骤（形式化参考：命题 ← 假设 ⇒ 规则 ⇒ 结论）

### dec_d_squared（bridge_20261218/MetaModel.lean:174）
- P 命题：AlternatingFaceMapComplex.objD X (n + 1) ≫ AlternatingFaceMapComplex.objD X n = 0
- H 假设：binders=(X : SimplicialObject (ModuleCat ℚ)) (n : ℕ)；hypotheses=[]；typeclasses=[]；model_tags=['complex', 'nat', 'rat', 'simplicial']
- R 规则：style=term；tactics=[]；lemmas_used=[]；mathlib_hits=['AlternatingFaceMapComplex.', 'Complex.']
- C 结论：AlternatingFaceMapComplex.objD X (n + 1) ≫ AlternatingFaceMapComplex.objD X n = 0

## 结论 C

objD X (n+1) ≫ objD X n = 0

## 边界

一般 QFT/曲率/物理解释层不在形式定理内

## 证伪条件

找单纯对象使 ∂²≠0（Mathlib 已证）

## 正例

任意 SimplicialObject X 与 n：objD X (n+1) ≫ objD X n = 0（任意维）。

---

Lean 形式化参考：见上（P/H/R/C）。它是推导的一次形式化参考，不是门槛。
